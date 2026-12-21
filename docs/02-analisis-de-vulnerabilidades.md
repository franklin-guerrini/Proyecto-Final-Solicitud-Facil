#  Análisis de vulnerabilidades

## 1. Introducción

El presente análisis identifica los posibles riesgos de seguridad de la aplicación web SolicitudFácil, tomando como referencia OWASP Top 10 y el modelo de amenazas STRIDE desarrollado en el CHECK 1. Se evaluarán cinco riesgos mediante CWE y CVSS, estableciendo su nivel de gravedad y prioridad de atención.
Este análisis permitirá identificar debilidades de seguridad y proponer medidas para proteger la información de los clientes, prevenir accesos no autorizados y fortalecer la seguridad de la aplicación.

## 2. Análisis de vulnerabilidades según OWASP Top 10

### A01:2025 - Control de acceso roto

Este riesgo ocurre cuando un usuario puede acceder a información o funciones sin contar con los permisos correspondientes.
En Solicitud Fácil, un cliente podría intentar consultar solicitudes de otros usuarios o acceder a funciones administrativas.

Control de seguridad: La aplicación verifica la autenticación y los permisos de cada usuario mediante controles de acceso por roles. Además, restringe la consulta de solicitudes según el usuario autenticado, evitando que los clientes accedan a información de otros usuarios.


### A02:2025 - Configuración de seguridad incorrecta

Este riesgo ocurre cuando una aplicación utiliza configuraciones inseguras que pueden comprometer la protección de la información.
En Solicitud Fácil, se identificó una clave secreta predeterminada en Flask y una configuración que permite utilizar cookies de sesión sin el atributo Secure, lo que podría comprometer la seguridad de las sesiones.

Control de seguridad: Configurar una clave secreta robusta mediante variables de entorno y activar COOKIE_SECURE=true
cuando la aplicación funcione mediante HTTPS.


### A03:2025 - Fallas en la cadena de suministro de software

Este riesgo ocurre cuando una aplicación utiliza dependencias o componentes de terceros que presentan vulnerabilidades de seguridad o han sido comprometidos.
En SolicitudFácil, el uso de bibliotecas como Flask, SQLAlchemy y Flask-WTF podría representar un riesgo si contienen
vulnerabilidades conocidas o no se mantienen actualizadas.

Control de seguridad: Revisar periódicamente las dependencias mediante herramientas como pip-audit, mantener versiones
seguras y verificar la procedencia de los componentes utilizados.
