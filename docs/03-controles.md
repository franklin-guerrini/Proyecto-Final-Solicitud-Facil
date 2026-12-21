# Check 3 - Controles de Seguridad


| N.º | Control | Implementación | Estado | Evidencia en GitHub |
|---|---|---|---|---|
| 1 | Contraseñas seguras | Uso de Argon2 mediante PasswordHasher para generar y verificar hashes de contraseñas. | Implementado | [Ver código](../app.py) |
| 2 | Sesiones seguras | Cookies HttpOnly, SameSite=Lax, duración configurada de 30 minutos y cierre mediante session.clear(). | Verificar Secure | [Ver código](../app.py) |
| 3 | Control de acceso por roles | Decorador admin_only que restringe las operaciones administrativas. | Implementado | [Ver código](../app.py) |
| 4 | Control de acceso por propietario | Filtrado de solicitudes por user_id para usuarios normales. | Implementado | [Ver código](../app.py) |
| 5 | Validación de entradas | Validación de usuario, contraseña, asunto, descripción y estados permitidos. | Implementado | [Ver código](../app.py) |
| 6 | Consultas SQL seguras | Uso de SQLAlchemy ORM y consultas mediante select(). | Implementado | [Ver código](../app.py) |
| 7 | Protección CSRF | Flask-WTF CSRFProtect y tokens en los formularios revisados. | Verificado parcialmente | [Ver código](../app.py) |
| 8 | Límite de intentos | Flask-Limiter restringe el inicio de sesión a 5 solicitudes POST por minuto. | Implementado | [Ver código](../app.py) |
| 9 | Manejo seguro de errores | Respuestas personalizadas para errores 403 y 404. | Parcial | [Ver código](../app.py) |
| 10 | Protección de secretos | SECRET_KEY obtenida mediante variables de entorno. | Implementado | [Ver código](../app.py) |

### 3. Documentación relacionada

- [Modelo de amenazas](01-modelo-de-amenazas.md)
- [Análisis de vulnerabilidades](02-analisis-de-vulnerabilidades.md)
- [Uso de inteligencia artificial](../USO_DE_IA.md)

### 4. Evidencias

Repositorio:

https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil

Archivo principal:

https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/main/app.py
