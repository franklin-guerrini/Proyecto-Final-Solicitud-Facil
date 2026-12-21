# Check 3 - Controles de Seguridad


### 2. Controles de seguridad

## Tabla control → código

| # | Control (requisito del Check 3) | Amenaza que mitiga | Implementación | Enlace permanente |
|---|---|---|---|---|
| 1 | Hash de contraseñas con Argon2id | Robo de la base de datos (CWE-257, CWE-916) | PasswordHasher() usa Argon2id por defecto; se aplica ph.hash() en el registro y el rehash automático al iniciar sesión. | [Ver código](https://github.com/<USUARIO>/<REPO>/blob/<SHA>/app.py#L184-L199) |
| 2 | Cookie de sesión HttpOnly, Secure y SameSite | Robo de sesión por XSS o por red (CWE-1004, CWE-614, CWE-352) | SESSION_COOKIE_HTTPONLY, SESSION_COOKIE_SECURE y SESSION_COOKIE_SAMESITE="Lax". | [Ver código](https://github.com/<USUARIO>/<REPO>/blob/<SHA>/app.py#L76-L79) |
| 3 | Expiración de sesión | Sesiones abandonadas (CWE-613) | PERMANENT_SESSION_LIFETIME=1800 y session.permanent=True. | [Ver código](https://github.com/<USUARIO>/<REPO>/blob/<SHA>/app.py#L80) |
| 4 | Cierre de sesión real | Reutilización de una cookie robada (CWE-613) | session_version se incrementa en /salir y current_user() rechaza cookies con versión anterior. | [Ver código](https://github.com/<USUARIO>/<REPO>/blob/<SHA>/app.py#L230-L238) |
| 5 | Fijación de sesión | Session fixation (CWE-384) | session.clear() antes de crear una sesión nueva al iniciar sesión. | [Ver código](https://github.com/<USUARIO>/<REPO>/blob/<SHA>/app.py#L222-L226) |
| 6 | Control de acceso por rol (servidor) | Escalada de privilegios (CWE-862, CWE-269) | El decorador admin_only consulta el rol en la base de datos en cada petición. | [Ver código](https://github.com/<USUARIO>/<REPO>/blob/<SHA>/app.py#L146-L155) |
| 7 | Control de acceso por objeto | IDOR: ver solicitudes ajenas cambiando el ID (CWE-639) | Solo el propietario o administrador puede ver el detalle; los demás reciben 404. El panel filtra por user_id. | [Ver código](https://github.com/<USUARIO>/<REPO>/blob/<SHA>/app.py#L250-L260) |
| 8 | Validación de entradas | Datos malformados y DoS por contraseñas enormes (CWE-20, CWE-400) | Validación de usuario mediante expresión regular ASCII, contraseñas de 12 a 128 caracteres, asunto, descripción y estados permitidos. | [Ver código](https://github.com/<USUARIO>/<REPO>/blob/<SHA>/app.py#L34-L37) |
| 9 | Límite de tamaño de la petición | Cuerpos gigantes (CWE-770) | MAX_CONTENT_LENGTH de 16 KB. | [Ver código](https://github.com/<USUARIO>/<REPO>/blob/<SHA>/app.py#L82) |
| 10 | Consultas parametrizadas / ORM | Inyección SQL (CWE-
### 3. Documentación relacionada

- [Modelo de amenazas](01-modelo-de-amenazas.md)
- [Análisis de vulnerabilidades](02-analisis-de-vulnerabilidades.md)
- [Uso de inteligencia artificial](../USO_DE_IA.md)

### 4. Evidencias

Repositorio:

https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil

Archivo principal:

https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/main/app.py
