## Descripción de la aplicación
SolicitudFácil es una aplicación web orientada a la atención al cliente de una empresa comercial. Su propósito es facilitar la comunicación entre la empresa y sus clientes mediante el registro, administración y seguimiento de consultas, reclamos y solicitudes relacionadas con productos y servicios.
La plataforma permite que los clientes registren sus casos y consulten su estado de atención, mientras que el personal administrador puede revisar las solicitudes y actualizar su estado, contribuyendo a una gestión más organizada y eficiente del servicio al cliente.

### Tipos de usuarios y roles
Cliente:	Registrarse, iniciar sesión, registrar consultas o reclamos y consultar únicamente sus propias solicitudes.
Administrador:	Consultar las solicitudes de todos los clientes, revisar los casos y actualizar sus estados de atención

### Datos que maneja la aplicación
La aplicación almacena los siguientes datos:
- Datos de usuario: nombre de usuario, contraseña protegida mediante hash y rol asignado.
- Datos de solicitudes: número de identificación, asunto, descripción y estado.
- Datos de seguimiento: fecha de creación y actualizaciones del estado.
- Datos de seguridad: información de eventos de inicio y cierre de sesión, intentos fallidos y cambios de estado registrados en los logs.


  ### Identificación de activos y criticidad
| N.º | Activo                 |       Descripción                            | Criticidad |
| 1   | Datos de clientes      | Información de las cuentas registradas.      | Alta |
| 2   | Credenciales           | Contraseñas almacenadas mediante hash.       | Alta |
| 3   | Base de datos SQLite   | Almacena usuarios y solicitudes.             | Alta |
| 4   | Sesiones               | Mantienen la autenticación de los usuarios.  | Alta |
| 5   | Solicitudes            | Contienen consultas y reclamos de clientes.  | Alta |
| 6   | Roles y permisos       | Controlan las funciones de cada usuario.     | Alta |
| 7   | Backend Flask          | Procesa las operaciones y reglas de negocio. | Alta |
| 8   | Interfaz web           | Permite la interacción con la aplicación.    | Media |
| 9   | Clave secreta          | Protege las sesiones de Flask.               | Alta |
| 10  | Registros de auditoría | Permiten revisar eventos y actividades.      | Media |
| 11  | Código fuente          | Archivos y configuración de la aplicació.    | Alta |
| 12  | Servidor de alojamiento| Permite publicar la aplicación en Render.    | Alta |


### Diagrama de flujo de datos (DFD)
<img src="https://github.com/user-attachments/assets/d6d2f684-73a1-4c09-8848-b42e0edf4eb3" alt="SolicitudFácil_ Diagrama de Arquitectura Web" width="1536" height="1024">  

                                      







### Identificación de Amenazas – Tabla STRIDE

**Aplicación:** SolicitudFácil – Plataforma Web de Atención al Cliente.

| Tipo de amenaza (STRIDE) | Descripción de la amenaza | Posible escenario | Impacto potencial | Probabilidad | Mitigación propuesta |
|---|---|---|---|---|---|
| **Spoofing (Suplantación)** | Un atacante suplanta la identidad de un cliente. | Utiliza credenciales robadas para ingresar a una cuenta. | Acceso no autorizado a información de clientes. | Alta | - Hash de contraseñas con Argon2id.<br>- Limitación de intentos de acceso.<br>- Autenticación segura. |
| **Spoofing (Suplantación)** | Un atacante intenta hacerse pasar por administrador. | Utiliza una cuenta comprometida para acceder al panel administrativo. | Acceso a funciones restringidas. | Media | - Validación de roles.<br>- Protección de credenciales administrativas.<br>- Acceso administrativo controlado. |
| **Tampering (Alteración)** | Modificación no autorizada de solicitudes. | Un cliente intenta alterar una solicitud registrada por otro cliente. | Pérdida de integridad de la información. | Media | - Validar la propiedad de las solicitudes.<br>- Control de acceso desde el backend. |
| **Tampering (Alteración)** | Modificación indebida del estado de atención. | Un cliente intenta cambiar un reclamo de pendiente a resuelto. | Alteración del seguimiento de los casos. | Media | - Permitir cambios únicamente al administrador.<br>- Validar las operaciones en el servidor. |
| **Repudiation (Repudio)** | Ausencia de registros suficientes de las acciones realizadas. | Un cliente niega haber registrado una solicitud. | Dificultad para comprobar las actividades. | Media | - Registrar eventos de creación.<br>- Conservar fecha e identificador del usuario. |
| **Repudiation (Repudio)** | Un administrador niega haber actualizado una solicitud. | Se modifica el estado de un reclamo y no existe evidencia suficiente de la acción. | Falta de trazabilidad y control administrativo. | Media | - Registrar cambios de estado.<br>- Identificar al administrador responsable. |
| **Information Disclosure (Divulgación de información)** | Exposición de solicitudes pertenecientes a otros clientes. | Un usuario intenta consultar reclamos ajenos mediante una solicitud manipulada. | Exposición de información privada. | Alta | - Restringir consultas por usuario autenticado.<br>- Verificar permisos en el backend. |
| **Information Disclosure (Divulgación de información)** | Exposición de credenciales de acceso. | Un atacante obtiene acceso a la base de datos e intenta recuperar las contraseñas. | Compromiso de cuentas de clientes. | Media | - Utilizar Argon2id.<br>- Proteger la base de datos.<br>- No almacenar contraseñas en texto plano. |
| **Denial of Service (Denegación de servicio)** | Saturación del sistema mediante intentos repetitivos de acceso. | Un atacante realiza múltiples intentos de inicio de sesión. | Indisponibilidad temporal del servicio. | Alta | - Implementar Rate Limiting.<br>- Limitar intentos de autenticación. |
| **Denial of Service (Denegación de servicio)** | Sobrecarga del servidor mediante solicitudes repetitivas. | Un atacante envía numerosas solicitudes al sistema para consumir recursos. | Interrupción o lentitud de la aplicación. | Media | - Limitar solicitudes por IP.<br>- Supervisar el consumo de recursos. |
| **Elevation of Privilege (Elevación de privilegios)** | Un cliente intenta acceder a funciones exclusivas del administrador. | Ingresa directamente a una dirección del panel administrativo. | Acceso no autorizado a información y funciones administrativas. | Alta | - Control de acceso por roles.<br>- Validación de permisos en el servidor. |
| **Elevation of Privilege (Elevación de privilegios)** | Un cliente intenta modificar su propio rol. | Manipula una solicitud para obtener permisos de administrador. | Pérdida del control de acceso de la aplicación. | Media | - Impedir cambios de rol desde formularios públicos.<br>- Validar los privilegios en el backend. |

### Resumen de amenazas

| Categoría STRIDE | Cantidad |
|---|---:|
| Spoofing (Suplantación) | 2 |
| Tampering (Alteración) | 2 |
| Repudiation (Repudio) | 2 |
| Information Disclosure (Divulgación) | 2 |
| Denial of Service (Denegación) | 2 |
| Elevation of Privilege (Elevación) | 2 |
| **Total** | **12** |


