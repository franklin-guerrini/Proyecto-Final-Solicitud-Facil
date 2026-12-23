# Check 4 — Análisis estático (SAST)

## Resultado en SonarQube Cloud

| Métrica | Resultado |
|---|---|
| Quality Gate | Passed |
| Security | 0 issues abiertos (A) |
| Reliability | 0 issues abiertos (A) |
| Maintainability | 0 issues abiertos (A) |
| Issues aceptados | 0 |
| Duplicación | 0,0 % |
| Cobertura | 0,0 % (sin condición en el Quality Gate) |

## Triage

SonarQube Cloud no reportó issues que corregir ni aceptar.

No hay Security Hotspots pendientes de revisar. SonarQube Cloud indica que este concepto está obsoleto y que esos hallazgos ahora aparecen como issues.

## Análisis complementario

Ejecutado antes de las correcciones:

| Herramienta | Alcance | Resultado |
|---|---|---|
| Bandit | Código Python (296 líneas) | Sin hallazgos |
| pip-audit | Dependencias de `requirements.txt` (sin versiones fijadas) | Sin vulnerabilidades conocidas |

## Hallazgos corregidos

Los análisis automáticos no reportaron hallazgos. Los siguientes se encontraron con **revisión manual asistida por IA (Claude)** de `app.py`.

Pull request con las tres correcciones: _pendiente de enlace_

### H1. Sesión sin duración máxima (CWE-613)

**Riesgo:** los 30 minutos se renovaban en cada petición; una cookie robada y en uso no vencía hasta cerrar sesión.

Antes:
```python
if candidate and candidate.session_version == session.get("sv"):
```
Después (y en `login()` se guarda `session["iat"] = int(time.time())`):
```python
if (candidate and candidate.session_version == session.get("sv")
        and time.time() - session.get("iat", 0) < MAX_SESSION):
```
Commit: _pendiente de enlace_

### H2. Condición de carrera en el registro (CWE-362)

**Riesgo:** dos registros simultáneos del mismo usuario podían provocar un error 500.

Antes:
```python
db.session.add(User(username=username, password_hash=ph.hash(password), role="usuario"))
db.session.commit()
```
Después:
```python
try:
    db.session.add(User(username=username, password_hash=ph.hash(password), role="usuario"))
    db.session.commit()
except IntegrityError:
    db.session.rollback()
    flash("No se pudo crear la cuenta con esos datos.", "danger")
```
Commit: _pendiente de enlace_

### H3. Creación de solicitudes sin límite propio (CWE-770)

**Riesgo:** una cuenta podía llenar la base de datos con solicitudes basura.

Antes:
```python
@app.route("/nueva", methods=["GET", "POST"])
@logged_in
def new_ticket():
```
Después:
```python
@app.route("/nueva", methods=["GET", "POST"])
@limiter.limit("10 per minute", methods=["POST"],
               key_func=lambda: f"user:{session.get('uid')}",
               override_defaults=False)
@logged_in
def new_ticket():
```
