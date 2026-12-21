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
  
### Diagrama de flujo de datos (DFD)<img width="1536" height="1024" alt="SolicitudFácil_ Diagrama de Arquitectura Web" src="https://github.com/user-attachments/assets/d6d2f684-73a1-4c09-8848-b42e0edf4eb3" />
