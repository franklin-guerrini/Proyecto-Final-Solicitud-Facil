import os
import re
import sys
import logging
from datetime import datetime, timezone
from functools import wraps
from logging.handlers import RotatingFileHandler

from dotenv import load_dotenv
load_dotenv()

from flask import (Flask, render_template, request, redirect, url_for, flash,
                   session, abort, jsonify, g)
from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from werkzeug.middleware.proxy_fix import ProxyFix
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError, InvalidHashError
from sqlalchemy import select

# ---------------------------------------------------------------------------
# Extensiones y constantes a nivel de módulo (permite crear la app en tests)
# ---------------------------------------------------------------------------
db = SQLAlchemy()
csrf = CSRFProtect()
limiter = Limiter(get_remote_address, default_limits=["1000 per day", "200 per hour"])
ph = PasswordHasher()  # Argon2id por defecto

# Hash falso para igualar el tiempo de respuesta cuando el usuario no existe (CWE-204)
DUMMY_HASH = ph.hash("contrasena-falsa-solo-para-igualar-tiempos")

USERNAME_RE = re.compile(r"^[a-z0-9_]{3,40}$")  # solo ASCII
MIN_PASSWORD = 12
MAX_PASSWORD = 128  # evita DoS con contraseñas enormes en Argon2
VALID_STATUS = {"Recibida", "En proceso", "Resuelta"}


# ---------------------------------------------------------------------------
# Modelos
# ---------------------------------------------------------------------------
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(40), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(10), nullable=False, default="usuario")
    # Se incrementa al cerrar sesión: invalida cualquier cookie emitida antes
    session_version = db.Column(db.Integer, nullable=False, default=0)


class Ticket(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False, index=True)
    subject = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(500), nullable=False)
    status = db.Column(db.String(20), nullable=False, default="Recibida")
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    owner = db.relationship("User")


# ---------------------------------------------------------------------------
# Fábrica de la aplicación
# ---------------------------------------------------------------------------
def create_app(config=None):
    app = Flask(__name__)

    db_url = os.getenv("DATABASE_URL", "sqlite:///solicitudes.db")
    if db_url.startswith("postgres://"):  # Render entrega este esquema antiguo
        db_url = db_url.replace("postgres://", "postgresql://", 1)

    app.config.update(
        SECRET_KEY=os.environ.get("SECRET_KEY"),
        SQLALCHEMY_DATABASE_URI=db_url,
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
        SESSION_COOKIE_HTTPONLY=True,
        # Seguro por defecto: para desarrollo local ponga COOKIE_SECURE=false en .env
        SESSION_COOKIE_SECURE=os.getenv("COOKIE_SECURE", "true").lower() == "true",
        SESSION_COOKIE_SAMESITE="Lax",
        PERMANENT_SESSION_LIFETIME=1800,
        RATELIMIT_STORAGE_URI=os.getenv("RATELIMIT_STORAGE_URI", "memory://"),
        MAX_CONTENT_LENGTH=16 * 1024,
    )
    if config:
        app.config.update(config)

    if not app.config.get("TESTING"):
        key = app.config.get("SECRET_KEY") or ""
        if len(key) < 32:
            raise RuntimeError("SECRET_KEY debe existir y tener al menos 32 caracteres.")

    # Detrás del proxy de Render: IP real, esquema https y host correctos
    hops = int(os.getenv("PROXY_HOPS", "1"))
    if hops > 0:
        app.wsgi_app = ProxyFix(app.wsgi_app, x_for=hops, x_proto=1, x_host=1)

    db.init_app(app)
    csrf.init_app(app)
    limiter.init_app(app)

    # -- Logging: stdout (Render lo captura) + archivo rotativo si es posible --
    fmt = logging.Formatter("%(asctime)s %(levelname)s %(message)s")
    app.logger.handlers.clear()
    stream = logging.StreamHandler(sys.stdout)
    stream.setFormatter(fmt)
    app.logger.addHandler(stream)
    try:
        os.makedirs("logs", exist_ok=True)
        fh = RotatingFileHandler("logs/security.log", maxBytes=500000, backupCount=2)
        fh.setFormatter(fmt)
        app.logger.addHandler(fh)
    except OSError:
        app.logger.warning("No se pudo abrir logs/security.log; solo stdout.")
    app.logger.setLevel(logging.INFO)

    def log_event(event, user_id=None, **extra):
        """Registra eventos de seguridad. Nunca incluir contraseñas ni datos personales."""
        details = " ".join(f"{k}={v}" for k, v in extra.items())
        app.logger.info("event=%s user_id=%s ip=%s path=%s %s",
                        event, user_id or "anon", get_remote_address(), request.path, details)

    # -- Autenticación / autorización ------------------------------------------
    def current_user():
        """Devuelve el usuario de la sesión solo si la sesión sigue vigente en el servidor."""
        if "user" in g:
            return g.user
        user = None
        uid = session.get("uid")
        if uid:
            candidate = db.session.get(User, uid)
            if candidate and candidate.session_version == session.get("sv"):
                user = candidate
        g.user = user
        return user

    def logged_in(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            if not current_user():
                session.clear()
                flash("Inicia sesión para continuar.", "warning")
                return redirect(url_for("login"))
            return fn(*args, **kwargs)
        return wrapper

    def admin_only(fn):
        @wraps(fn)
        @logged_in
        def wrapper(*args, **kwargs):
            user = current_user()
            if user.role != "admin":
                log_event("access_denied", user.id, required_role="admin")
                abort(403)
            return fn(*args, **kwargs)
        return wrapper

    @app.context_processor
    def inject_user():
        return {"me": current_user()}

    @app.after_request
    def headers(resp):
        resp.headers["X-Content-Type-Options"] = "nosniff"
        resp.headers["X-Frame-Options"] = "DENY"
        resp.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        # Sin 'unsafe-inline': mueva cualquier estilo en línea a un archivo en /static
        resp.headers["Content-Security-Policy"] = (
            "default-src 'self'; style-src 'self'; img-src 'self' data:; "
            "object-src 'none'; base-uri 'self'; form-action 'self'; frame-ancestors 'none'"
        )
        if request.is_secure:
            resp.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
        if session.get("uid"):
            resp.headers["Cache-Control"] = "no-store"
        return resp

    # -- Rutas -----------------------------------------------------------------
    @app.get("/")
    def home():
        return redirect(url_for("panel")) if current_user() else render_template("home.html")

    @app.route("/registro", methods=["GET", "POST"])
    @limiter.limit("5 per minute", methods=["POST"])
    def register():
        if request.method == "POST":
            username = request.form.get("username", "").strip().lower()
            password = request.form.get("password", "")
            if not USERNAME_RE.fullmatch(username) or not MIN_PASSWORD <= len(password) <= MAX_PASSWORD:
                flash(f"Usuario de 3–40 caracteres (letras, números o _) y contraseña de "
                      f"{MIN_PASSWORD} a {MAX_PASSWORD} caracteres.", "danger")
            elif db.session.scalar(select(User).where(User.username == username)):
                flash("No se pudo crear la cuenta con esos datos.", "danger")
            else:
                db.session.add(User(username=username, password_hash=ph.hash(password), role="usuario"))
                db.session.commit()
                log_event("user_registered")
                flash("Cuenta creada. Ya puedes iniciar sesión.", "success")
                return redirect(url_for("login"))
        return render_template("register.html")

    @app.route("/login", methods=["GET", "POST"])
    @limiter.limit("2 per minute", methods=["POST"])
    @limiter.limit("2 per minute", methods=["POST"],
                   key_func=lambda: request.form.get("username", "").strip().lower()[:40])
    def login():
        if request.method == "POST":
            username = request.form.get("username", "").strip().lower()[:40]
            password = request.form.get("password", "")[:MAX_PASSWORD + 1]
            user = db.session.scalar(select(User).where(User.username == username))
            # Siempre se ejecuta una verificación Argon2 (mismo costo exista o no el usuario)
            hash_to_check = user.password_hash if user else DUMMY_HASH
            try:
                ph.verify(hash_to_check, password)
                valid = bool(user) and len(password) <= MAX_PASSWORD
            except (VerifyMismatchError, InvalidHashError):
                valid = False
            if not valid:
                log_event("login_failed", user.id if user else None)
                flash("Credenciales incorrectas.", "danger")
                return render_template("login.html"), 401
            if ph.check_needs_rehash(user.password_hash):
                user.password_hash = ph.hash(password)
                db.session.commit()
            session.clear()
            session.permanent = True
            session["uid"] = user.id
            session["sv"] = user.session_version
            log_event("login_success", user.id)
            return redirect(url_for("panel"))
        return render_template("login.html")

    @app.post("/salir")
    @logged_in
    def logout():
        user = current_user()
        user.session_version += 1  # invalida en el servidor toda cookie emitida antes
        db.session.commit()
        log_event("logout", user.id)
        session.clear()
        return redirect(url_for("home"))

    @app.get("/panel")
    @logged_in
    def panel():
        user = current_user()
        query = select(Ticket).order_by(Ticket.created_at.desc())
        if user.role != "admin":
            query = query.where(Ticket.user_id == user.id)
        tickets = db.session.scalars(query).all()
        return render_template("panel.html", tickets=tickets)

    @app.get("/solicitud/<int:ticket_id>")
    @logged_in
    def ticket_detail(ticket_id):
        """Control de acceso por objeto: solo el dueño o un administrador."""
        user = current_user()
        ticket = db.session.get(Ticket, ticket_id)
        if not ticket or (user.role != "admin" and ticket.user_id != user.id):
            if ticket:
                log_event("access_denied", user.id, ticket_id=ticket_id)
            abort(404)  # 404 para no revelar que el id existe
        return render_template("detail.html", ticket=ticket)

    @app.route("/nueva", methods=["GET", "POST"])
    @logged_in
    def new_ticket():
        if request.method == "POST":
            subject = request.form.get("subject", "").strip()
            description = request.form.get("description", "").strip()
            if not 3 <= len(subject) <= 100 or not 5 <= len(description) <= 500:
                flash("El asunto debe tener 3–100 caracteres y la descripción 5–500.", "danger")
            else:
                user = current_user()
                ticket = Ticket(user_id=user.id, subject=subject, description=description)
                db.session.add(ticket)
                db.session.commit()
                log_event("ticket_created", user.id, ticket_id=ticket.id)
                flash("Solicitud registrada correctamente.", "success")
                return redirect(url_for("panel"))
        return render_template("new.html")

    @app.post("/admin/<int:ticket_id>")
    @admin_only
    def change_status(ticket_id):
        ticket = db.session.get(Ticket, ticket_id)
        if not ticket:
            abort(404)
        status = request.form.get("status")
        if status not in VALID_STATUS:
            abort(400)
        ticket.status = status
        db.session.commit()
        log_event("ticket_status_changed", current_user().id, ticket_id=ticket_id, new_status=status)
        flash("Estado actualizado.", "success")
        return redirect(url_for("panel"))

    @app.get("/health")
    @limiter.exempt
    def health():
        try:
            db.session.execute(db.text("SELECT 1"))
            return jsonify(status="ok"), 200
        except Exception:
            app.logger.exception("health_failed")
            return jsonify(status="degraded"), 503

    # -- Errores sin detalles internos ------------------------------------------
    messages = {
        400: "Solicitud no válida.",
        403: "No tienes permiso para esta acción.",
        404: "No se encontró el recurso solicitado.",
        405: "Método no permitido.",
        429: "Demasiados intentos. Espera un momento e inténtalo de nuevo.",
        500: "Ocurrió un error interno. Inténtalo más tarde.",
    }

    def make_handler(code):
        def handler(err):
            uid = session.get("uid")
            if code == 429:
                log_event("rate_limited", uid)  # evidencia del ataque de fuerza bruta (check 7)
            elif code == 400:
                log_event("bad_request", uid)
            elif code == 500:
                app.logger.exception("internal_error")
            return render_template("error.html", code=code, message=messages[code]), code
        return handler

    for code in messages:
        app.register_error_handler(code, make_handler(code))

    # -- CLI y creación del administrador ---------------------------------------
    def make_admin(username, password):
        username = username.strip().lower()
        if not USERNAME_RE.fullmatch(username) or not MIN_PASSWORD <= len(password) <= MAX_PASSWORD:
            raise SystemExit("Usuario o contraseña no válidos.")
        if db.session.scalar(select(User).where(User.username == username)):
            return False
        db.session.add(User(username=username, password_hash=ph.hash(password), role="admin"))
        db.session.commit()
        return True

    @app.cli.command("crear-admin")
    def create_admin():
        import getpass
        username = os.getenv("ADMIN_USERNAME") or input("Usuario administrador: ")
        password = os.getenv("ADMIN_PASSWORD") or getpass.getpass(
            f"Contraseña (mínimo {MIN_PASSWORD} caracteres): ")
        print("Administrador creado." if make_admin(username, password) else "Usuario existente.")

    with app.app_context():
        db.create_all()
        # Render gratuito no tiene shell: el primer admin se crea con variables de entorno.
        # Elimine ADMIN_PASSWORD de Render después del primer arranque.
        if os.getenv("ADMIN_USERNAME") and os.getenv("ADMIN_PASSWORD"):
            if make_admin(os.environ["ADMIN_USERNAME"], os.environ["ADMIN_PASSWORD"]):
                app.logger.info("event=admin_bootstrapped")

    return app
