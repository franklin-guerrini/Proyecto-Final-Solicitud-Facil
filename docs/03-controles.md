# Check 3 - Controles de Seguridad


## Tabla de control

| # | Control (requisito del Check 3) | Amenaza que mitiga | Implementación | Enlace permanente |
|---|---|---|---|---|
| 1 | Hash de contraseñas con Argon2id | Robo de la base de datos (CWE-257, CWE-916) | PasswordHasher() utiliza Argon2id; ph.hash() protege las contraseñas durante el registro y permite el rehash automático al iniciar sesión. | [Ver código](https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/09d952a8ea69858c99193fbe3f73e8b632c90089/app.py#L29) |
| 2 | Cookie de sesión HttpOnly, Secure y SameSite | Robo de sesión por XSS o por red (CWE-1004, CWE-614, CWE-352) | SESSION_COOKIE_HTTPONLY, SESSION_COOKIE_SECURE y SESSION_COOKIE_SAMESITE="Lax". | [Ver código](https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/09d952a8ea69858c99193fbe3f73e8b632c90089/app.py#L76) |
| 3 | Expiración de sesión | Sesiones abandonadas (CWE-613) | PERMANENT_SESSION_LIFETIME=1800 y session.permanent=True establecen una duración de 30 minutos. | [Ver código](https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/09d952a8ea69858c99193fbe3f73e8b632c90089/app.py#L80) |
| 4 | Cierre de sesión real | Reutilización de una cookie robada (CWE-613) | session_version se incrementa en /salir y current_user() rechaza cookies con versiones anteriores. | [Ver código](https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/09d952a8ea69858c99193fbe3f73e8b632c90089/app.py#L49) |
| 5 | Prevención de fijación de sesión | Session fixation (CWE-384) | session.clear() elimina la información anterior antes de crear una nueva sesión. | [Ver código](https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/09d952a8ea69858c99193fbe3f73e8b632c90089/app.py#L140) |
| 6 | Control de acceso por rol (servidor) | Escalada de privilegios (CWE-862, CWE-269) | El decorador admin_only consulta el rol en la base de datos para restringir operaciones administrativas. | [Ver código](https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/09d952a8ea69858c99193fbe3f73e8b632c90089/app.py#L146) |
| 7 | Control de acceso por objeto | IDOR: acceso a solicitudes ajenas (CWE-639) | Solo el propietario o administrador puede consultar solicitudes; los accesos no autorizados generan un error 404. | [Ver código](https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/09d952a8ea69858c99193fbe3f73e8b632c90089/app.py#L152) |
| 8 | Validación de entradas | Datos malformados y DoS (CWE-20, CWE-400) | Validación de usuario mediante expresión regular ASCII, contraseñas de 12 a 128 caracteres y restricciones para asunto, descripción y estados. | [Ver código](https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/09d952a8ea69858c99193fbe3f73e8b632c90089/app.py#L34) |
| 9 | Límite de tamaño de peticiones | Cuerpos gigantes (CWE-770) | MAX_CONTENT_LENGTH limita las peticiones a 16 KB. | [Ver código](https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/09d952a8ea69858c99193fbe3f73e8b632c90089/app.py#L82) |
| 10 | Consultas parametrizadas / ORM | Inyección SQL (CWE-89) | Uso de SQLAlchemy ORM y select() para evitar consultas SQL construidas mediante concatenación de texto. | [Ver código](https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/09d952a8ea69858c99193fbe3f73e8b632c90089/app.py#L191) |
| 11 | Protección CSRF | Peticiones forzadas desde otro sitio (CWE-352) | CSRFProtect proporciona protección global y los formularios incluyen csrf_token. | [Ver código](https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/09d952a8ea69858c99193fbe3f73e8b632c90089/app.py#L15) |
| 12 | Límite de intentos de autenticación | Fuerza bruta (CWE-307) | Cinco intentos por minuto en /login y /registro, además de límites generales. | [Ver código](https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/09d952a8ea69858c99193fbe3f73e8b632c90089/app.py#L183) |
| 13 | Prevención de enumeración de usuarios | Identificación de usuarios existentes (CWE-203, CWE-204) | Mensajes genéricos de autenticación y verificación Argon2 mediante DUMMY_HASH cuando el usuario no existe. | [Ver código](https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/09d952a8ea69858c99193fbe3f73e8b632c90089/app.py#L32) |
| 14 | IP real detrás del proxy | Registros y límites incorrectos (CWE-348) | ProxyFix permite identificar la IP real del cliente mediante saltos configurables. | [Ver código](https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/09d952a8ea69858c99193fbe3f73e8b632c90089/app.py#L95) |
| 15 | Errores sin detalles internos | Fuga de información (CWE-209) | Manejadores genéricos para errores HTTP 400, 403, 404, 405, 429 y 500; los detalles internos permanecen en los registros. | [Ver código](https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/09d952a8ea69858c99193fbe3f73e8b632c90089/app.py#L307) |
| 16 | Secretos solo en variables de entorno | Secretos expuestos en el repositorio (CWE-798) | SECRET_KEY se obtiene de variables de entorno y requiere al menos 32 caracteres; las credenciales administrativas también utilizan variables de entorno. | [Ver código](https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/09d952a8ea69858c99193fbe3f73e8b632c90089/app.py#L73) |
| 17 | Cabeceras de seguridad y CSP | XSS, clickjacking y sniffing (CWE-693, CWE-1021) | Implementación de CSP sin unsafe-inline, X-Frame-Options, nosniff, HSTS y Cache-Control: no-store. | [Ver código](https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/09d952a8ea69858c99193fbe3f73e8b632c90089/app.py#L167) |
| 18 | Registro de eventos de seguridad | Falta de detección (CWE-778) | log_event registra inicios y cierres de sesión, accesos denegados, errores 429 y cambios de estado mediante ticket_id, sin información sensible. | [Ver código](https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/09d952a8ea69858c99193fbe3f73e8b632c90089/app.py#L116) |
| 19 | Endpoint de salud | Disponibilidad y monitoreo | /health permite comprobar la disponibilidad de la aplicación sin revelar detalles internos. | [Ver código](https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/09d952a8ea69858c99193fbe3f73e8b632c90089/app.py#L295) |

### 3. Documentación relacionada

- [Modelo de amenazas](01-modelo-de-amenazas.md)
- [Análisis de vulnerabilidades](02-analisis-de-vulnerabilidades.md)
- [Uso de inteligencia artificial](../USO_DE_IA.md)

### 4. Evidencias

Repositorio:

https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil

Archivo principal:

https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/main/app.py
