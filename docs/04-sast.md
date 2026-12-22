# Check 4: análisis estático (SAST)

Proyecto: [SonarQube Cloud](https://sonarcloud.io/summary/overall?id=franklin-guerrini_proyecto-final-solicitud-facil&branch=main)

## Resultado en SonarQube Cloud

Rama `main`, commit `850d100`, 21 de diciembre de 2026.

| Métrica | Resultado |
|---|---|
| Quality Gate | Passed |
| Security | 0 issues abiertos (A) |
| Reliability | 0 issues abiertos (A) |
| Maintainability | 0 issues abiertos (A) |
| Issues aceptados | 0 |
| Duplicación | 0,0 % |
| Cobertura | 0,0 % (sin condición en el Quality Gate) |

## Triage

No hubo issues que corregir ni aceptar.

No hay Security Hotspots pendientes de revisar. SonarQube Cloud indica que este concepto está obsoleto y que esos hallazgos ahora aparecen como issues.

## Análisis complementario

Ejecutado sobre el mismo commit:

| Herramienta | Alcance | Resultado |
|---|---|---|
| Bandit | Código Python (296 líneas) | Sin hallazgos |
| pip-audit | Dependencias de `requirements.txt` (sin versiones fijadas) | Sin vulnerabilidades conocidas |

## Hallazgos corregidos

La guía pide al menos 3. Los análisis anteriores no reportaron ninguno. Pendiente de la indicación del profesor sobre cómo cumplir este punto.

## Evidencias

Capturas en `docs/evidencias/`: resumen de la rama `main`, lista de issues, Security Hotspots y ejecución del workflow en GitHub Actions.
