# Check 6: Despliegue seguro en la nube — SolicitudFácil

## 1. Resumen y evidencias del despliegue

**SolicitudFácil** es una aplicación web orientada a la atención al cliente de una empresa comercial. Facilita el registro, administración y seguimiento de consultas, reclamos y solicitudes relacionadas con productos y servicios, contando con roles diferenciados de Cliente y Administrador y operando exclusivamente con datos ficticios.

| Evidencia | Detalle |
| :--- | :--- |
| **URL pública de la aplicación** | <https://proyecto-final-solicitud-facil.onrender.com/> |
| **Ejecución del pipeline de despliegue** | <https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/actions/runs/51130900825> |
| **Entorno de ejecución** | Render Web Service — Plan gratuito |

## 2. Flujo de despliegue en Render

1. **Publicación y fijación de imagen en GHCR:** Tras superar SAST (SonarQube), escaneo de dependencias, análisis de contenedor sin `root` con Trivy, generación de SBOM y aprobación del entorno `production`, la imagen queda publicada en GHCR identificada por tag inmutable o digest SHA-256.
2. **Configuración del Web Service en Render:** Se crea un servicio web basado en imagen existente (*Existing Image*) apuntando a la imagen aprobada en GHCR. El *Deploy Hook URL* de Render se almacena exclusivamente como secreto en GitHub Actions (`RENDER_DEPLOY_HOOK_URL`), nunca en el código fuente.
3. **Disparo controlado desde GitHub Actions:** El job de despliegue, vinculado al entorno protegido `production`, invoca el *Deploy Hook* de Render mediante una petición `POST` autenticada y verifica que la aplicación responda en `/health`.

## 3. Cuadro de configuración segura en producción

| Componente / Control | Configuración requerida en SolicitudFácil | Verificación / Evidencia |
| :--- | :--- | :--- |
| **HTTPS / TLS** | Tráfico público exclusivamente por `https://...onrender.com`. | <https://proyecto-final-solicitud-facil.onrender.com/> |
| **Cookies de sesión** | Atributos `HttpOnly`, `Secure` y `SameSite=Lax` (o `Strict`) activos en la cookie de sesión, junto con cierre de sesión real que invalide la sesión en servidor. | Inspeccionar *DevTools > Application > Cookies* o cabecera `Set-Cookie` tras iniciar sesión en la URL pública. |
| **Modo debug** | Desactivado en producción (`DEBUG=false`, `APP_ENV=production` o equivalente del framework). | Provocar una ruta inexistente (`404`) y confirmar que no se muestran *stack traces* ni rutas internas. |
| **Gestión de secretos** | Claves de sesión/firma, cadenas de conexión y `RENDER_DEPLOY_HOOK_URL` almacenados solo en *Environment Variables* de Render y *GitHub Secrets*. | Captura de variables en Render (valores ocultos) y ejecución en verde de Gitleaks en el pipeline. |
| **Imagen desplegada** | Render ejecuta exactamente la imagen aprobada por el pipeline desde GHCR (tag inmutable o digest `sha256`), sin usuario `root` y escaneada con Trivy. | Coincidencia entre el digest/tag publicado en GitHub Actions y la configuración del Web Service en Render. |
| **Cabeceras de seguridad** | Cabeceras activas: `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Strict-Transport-Security`, `Content-Security-Policy` y `Referrer-Policy`. | Verificar encabezados con `curl -sI` y revisión en [app.py](https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/main/app.py). |
| **Exposición de red y puertos** | Solo se expone el puerto HTTP de la aplicación hacia el proxy inverso de Render; sin bases de datos ni puertos administrativos abiertos al público. | Revisión de `EXPOSE` en `Dockerfile` y configuración de red del servicio en Render. |
| **Disponibilidad y `/health`** | Endpoint `/health` activo devolviendo estado `200 OK` sin exponer versiones internas ni datos sensibles. | Consulta directa a `/health` y ejecución en verde del workflow `monitoreo.yml`. |

## 4. Matriz de responsabilidad compartida (Render vs. Equipo SolicitudFácil)

| Dominio | Qué asegura Render (Proveedor) | Qué asegura el equipo (SolicitudFácil) |
| :--- | :--- | :--- |
| **Sistema operativo** | Mantenimiento, parches y seguridad del sistema operativo del host y de la infraestructura subyacente administrada por la plataforma. | Elegir una imagen base ligera y actualizada en el contenedor, ejecutar el proceso sin privilegios `root` y mantener al día librerías y dependencias. |
| **Red** | Infraestructura de red de la plataforma, enrutamiento perimetral, aislamiento entre servicios y defensas de red gestionadas. | Exponer únicamente el puerto necesario de la aplicación, validar entradas y aplicar controles contra abuso a nivel de aplicación (como límite de intentos en login). |
| **TLS** | Emisión, renovación y terminación de certificados TLS/HTTPS en el dominio público `*.onrender.com`. | Exigir conexiones seguras en la configuración de cookies (`Secure`), evitar contenido mixto y no deshabilitar verificaciones TLS en peticiones salientes. |
| **Imagen** | Descarga de la imagen desde el registro configurado y ejecución del contenedor sobre su entorno de ejecución gestionado. | Construir la imagen en el pipeline CI/CD, escanearla con Trivy, generar el SBOM, evitar usuario `root` y desplegar únicamente la imagen aprobada por tag inmutable o digest `sha256`. |
| **Código** | No audita, corrige ni modifica la lógica de negocio ni los controles de seguridad implementados por el equipo. | Implementar autenticación segura (`Argon2id`/`bcrypt`), control de acceso por rol y objeto (anti-IDOR), consultas parametrizadas/ORM, validación de entradas, manejo de errores sin detalles internos y corrección de hallazgos SAST. |
| **Datos** | Almacenamiento físico y disponibilidad del recurso administrado provisto según el plan activo. | Utilizar exclusivamente datos ficticios, proteger confidencialidad e integridad de solicitudes y clientes mediante autorización en servidor y gestionar respaldos o limpieza de prueba. |
| **Identidades** | Autenticación y control de acceso a la cuenta/panel de Render y a las credenciales propias de la plataforma. | Aplicar mínimo privilegio en accesos del equipo a GitHub, GHCR y Render, hacer cumplir los roles de Cliente y Administrador en la app y rotar accesos cuando sea necesario. |
| **Secretos** | Almacenamiento cifrado e inyección en tiempo de ejecución de las variables de entorno configuradas en el servicio de Render. | Prohibir secretos en el repositorio o prompts de IA, gestionarlos únicamente como variables de entorno en Render y secretos en GitHub Actions, y revocar/rotar de inmediato ante exposición. |
