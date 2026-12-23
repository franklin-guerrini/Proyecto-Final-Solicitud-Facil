# Informe final: Solicitud Fácil

**Universidad Tecnológica de Panamá, Facultad de Ingeniería de Sistemas Computacionales**

**Asignatura:** Aplicaciones Seguras (postgrado) · **Facilitador:** Prof. Juan Antonio Zamora Arosemena

**Entrega:** 23 de diciembre de 2026

**Repositorio:** <https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil>

**URL pública:** <https://proyecto-final-solicitud-facil.onrender.com/>

## 1. Resumen de la aplicación

SolicitudFácil es una aplicación web de atención al cliente para registrar y dar seguimiento a consultas y reclamos. Tiene dos roles: el **cliente** se registra, crea solicitudes y ve solo las suyas; el **administrador** ve todas y cambia su estado (*Recibida*, *En proceso*, *Resuelta*). Usa solo datos ficticios.

Está construida en Python con Flask, SQLAlchemy, Flask-WTF, Flask-Limiter y Argon2; se empaqueta en un contenedor y se despliega en Render.

## 2. Recorrido del ciclo de desarrollo seguro

| **Check** | **Qué se hizo** | **Evidencia** |
|---|---|---|
| 1. Modelo de amenazas | Activos con criticidad, DFD y 12 amenazas STRIDE (2 por categoría) con mitigación. | Modelo de amenazas: <https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/ec5dab8d96add627ebaba958b98cc3c8168dce1f/docs/01-modelo-de-amenazas.md> |
| 2. Vulnerabilidades | Revisión OWASP Top 10:2025 y 5 riesgos con CWE, CVSS 3.1 y prioridad. | Análisis de vulnerabilidades: <https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/ec5dab8d96add627ebaba958b98cc3c8168dce1f/docs/02-analisis-de-vulnerabilidades.md> |
| 3. Desarrollo seguro | 19 controles trazados al código; uso de IA declarado. | controles md:<https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/ec5dab8d96add627ebaba958b98cc3c8168dce1f/docs/03-controles.md> |
| 4. SAST | Quality Gate aprobado, sin issues abiertos; Bandit y pip-audit sin hallazgos; 3 hallazgos de revisión manual. | Sast md: <https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/ec5dab8d96add627ebaba958b98cc3c8168dce1f/docs/04-sast.md> |
| 5. Pipeline | SonarQube, Gitleaks, pip-audit, Trivy, SBOM, Dependabot, CODEOWNERS y entorno production. | Ejecucion a main con publicar aprobado: <https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/actions/runs/51130900825/job/157902843406#logs><br>Pull Request: <https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/pull/23><br>GHCR: `docker pull ghcr.io/franklin-guerrini/proyecto-final-solicitud-facil:f5c0654496191e91206e54809bb59d59a6903027`<br>docs /evidencia: <https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/tree/ec5dab8d96add627ebaba958b98cc3c8168dce1f/docs/evidencias> |
| 6. Nube | Despliegue en Render desde GHCR y matriz de responsabilidad compartida. | Nube md: <https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/ec5dab8d96add627ebaba958b98cc3c8168dce1f/docs/06-nube.md> |
| 7. Monitoreo | /health, registro de eventos, workflow de monitoreo y simulación de fuerza bruta. | Monitoreo: <https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/actions/runs/51209901840><br>Incidente md: <https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/ec5dab8d96add627ebaba958b98cc3c8168dce1f/docs/07-incidente.md> |

### Matriz de responsabilidad Compartida

| **Dominio**           | **Qué asegura Render (Proveedor)**                                                                                                   | **Qué asegura el equipo (SolicitudFácil)**                                                                                                                                                                                        |
|-----------------------|--------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Sistema operativo** | Mantenimiento, parches y seguridad del sistema operativo del host y de la infraestructura subyacente administrada por la plataforma. | Elegir una imagen base ligera y actualizada en el contenedor, ejecutar el proceso sin privilegios root y mantener al día librerías y dependencias.                                                                                |
| **Red**               | Infraestructura de red de la plataforma, enrutamiento perimetral, aislamiento entre servicios y defensas de red gestionadas.         | Exponer únicamente el puerto necesario de la aplicación, validar entradas y aplicar controles contra abuso a nivel de aplicación (como límite de intentos en login).                                                              |
| **TLS**               | Emisión, renovación y terminación de certificados TLS/HTTPS en el dominio público `*.onrender.com`.                                   | Exigir conexiones seguras en la configuración de cookies (Secure), evitar contenido mixto y no deshabilitar verificaciones TLS en peticiones salientes.                                                                           |
| **Imagen**            | Descarga de la imagen desde el registro configurado y ejecución del contenedor sobre su entorno de ejecución gestionado.             | Construir la imagen en el pipeline CI/CD, escanearla con Trivy, generar el SBOM, evitar usuario root y desplegar únicamente la imagen aprobada por tag inmutable o digest sha256.                                                 |
| **Código**            | No audita, corrige ni modifica la lógica de negocio ni los controles de seguridad implementados por el equipo.                       | Implementar autenticación segura (Argon2id/bcrypt), control de acceso por rol y objeto (anti-IDOR), consultas parametrizadas/ORM, validación de entradas, manejo de errores sin detalles internos y corrección de hallazgos SAST. |
| **Datos**             | Almacenamiento físico y disponibilidad del recurso administrado provisto según el plan activo.                                       | Utilizar exclusivamente datos ficticios, proteger confidencialidad e integridad de solicitudes y clientes mediante autorización en servidor y gestionar respaldos o limpieza de prueba.                                           |
| **Identidades**       | Autenticación y control de acceso a la cuenta/panel de Render y a las credenciales propias de la plataforma.                         | Aplicar mínimo privilegio en accesos del equipo a GitHub, GHCR y Render, hacer cumplir los roles de Cliente y Administrador en la app y rotar accesos cuando sea necesario.                                                       |
| **Secretos**          | Almacenamiento cifrado e inyección en tiempo de ejecución de las variables de entorno configuradas en el servicio de Render.         | Prohibir secretos en el repositorio o prompts de IA, gestionarlos únicamente como variables de entorno en Render y secretos en GitHub Actions, y revocar/rotar de inmediato ante exposición.                                      |

### 2.1 De la amenaza a la verificación

| **Amenaza STRIDE**                      | **Riesgo (check 2)**                       | **Control implementado**                                                                  | **Verificación disponible**              |
|-----------------------------------------|--------------------------------------------|-------------------------------------------------------------------------------------------|------------------------------------------|
| Suplantación de cliente o administrador | Clave secreta (CWE-798), cookies (CWE-614) | Argon2id; SECRET_KEY obligatoria de 32+ caracteres; cookie Secure, HttpOnly, SameSite=Lax | Revisión de código                       |
| Alteración de solicitudes y estados     | CWE-862                                    | admin_only y validación de estados                                                        | Prueba: un cliente recibe 403            |
| Divulgación de solicitudes ajenas       | CWE-639                                    | Verificación de propietario; responde 404                                                 | Prueba: otro cliente recibe 404          |
| Repudio                                 | Fallas de registro (A09)                   | Eventos con usuario, IP, ruta e identificador de solicitud                                | Logs de Render                           |
| Denegación de servicio                  | Fuerza bruta (CWE-307)                     | Límite por IP y por usuario; peticiones de máximo 16 KB                                   | Simulación del check 7                   |
| Elevación de privilegios                | Control de acceso roto (A01)               | Rol consultado en la base de datos; el registro público solo crea usuarios                | Prueba: 403 en la ruta de administración |

Las pruebas están en [test_app.py](../tests/test_app.py). Desactivan CSRF y el límite de intentos, por lo que no verifican esos dos controles.

## 3. Decisiones de seguridad más importantes

1.  **Autorización en el servidor, por rol y por objeto.** La interfaz no se considera una barrera. Ver [detalle de solicitud](https://github.com/franklin-guerrini/Proyecto-Final-Solicitud-Facil/blob/ec5dab8/app.py#L254).

2.  **Argon2id y mensajes genéricos en el inicio de sesión.** Un hash ficticio iguala el costo cuando el usuario no existe.

3.  **Cierre de sesión real.** session_version invalida en el servidor las cookies emitidas antes.

4.  **Arranque seguro por defecto.** Sin una clave válida la aplicación no inicia, y la cookie es Secure salvo que se configure lo contrario. Esto mitiga los riesgos 1 y 2 descritos en el check 2.

5.  **Límite de intentos por IP y por usuario.** El segundo sigue actuando, aunque cambie la IP observada.

6.  **Pipeline encadenado.** La imagen se construye tras los controles, se escanea y esa misma imagen se publica y despliega, identificada por el SHA del commit.

## 4. Resultados

**SAST.** SonarQube Cloud reportó Quality Gate *Passed*, 0 issues en seguridad, fiabilidad y mantenibilidad, y 0,0 % de duplicación. La cobertura registrada en el documento del check 4 es 0,0 %.

**Incidente simulado (22 de diciembre).** De 10 intentos contra /login, 5 se registraron como login_failed y 5 como rate_limited, sin accesos exitosos. La contención fue automática.

## 5. Riesgos abiertos y plan de atención

| **Prioridad** | **Riesgo abierto** | **Cómo se atendería** |
|---|---|---|
| Alta | **Sesión sin duración máxima (H1, CWE-613).** La corrección documentada en el check 4 no está en app.py; una cookie en uso se sigue renovando. | Guardar la hora de inicio y rechazar la sesión al superar un máximo. |
| Alta | **IP del cliente mal identificada.** Los logs muestran varias IP privadas (10.x) para una misma simulación, lo que reparte el límite por IP. | Ajustar PROXY_HOPS según la cadena de proxies de Render y repetir la prueba. |
| Media | **Registro concurrente (H2, CWE-362).** Falta capturar IntegrityError; puede producir un error 500. | Capturar la excepción y hacer rollback. |
| Media | **Creación de solicitudes sin límite propio (H3, CWE-770).** Solo aplican los límites generales por IP. | Limitar por usuario las peticiones POST a /nueva. |
| Media | **Bloqueo de cuentas ajenas.** El límite por usuario permite a un tercero impedir temporalmente el acceso de un cliente. | Combinar usuario e IP, con retardo progresivo. |
| Media | **Límites en memoria y sin tope diario en /login.** Se reinician con el servicio. | Almacenamiento persistente y un límite adicional por hora. |
| Media | **Persistencia de datos.** Si no se define DATABASE_URL, SQLite queda en el disco efímero del contenedor. | Usar PostgreSQL administrado y definir respaldos. |
| Media | **Alertas limitadas.** El monitoreo cada 6 horas revisa disponibilidad, cabeceras e imagen, no los eventos de ataque. | Alertas por rate_limited y fallos repetidos. |
| Baja | **Sin MFA para administradores.** | Agregar TOTP. |

## 6. Lecciones aprendidas del uso de IA

- La IA ayudó a revisar el código y orientar controles como Argon2id, cookies seguras y CSRF.

- Sus sugerencias requieren verificación: hubo que corregir rutas de archivos que no coincidían con el repositorio y revisar dependencias antes de incorporarlas.

- Las herramientas automáticas no reportaron H1, H2 ni H3; los encontró una revisión manual asistida por IA (Claude).

- Documentar una corrección no equivale a aplicarla. Cada hallazgo debe cerrarse con su commit, su prueba y su enlace.

## 7. Aporte de cada integrante

Elaborado a partir del historial de commits. Cada integrante debe confirmarlo y completar su nombre.

| **Integrante (usuario de GitHub)** | **Nombre**          | **Aporte**                                                                                                                        |
|------------------------------------|---------------------|-----------------------------------------------------------------------------------------------------------------------------------|
| Pleidy-03                          | *Leidy Palacios*    | Documentos 01 a 03, aplicación Flask y plantillas, declaración de IA, Dockerfile, base del pipeline, pruebas y Dependabot.        |
| franklin-guerrini                  | *Franklin Guerrini* | Configuración de SonarQube, publicación, SBOM y despliegue, monitoreo, límite por usuario y documentación de los checks 4, 6 y 7. |
| securedevpty05                     | *José Quintero*     | Actualización de los documentos de SAST y despliegue; creación inicial del informe.                                               |
| Gil2385                            | *José Gil*          | Dependencias del proyecto y documentación del incidente.                                                                          |

## 8. Conclusión

El proyecto recorre el ciclo desde el diseño hasta la operación, con controles de autenticación, autorización, cadena de suministro y registro de eventos. La simulación mostró que el límite de intentos contiene una ráfaga de fuerza bruta. Las tareas inmediatas son aplicar H1 a H3 y corregir la identificación de la IP del cliente.
