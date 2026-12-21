# Check 3 - Controles de Seguridad


| N.º | Control | Implementación | Estado | Evidencia en GitHub |
|---|---|---|---|---|
| 1 | Contraseñas seguras | Argon2 mediante PasswordHasher para generar y verificar hashes de contraseñas. | Implementado | [Ver código](https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/d903f624e526be3076513f6ea5248d19f412264a/app.py#L102) |
| 2 | Sesiones seguras | Cookies HttpOnly, SameSite=Lax, duración configurada de 30 minutos y cierre mediante session.clear(). | Verificar Secure | [Ver código](PEGAR_ENLACE_2) |
| 3 | Control de acceso por roles | Decorador admin_only que restringe las operaciones administrativas. | Implementado | [Ver código](PEGAR_ENLACE_3) |
| 4 | Control de acceso por propietario | Filtrado de solicitudes por user_id para usuarios normales. | Implementado | [Ver código](PEGAR_ENLACE_4) |
| 5 | Validación de entradas | Validación de usuario, contraseña, asunto, descripción y estados permitidos. | Implementado | [Ver código](PEGAR_ENLACE_5) |
| 6 | Consultas SQL seguras | Uso de SQLAlchemy ORM y consultas mediante select(). | Implementado | [Ver código](PEGAR_ENLACE_6) |
| 7 | Protección CSRF | Flask-WTF CSRFProtect y tokens en los formularios revisados. | Verificado parcialmente | [Ver código](PEGAR_ENLACE_7) |
| 8 | Límite de intentos | Flask-Limiter restringe el inicio de sesión a 5 solicitudes POST por minuto. | Implementado | [Ver código](PEGAR_ENLACE_8) |
| 9 | Manejo seguro de errores | Respuestas personalizadas para errores 403 y 404. | Parcial | [Ver código](PEGAR_ENLACE_9) |
| 10 | Protección de secretos | SECRET_KEY obtenida mediante variables de entorno. | Implementado | [Ver código](PEGAR_ENLACE_10) |

### 3. Documentación relacionada

- [Modelo de amenazas](01-modelo-de-amenazas.md)
- [Análisis de vulnerabilidades](02-analisis-de-vulnerabilidades.md)
- [Uso de inteligencia artificial](../USO_DE_IA.md)

### 4. Evidencias

Repositorio:

https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil

Archivo principal:

https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/main/app.py
