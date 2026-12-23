# Informe de Incidente de Seguridad
## Check No. 7 — Monitoreo y respuesta a incidentes

**Asignatura:** Aplicaciones Seguras  
**Módulo:** M7 — Logs y detección de anomalías  
**Aplicación:** Proyecto Final — Solicitud Fácil  
**Infraestructura:** Render  
**Fecha del incidente:** 22 de diciembre de 2026  
**Tipo de incidente:** Intento simulado de fuerza bruta (*Brute Force Attack*) contra el mecanismo de autenticación.

---

### 1. Resumen del incidente

Como parte de las pruebas de seguridad del proyecto, se realizó una simulación controlada de un ataque de fuerza bruta contra el módulo de autenticación de la aplicación web Solicitud Fácil, desplegada públicamente en la plataforma Render.

El objetivo de la prueba fue verificar la capacidad de la aplicación para detectar, registrar y contener múltiples intentos consecutivos de acceso no autorizado.

Para ejecutar la simulación se desarrolló un script en Python denominado `ataque.py`, diseñado para generar solicitudes repetidas al endpoint `/login`. Durante la prueba se realizaron diez intentos de autenticación.

Los primeros cinco intentos fueron rechazados por el mecanismo de autenticación debido a la ausencia de una clave válida. Posteriormente, los cinco intentos adicionales fueron rechazados por el mecanismo de limitación de solicitudes (*rate limiting*), al alcanzarse el umbral de cinco intentos de inicio de sesión.

Los eventos quedaron registrados en los logs de aplicación de Render, permitiendo verificar que los controles implementados funcionaron según lo esperado y evitaron que la secuencia de solicitudes continuara siendo procesada como intentos normales de autenticación.

**Resultado:** El ataque simulado fue contenido satisfactoriamente por los controles de autenticación y limitación de intentos, sin evidencia de acceso exitoso.

### 2. Línea de tiempo del incidente

El 22 de diciembre de 2026 se ejecutó el script `ataque.py` contra el endpoint de autenticación de la aplicación.

La siguiente tabla presenta los diez eventos identificados en los logs de Render, conservando la información registrada por la plataforma.

| No. | Fecha y hora | Evento | Usuario | IP registrada | Endpoint |
|---:|---|---|---|---|---|
| 1 | 18:09:33.485 | login_failed | anon | 10.31.85.82 | /login |
| 2 | 18:09:35.275 | login_failed | anon | 10.27.72.2 | /login |
| 3 | 18:09:36.998 | login_failed | anon | 10.27.72.2 | /login |
| 4 | 18:09:38.585 | login_failed | anon | 10.25.55.42 | /login |
| 5 | 18:09:40.085 | login_failed | anon | 10.27.72.2 | /login |
| 6 | 18:09:40.250 | rate_limited | anon | 10.25.55.42 | /login |
| 7 | 18:09:40.406 | rate_limited | anon | 10.25.55.42 | /login |
| 8 | 18:09:40.554 | rate_limited | anon | 10.25.55.42 | /login |
| 9 | 18:09:40.697 | rate_limited | anon | 10.31.85.82 | /login |
| 10 | 18:09:41.052 | rate_limited | anon | 10.25.55.42 | /login |

**Interpretación de los eventos:**

- **Eventos 1 al 5 — login_failed:** La aplicación recibió solicitudes de autenticación sin una clave válida y registró los intentos como fallidos. En esta primera fase, el mecanismo de autenticación rechazó las solicitudes.
- **Eventos 6 al 10 — rate_limited:** Una vez alcanzado el límite configurado de cinco intentos, las solicitudes adicionales fueron identificadas y rechazadas por el mecanismo de limitación de intentos. La aplicación registró estos eventos con una clasificación diferente, evidenciando la activación del control de seguridad.

En todos los registros se observa el usuario `anon`, indicando que las solicitudes fueron realizadas sin una sesión de usuario autenticada. Asimismo, todos los eventos corresponden al endpoint `/login` y fueron registrados con nivel `INFO`.

### 3. Detección del incidente

La detección se realizó mediante la revisión de los logs de aplicación disponibles en el dashboard de Render.

La evidencia permitió identificar dos comportamientos diferenciados:

1. La generación de múltiples eventos `login_failed` en un intervalo reducido de tiempo, indicando una secuencia anómala de intentos de autenticación.
2. La aparición posterior de eventos `rate_limited`, confirmando que el mecanismo de protección contra intentos repetitivos se activó y rechazó las solicitudes adicionales.

La instrumentación de eventos de seguridad permitió diferenciar los intentos fallidos normales de aquellos que fueron bloqueados por el control de frecuencia.

Adicionalmente, el equipo contaba con el workflow `monitoreo.yml` configurado en GitHub Actions para apoyar las actividades de monitoreo de la aplicación.

### 4. Contención y respuesta

La contención se realizó automáticamente mediante el mecanismo de limitación de intentos de autenticación implementado en la aplicación.

El control establecía un máximo de cinco intentos de inicio de sesión. Al alcanzarse este umbral, las solicitudes adicionales fueron rechazadas y registradas como `rate_limited`.

Las medidas verificadas durante el ejercicio fueron:

- Rechazo de los primeros cinco intentos de autenticación por ausencia de una clave válida.
- Activación del mecanismo de protección al alcanzarse el límite de cinco intentos.
- Rechazo de los cinco intentos adicionales.
- Registro de los diez eventos en los logs de aplicación de Render.
- Conservación de la trazabilidad de los eventos mediante fecha, hora, dirección IP, identificador de usuario y endpoint.

No fue necesario realizar una intervención manual para detener la secuencia simulada, dado que el control implementado respondió automáticamente.

### 5. Evidencias técnicas

Las principales evidencias obtenidas durante el ejercicio son:

| Evidencia | Descripción | Ubicación |
|---|---|---|
| Script de ataque | Script Python utilizado para generar los diez intentos de autenticación. | `ataque.py` |
| Logs de aplicación | Registro de los cinco eventos `login_failed` y cinco eventos `rate_limited`. | Dashboard de Render |
| Workflow de monitoreo | Automatización de monitoreo implementada en GitHub Actions. | `.github/workflows/monitoreo.yml` |
| Aplicación desplegada | Aplicación web utilizada como objetivo de la simulación. | https://proyecto-final-solicitud-facil.onrender.com |

**Captura de evidencia:** Se incorpora la captura del dashboard de Render donde se observan los diez eventos registrados durante la simulación.

### 6. Oportunidades de mejora

Aunque el mecanismo de protección respondió correctamente durante la prueba, se identifican las siguientes oportunidades de mejora:

1. **Alertas automáticas:** Configurar notificaciones por correo electrónico ante la detección de eventos `rate_limited` o patrones repetitivos de autenticación fallida.

2. **Monitoreo de patrones de ataque:** Incorporar indicadores que permitan identificar intentos distribuidos entre diferentes direcciones IP y comportamientos anómalos en el endpoint de autenticación.

3. **Mejorar la trazabilidad:** Complementar los registros con identificadores de correlación que permitan relacionar los eventos de una misma ejecución de prueba.

4. **Revisión del mecanismo de limitación:** Verificar que el límite de intentos se aplique de forma consistente y que su alcance (por IP, usuario o combinación de criterios) esté documentado.

5. **Fortalecer la respuesta a incidentes:** Definir procedimientos para investigar, clasificar y responder a eventos de autenticación sospechosos en un entorno de producción.

### 7. Conclusión

La simulación permitió comprobar el funcionamiento de los mecanismos de monitoreo y protección implementados en la aplicación Solicitud Fácil.

Los resultados demostraron que la aplicación registró correctamente los intentos fallidos de autenticación y activó el mecanismo de limitación de solicitudes al alcanzarse el umbral configurado de cinco intentos.

La transición de eventos `login_failed` a `rate_limited` constituye una evidencia técnica de que el control de seguridad no solamente detectó las solicitudes fallidas, sino que también actuó para impedir la continuación de los intentos de autenticación.

La utilización conjunta del script de simulación en Python, los logs de Render y el workflow de monitoreo en GitHub permitió validar aspectos importantes de la detección y respuesta ante incidentes de seguridad.

En conclusión, el ejercicio cumplió su objetivo: demostrar que la aplicación dispone de mecanismos funcionales para identificar y contener intentos automatizados de acceso no autorizado, reforzando la seguridad del proceso de autenticación.
