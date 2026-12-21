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

Control de seguridad: Se recomienda eliminar el uso de claves secretas predeterminadas y configurar una SECRET_KEY robusta mediante variables de entorno. Además, se debe activar COOKIE_SECURE=true cuando la aplicación funcione mediante HTTPS, para proteger las cookies de sesión durante su transmisión.


### A03:2025 - Fallas en la cadena de suministro de software

Este riesgo ocurre cuando una aplicación utiliza dependencias o componentes de terceros que presentan vulnerabilidades de seguridad o han sido comprometidos.
En SolicitudFácil, el uso de bibliotecas como Flask, SQLAlchemy y Flask-WTF podría representar un riesgo si contienen
vulnerabilidades conocidas o no se mantienen actualizadas.

Control de seguridad: Revisar periódicamente las dependencias mediante herramientas como pip-audit, mantener versiones
seguras y verificar la procedencia de los componentes utilizados.


### A04:2025 - Fallas criptográficas

Este riesgo ocurre cuando los datos sensibles no cuentan con mecanismos adecuados de protección criptográfica.
En Solicitud Fácil, las contraseñas y las sesiones de los clientes podrían verse comprometidas si se utilizan mecanismos de protección débiles o configuraciones inseguras.

Control de seguridad: La aplicación utiliza Argon2 para proteger las contraseñas mediante hashing. Se recomienda mantener una clave secreta robusta y utilizar HTTPS para proteger las sesiones.


### A05:2025 - Inyección

Este riesgo ocurre cuando una aplicación procesa entradas maliciosas que pueden alterar la ejecución de consultas
o comandos.
En Solicitud Fácil, un atacante podría intentar introducir instrucciones SQL maliciosas en los formularios de registro,
inicio de sesión o creación de solicitudes.

Control de seguridad: utiliza SQLAlchemy para gestionar las consultas a la base de datos, reduciendo el riesgo de inyección SQL mediante consultas parametrizadas. Se recomienda verificar que todas las operaciones utilicen parámetros seguros y no construyan consultas mediante concatenación de entradas del usuario.


### A06:2025 - Diseño inseguro

Este riesgo ocurre cuando una aplicación presenta debilidades de seguridad relacionadas con su diseño y funcionamiento.
En Solicitud Fácil, un diseño inadecuado de los permisos podría permitir que los clientes accedan a solicitudes ajenas o realicen operaciones reservadas a los administradores.

Control de seguridad: La aplicación establece roles de usuario y administrador, verifica los permisos desde el servidor y restringe el acceso a las solicitudes según el usuario autenticado.


### A07:2025 - Fallas de autenticación

Este riesgo ocurre cuando los mecanismos de autenticación presentan debilidades que facilitan el acceso no autorizado
a las cuentas de los usuarios.
En Solicitud Fácil, un atacante podría intentar acceder a cuentas de clientes mediante contraseñas robadas o múltiples
intentos de inicio de sesión.

Control de seguridad: La aplicación utiliza Argon2 para proteger las contraseñas y Flask-Limiter para restringir los intentos de inicio de sesión a cinco por minuto. Se recomienda comprobar la eficacia de esta limitación y evaluar medidas adicionales frente a intentos automatizados de acceso.


### A08:2025 - Fallas de integridad de software o datos

Este riesgo ocurre cuando una aplicación no verifica adecuadamente la integridad de los componentes o datos
utilizados durante su funcionamiento.
En Solicitud Fácil, la incorporación de componentes comprometidos o modificaciones no autorizadas podría
afectar la integridad del sistema y de las solicitudes.

Control de seguridad: Se recomienda verificar la procedencia de las dependencias, controlar los cambios del código
mediante GitHub y utilizar herramientas de análisis de seguridad antes del despliegue.


### A09:2025 - Fallas de registro y alertas de seguridad

Este riesgo ocurre cuando una aplicación no registra adecuadamente los eventos de seguridad o no permite
detectar actividades sospechosas.
En Solicitud Fácil, la ausencia de registros suficientes podría dificultar la identificación de accesos no
autorizados o modificaciones indebidas de solicitudes.

Control de seguridad: SolicitudFácil registra eventos de autenticación, intentos fallidos y cambios de estado de las solicitudes. Se recomienda verificar que los registros permitan identificar actividades sospechosas sin exponer información sensible e incorporar mecanismos de alerta ante eventos críticos.


### A10:2025 - Manejo incorrecto de condiciones excepcionales

Este riesgo ocurre cuando una aplicación no controla adecuadamente los errores o situaciones inesperadas
durante su funcionamiento.
En Solicitud Fácil, un error no controlado podría provocar interrupciones del servicio o exponer información técnica
sobre el funcionamiento interno de la aplicación.

Control de seguridad: La aplicación utiliza respuestas personalizadas para errores 403 y 404, y registra fallos
en la verificación de la base de datos. Se recomienda controlar las excepciones y evitar mostrar información
sensible en los mensajes de error.


## 3. Identificación y evaluación de riesgos de seguridad

Se identificaron cinco escenarios de riesgo relacionados con
la configuración, autenticación y control de acceso de
SolicitudFácil. El análisis se fundamenta en la revisión del
código fuente y el modelo de amenazas STRIDE del CHECK 1.

Las puntuaciones CVSS v3.1 representan la gravedad potencial
de cada escenario bajo las condiciones descritas. No constituyen
evidencia de explotación exitosa.

### Riesgo 1. Uso de clave secreta predeterminada

**CWE:** CWE-798 - Uso de credenciales codificadas.

**Evidencia:** En app.py, SECRET_KEY utiliza una clave
predeterminada cuando no existe la variable de entorno.

**Impacto:** Si se utiliza esta clave conocida, un atacante
podría falsificar cookies de sesión y comprometer cuentas.

**CVSS v3.1:** 9.1 - Crítico.

**Vector:** CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:H/I:H/A:N

**Mitigación:** Exigir una clave secreta robusta mediante
variables de entorno y evitar valores predeterminados conocidos.


### Riesgo 2. Cookies de sesión sin atributo Secure

**CWE:** CWE-614 - Información sensible en cookies sin Secure.

**Evidencia:** La configuración predeterminada de
COOKIE_SECURE es false.

**Impacto:** Si la aplicación permite conexiones HTTP,
las cookies podrían transmitirse sin cifrado y quedar
expuestas a interceptación.

**CVSS v3.1:** 5.9 - Medio.

**Vector:** CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:N/A:N

**Mitigación:** Activar COOKIE_SECURE=true en producción,
utilizar HTTPS y verificar la configuración de las sesiones.


### Riesgo 3. Acceso no autorizado a solicitudes

**CWE:** CWE-639 - Omisión de autorización mediante una clave controlada por el usuario.

**Evidencia:** El sistema administra solicitudes asociadas a clientes. El código incorpora filtrado por usuario, por
lo que se requiere comprobar que no existan rutas que permitan consultar solicitudes ajenas.

**Impacto:** Si falla la autorización, un cliente podría acceder a información privada de otros usuarios.

**CVSS v3.1:** 6.5 - Medio.

**Vector:** CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:H/I:N/A:N

**Mitigación:** Verificar la propiedad de cada solicitud desde el servidor y realizar pruebas con diferentes usuarios.


### Riesgo 4. Ataques de fuerza bruta

**CWE:** CWE-307 - Restricción inadecuada de intentos excesivos de autenticación.

**Evidencia:** El inicio de sesión utiliza Flask-Limiter con un límite de cinco solicitudes por minuto. Es necesario
verificar su eficacia y persistencia.

**Impacto:** Si la limitación puede eludirse, un atacante podría realizar intentos automatizados para comprometer
cuentas de clientes o administradores.

**CVSS v3.1:** 7.4 - Alto.

**Vector:** CVSS:3.1/AV:N/AC:H/PR:N/UI:N/S:U/C:H/I:H/A:N

**Mitigación:** Verificar el funcionamiento de Flask-Limiter, utilizar almacenamiento persistente y supervisar los
intentos fallidos de autenticación.


### Riesgo 5. Modificación no autorizada de solicitudes

**CWE:** CWE-862 - Falta de autorización.

**Evidencia:** La aplicación permite actualizar estados mediante una función administrativa protegida por roles.
Se requiere comprobar que un cliente no pueda ejecutar esta operación.

**Impacto:** Si falla la validación de permisos, un cliente podría modificar estados de solicitudes sin autorización,
afectando la integridad del seguimiento.

**CVSS v3.1:** 6.5 - Medio.

**Vector:** CVSS:3.1/AV:N/AC:L/PR:L/UI:N/S:U/C:N/I:H/A:N

**Mitigación:** Mantener la autorización del lado del servidor y comprobar mediante pruebas que solamente los
administradores puedan modificar estados.


## 4. Priorización de riesgos de seguridad

La priorización de los riesgos de Solicitud Fácil se establece considerando su impacto potencial sobre la confidencialidad, integridad y disponibilidad de la información, así como los controles de seguridad existentes.

| Prioridad | Riesgo | Nivel preliminar | Justificación |
|---|---|---|---|
| 1 | Clave secreta predeterminada | Alta | Una clave conocida podría comprometer la integridad de las sesiones y facilitar la suplantación de usuarios. |
| 2 | Cookies sin atributo Secure | Alta | Si se utiliza HTTP, las cookies de sesión podrían transmitirse sin cifrado y quedar expuestas. |
| 3 | Acceso no autorizado a solicitudes | Alta | Podría permitir la consulta de información privada de otros clientes o el uso indebido de funciones administrativas. |
| 4 | Ataques de fuerza bruta | Media | Los intentos automatizados podrían comprometer cuentas si la limitación de solicitudes resulta insuficiente. |
| 5 | Modificación no autorizada de solicitudes | Media | Podría alterar el seguimiento de los reclamos y afectar la integridad de la información. |

### Justificación de la priorización

Se recomienda corregir primero la configuración de la clave secreta y las cookies de sesión, debido al riesgo que representan para la autenticación y la protección de las sesiones de los usuarios. Posteriormente, se deben verificar los controles de acceso, la protección frente a intentos automatizados de inicio de sesión y las restricciones para modificar solicitudes, con el fin de preservar la confidencialidad e integridad de la información de los clientes. Esta priorización es preliminar y deberá ajustarse según los resultados de las pruebas de seguridad y la evaluación CVSS.
