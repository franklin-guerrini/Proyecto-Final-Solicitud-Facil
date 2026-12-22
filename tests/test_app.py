import secrets
 
import pytest
 
from app import create_app
 
CLAVE = secrets.token_urlsafe(16)
 
 
@pytest.fixture
def app():
    return create_app({
        "TESTING": True,
        "SECRET_KEY": secrets.token_hex(32),
        "SQLALCHEMY_DATABASE_URI": "sqlite://",
        "WTF_CSRF_ENABLED": False,
        "RATELIMIT_ENABLED": False,
        "SESSION_COOKIE_SECURE": False,
    })
 
 
@pytest.fixture
def client(app):
    return app.test_client()
 
 
def entrar(client, usuario, clave=CLAVE):
    return client.post("/login", data={"username": usuario, "password": clave})
 
 
def registrar(client, usuario):
    return client.post("/registro", data={"username": usuario, "password": CLAVE})
 
 
def crear_solicitud(client):
    return client.post("/nueva", data={"subject": "Asunto", "description": "Descripción de prueba"})
 
 
def test_paginas_publicas(client):
    for ruta in ("/", "/login", "/registro", "/health"):
        assert client.get(ruta).status_code == 200
    assert client.get("/no-existe").status_code == 404
    assert client.get("/panel").status_code == 302
 
 
def test_registro_y_login(client):
    assert registrar(client, "x").status_code == 200  # datos no válidos
    assert registrar(client, "ana").status_code == 302
    assert registrar(client, "ana").status_code == 200  # duplicado
    assert entrar(client, "ana", "incorrecta").status_code == 401
    assert entrar(client, "nadie").status_code == 401
    assert entrar(client, "ana").status_code == 302
    assert client.get("/").status_code == 302
    assert client.post("/salir").status_code == 302
    assert client.get("/panel").status_code == 302
 
 
def test_solicitudes_y_permisos(app, client):
    registrar(client, "ana")
    registrar(client, "luis")
 
    entrar(client, "ana")
    assert client.get("/nueva").status_code == 200
    assert client.post("/nueva", data={"subject": "a", "description": "b"}).status_code == 200
    assert crear_solicitud(client).status_code == 302
    assert client.get("/panel").status_code == 200
    assert client.get("/solicitud/1").status_code == 200
    assert client.post("/admin/1", data={"status": "Resuelta"}).status_code == 403
    client.post("/salir")
 
    entrar(client, "luis")
    assert client.get("/solicitud/1").status_code == 404
    client.post("/salir")
 
    app.test_cli_runner().invoke(
        args=["crear-admin"],
        env={"ADMIN_USERNAME": "admin", "ADMIN_PASSWORD": CLAVE},
    )
    entrar(client, "admin")
    assert client.post("/admin/1", data={"status": "Resuelta"}).status_code == 302
    assert client.post("/admin/1", data={"status": "Otro"}).status_code == 400
    assert client.post("/admin/99", data={"status": "Resuelta"}).status_code == 404
