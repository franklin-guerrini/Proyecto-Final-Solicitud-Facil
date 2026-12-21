import os, logging
from dotenv import load_dotenv
load_dotenv()
from datetime import datetime, timezone
from functools import wraps
from logging.handlers import RotatingFileHandler

from flask import Flask, render_template, request, redirect, url_for, flash, session, abort, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError, InvalidHashError
from sqlalchemy import select

db = SQLAlchemy()
csrf = CSRFProtect()
ph = PasswordHasher()

def create_app(config=None):
    app = Flask(__name__)
    app.config.update(
        SECRET_KEY=os.environ["SECRET_KEY"],
        SQLALCHEMY_DATABASE_URI=os.getenv("DATABASE_URL", "sqlite:///solicitudes.db"),
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SECURE=os.getenv("COOKIE_SECURE", "false").lower() == "true",
        SESSION_COOKIE_SAMESITE="Lax",
        PERMANENT_SESSION_LIFETIME=1800,
    )
    if config: app.config.update(config)
    db.init_app(app); csrf.init_app(app)
    limiter = Limiter(get_remote_address, app=app, default_limits=["200 per day", "50 per hour"])

    class User(db.Model):
        id = db.Column(db.Integer, primary_key=True)
        username = db.Column(db.String(40), unique=True, nullable=False)
        password_hash = db.Column(db.String(255), nullable=False)
        role = db.Column(db.String(10), nullable=False, default="usuario")

    class Ticket(db.Model):
        id = db.Column(db.Integer, primary_key=True)
        user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False, index=True)
        subject = db.Column(db.String(100), nullable=False)
        description = db.Column(db.String(500), nullable=False)
        status = db.Column(db.String(20), nullable=False, default="Recibida")
        created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
        owner = db.relationship("User")

    app.User, app.Ticket = User, Ticket

    def log_event(event, user_id=None):
        app.logger.info("event=%s user_id=%s ip=%s", event, user_id or "unknown", get_remote_address())

    def logged_in(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            if not session.get("uid"):
                flash("Inicia sesión para continuar.", "warning")
                return redirect(url_for("login"))
            return fn(*args, **kwargs)
        return wrapper

    def admin_only(fn):
        @wraps(fn)
        @logged_in
        def wrapper(*args, **kwargs):
            user = db.session.get(User, session["uid"])
            if not user or user.role != "admin": abort(403)
            return fn(*args, **kwargs)
        return wrapper

    @app.context_processor
    def inject_user():
        return {"me": db.session.get(User, session["uid"]) if session.get("uid") else None}

    @app.after_request
    def headers(resp):
        resp.headers["X-Content-Type-Options"] = "nosniff"
        resp.headers["X-Frame-Options"] = "DENY"
        resp.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        resp.headers["Content-Security-Policy"] = "default-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; object-src 'none'; base-uri 'self'; frame-ancestors 'none'"
        if request.is_secure: resp.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
        return resp

    @app.get("/")
    def home():
        return redirect(url_for("panel")) if session.get("uid") else render_template("home.html")

    @app.route("/registro", methods=["GET", "POST"])
    @limiter.limit("5 per minute", methods=["POST"])
    def register():
        if request.method == "POST":
            username = request.form.get("username", "").strip().lower()
            password = request.form.get("password", "")
            if len(username) < 3 or len(username) > 40 or not username.replace("_","").isalnum() or len(password) < 12:
                flash("Verifica el usuario y utiliza una contraseña de al menos 12 caracteres.", "danger")
            elif db.session.scalar(select(User).where(User.username == username)):
                flash("No se pudo crear la cuenta con esos datos.", "danger")
            else:
                db.session.add(User(username=username, password_hash=ph.hash(password), role="usuario"))
                db.session.commit()
                flash("Cuenta creada. Ya puedes iniciar sesión.", "success")
                return redirect(url_for("login"))
        return render_template("register.html")

    @app.route("/login", methods=["GET", "POST"])
    @limiter.limit("5 per minute", methods=["POST"])
    def login():
        if request.method == "POST":
            username = request.form.get("username", "").strip().lower()
            password = request.form.get("password", "")
            user = db.session.scalar(select(User).where(User.username == username))
            try: valid = bool(user and ph.verify(user.password_hash, password))
            except (VerifyMismatchError, InvalidHashError): valid = False
            if not valid:
                log_event("login_failed", user.id if user else None)
                flash("Credenciales incorrectas.", "danger")
                return render_template("login.html"), 401
            session.clear(); session.permanent = True; session["uid"] = user.id
            log_event("login_success", user.id)
            return redirect(url_for("panel"))
        return render_template("login.html")

    @app.post("/salir")
    @logged_in
    def logout():
        log_event("logout", session.get("uid")); session.clear()
        return redirect(url_for("home"))

    @app.get("/panel")
    @logged_in
    def panel():
        user = db.session.get(User, session["uid"])
        query = select(Ticket).order_by(Ticket.created_at.desc())
        if user.role != "admin": query = query.where(Ticket.user_id == user.id)
        tickets = db.session.scalars(query).all()
        return render_template("panel.html", tickets=tickets)

    @app.route("/nueva", methods=["GET", "POST"])
    @logged_in
    def new_ticket():
        if request.method == "POST":
            subject = request.form.get("subject", "").strip()
            description = request.form.get("description", "").strip()
            if not 3 <= len(subject) <= 100 or not 5 <= len(description) <= 500:
                flash("El asunto debe tener 3–100 caracteres y la descripción 5–500.", "danger")
            else:
                db.session.add(Ticket(user_id=session["uid"], subject=subject, description=description))
                db.session.commit(); log_event("ticket_created", session["uid"])
                flash("Solicitud registrada correctamente.", "success")
                return redirect(url_for("panel"))
        return render_template("new.html")

    @app.post("/admin/<int:ticket_id>")
    @admin_only
    def change_status(ticket_id):
        ticket = db.session.get(Ticket, ticket_id)
        if not ticket: abort(404)
        status = request.form.get("status")
        if status not in {"Recibida", "En proceso", "Resuelta"}: abort(400)
        ticket.status = status; db.session.commit()
        log_event("ticket_status_changed", session["uid"])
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

    @app.errorhandler(403)
    def forbidden(_): return render_template("error.html", code=403, message="No tienes permiso para esta acción."), 403
   
    @app.errorhandler(404)
    def missing(_): return render_template("error.html", code=404, message="No se encontró la solicitud."), 404
    

    @app.errorhandler(500)
    def internal_error(error):
        db.session.rollback()
        app.logger.error("Error interno del servidor")
        return render_template(
            "error.html",
            code=500,
            message="Ocurrió un error interno. Inténtalo nuevamente."
        ), 500

    @app.cli.command("crear-admin")
    def create_admin():
    
        import getpass
        username = input("Usuario administrador: ").strip().lower()
        password = getpass.getpass("Contraseña (mínimo 12 caracteres): ")
        if len(password) < 12: raise SystemExit("Contraseña demasiado corta.")
        if db.session.scalar(select(User).where(User.username == username)): raise SystemExit("Usuario existente.")
        db.session.add(User(username=username, password_hash=ph.hash(password), role="admin"))
        db.session.commit()
        print("Administrador creado.")

    os.makedirs("logs", exist_ok=True)
    handler = RotatingFileHandler("logs/security.log", maxBytes=500000, backupCount=2)
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    app.logger.addHandler(handler); app.logger.setLevel(logging.INFO)
    with app.app_context(): db.create_all()
    return app

app = create_app()
