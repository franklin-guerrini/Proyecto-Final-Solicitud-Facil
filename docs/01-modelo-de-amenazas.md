## Solicitud Facil 
Esta Plataforma web permite registrar, administrar y dar seguimiento a solicitudes de soporte y mantenimiento mediante usuarios y administradores.
Esta descripción corresponde a la aplicación que desarrollamos, sin agregar funcionalidades que todavía no están implementadas.
Su funcionalidad principal permite a los usuarios crear solicitudes, consultar su información y verificar el estado en que se encuentran, mientras que el administrador tiene la posibilidad de revisar todas las solicitudes registradas y actualizar su estado a Recibida, En proceso o Resuelta.

La aplicación está estructurada mediante un backend desarrollado en Python con Flask, una interfaz web (Frontend) elaborada con HTML y CSS, una base de datos SQLite para almacenar la información y un módulo de autenticación y gestión de usuarios que permite establecer diferentes niveles de acceso según el rol. Para su desarrollo y despliegue se utilizan herramientas como GitHub y Render.

El alcance inicial contempla el registro de usuarios, el inicio de sesión, la creación y consulta de solicitudes personales, así como la administración y actualización de sus estados. De esta manera, SolicitudFácil busca ofrecer una solución sencilla, organizada y segura para gestionar solicitudes, facilitando su control y seguimiento mediante una plataforma web.
La aplicación contempla dos tipos de usuarios:
Usuario	Funciones y permisos
Usuario	Registrarse, iniciar sesión, crear solicitudes y consultar únicamente sus propias solicitudes.
Administrador	Consultar todas las solicitudes registradas, identificar al usuario que las creó y actualizar sus estados.
El sistema maneja tres estados para las solicitudes: Recibida, En proceso y Resuelta.
### Datos que maneja la aplicación
La aplicación almacena los siguientes datos:
- Datos de usuario: nombre de usuario, contraseña protegida mediante hash y rol asignado.
- Datos de solicitudes: número de identificación, asunto, descripción y estado.
- Datos de seguimiento: fecha de creación y actualizaciones del estado.
- Datos de seguridad: información de eventos de inicio y cierre de sesión, intentos fallidos y cambios de estado registrados en los logs.
## diagrama de flujo de datos (DFD)<img width="1536" height="1024" alt="SolicitudFácil_ Diagrama de Arquitectura Web" src="https://github.com/user-attachments/assets/d6d2f684-73a1-4c09-8848-b42e0edf4eb3" />
