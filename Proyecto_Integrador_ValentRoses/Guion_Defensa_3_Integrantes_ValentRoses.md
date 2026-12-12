# Guion de Defensa Final del Proyecto Integrador (Grupo 4 - ValentRoses S.A.)

**Duración total recomendada:** 10 a 11 minutos (~3,5 minutos por integrante) + espacio para preguntas del tribunal.  
**Presentación:** `Presentacion_Final_PI_Grupo4_ValentRoses.pptx` (12 diapositivas con notas del orador integradas).

---

## División Equitativa del Equipo (3 Bloques)

| Bloque | Expositor | Diapositivas | Tiempo | Enfoque principal |
| :---: | :--- | :---: | :---: | :--- |
| **1** | **Angel Stalim Aucancela Tamay** | 1 a 4 | ~3 min 45 s | Origen de la idea real en ValentRoses, problemática en papel, objetivos, integración de 5 materias y **App Móvil Offline-First**. |
| **2** | **Guido Fernando Rea Valverde** | 5 a 8 | ~3 min 40 s | **Gobierno de TI** (COBIT 2019, ISO 38500, RACI, ABC), **Seguridad Informática** (DMZ/LAN, JWT/RBAC, 30/30 pruebas), **GCS (Git)** y **Metodología científica**. |
| **3** | **Felipe Renato Ricaurte Solis** | 9 a 12 | ~3 min 20 s | **Resultados del piloto (n = 120)**, **Usabilidad SUS (n = 10)**, discusión con rigor científico, **conclusiones, recomendaciones** y cierre. |

---

## Guion Detallado y Transiciones Naturales

### Bloque 1: Angel Stalim Aucancela Tamay (Diapositivas 1 - 4)
- **Diapositiva 1 (Portada · 0:30):** Saluda al tribunal, presenta el título oficial del proyecto en **ValentRoses S.A. (Tabacundo)** y menciona que el equipo presentará en 3 bloques integrando las 5 materias del séptimo semestre.
- **Diapositiva 2 (Problema e idea inicial · 1:10):** Explica cómo nació la idea a partir de la operación real en los invernaderos de ValentRoses: el monitoreo de **ácaros, trips y botritis** se hacía en papel y se pasaba a Excel al final del día (`312,5 min` de demora, `11,7 %` errores, `86,7 %` completitud), provocando fumigaciones generalizadas y riesgo de rechazo de lotes.
- **Diapositiva 3 (Objetivos y 5 materias · 0:55):** Lee de forma resumida el objetivo general y cómo el equipo articuló las 5 asignaturas (App Móviles, Gobierno TI, Seguridad, GCS y Doc. Científicos).
- **Diapositiva 4 (App Móvil Offline-First · 1:10):** Explica la app nativa en **Android (Kotlin + SQLite)** con catálogo único `bloque -> nave -> cama -> cuadro`, geolocalización de focos, sincronización en lote contra la **API .NET 8 (Dapper)** (`60/60` registros en `2,6 s` sin señal) y mapas de calor en **Angular (PrimeNG)**.
- **Frase de pase a Guido:** *"Con la solución móvil funcionando en campo, ahora Guido explicará cómo gobernamos, aseguramos y validamos metodológicamente todo el sistema."*

### Bloque 2: Guido Fernando Rea Valverde (Diapositivas 5 - 8)
- **Diapositiva 5 (Gobierno de TI · 1:05):** Explica la separación entre **Gobierno (EDM - ISO/IEC 38500:2024)** y **Gestión (PBRM - COBIT 2019)**, el Comité de TI, la Matriz RACI, el costeo ABC (`USD 45/bloque/mes`, `USD 35/ha Wi-Fi`, `USD 0,008/tallo`) y la meta de `SLA >= 99,80 %`.
- **Diapositiva 6 (Seguridad Informática · 0:55):** Destaca la segmentación **DMZ/LAN** (`IIS HTTPS 443` vs. `SQL Server` en LAN con puerto `1433` bloqueado), **JWT/RBAC** (monitoreador, supervisor, admin), consultas parametrizadas Dapper, respaldos diarios **NAS + UPS 6 kVA** y cumplimiento **ISO/IEC 27001:2022 / LOPDP**.
- **Diapositiva 7 (Pruebas 30/30 y GCS · 0:55):** Presenta el resultado de las **30/30 pruebas técnicas y de seguridad** (`15` tramas mal formadas rechazadas + `15` accesos no autorizados bloqueados, respaldadas en Postman y script) y el control de cambios en **Git (BAI06/BAI10)** por ramas y tags (`v1.0.0-piloto`).
- **Diapositiva 8 (Metodología · 0:45):** Explica el diseño cuasiexperimental pre-post (`n = 120`: 60 papel/Excel + 60 móvil), los 10 usuarios del cuestionario **SUS** y las pruebas estadísticas (*U* de Mann-Whitney, *t* de Student y exacta de Fisher con `α = 0,05`).
- **Frase de pase a Felipe:** *"Con esta base técnica y metodológica, Felipe les presentará los resultados obtenidos en el piloto y las conclusiones finales."*

### Bloque 3: Felipe Renato Ricaurte Solis (Diapositivas 9 - 12)
- **Diapositiva 9 (Resultados n = 120 · 1:05):** Explica la gráfica comparativa: reporte agronómico bajó de `312,5` a `4,6 min` (`-98,5 %`, `p < 0,001`), captura por cama de `3,9` a `1,4 min` (`-64,1 %`, `p < 0,001`), completitud llegó al `100 %` (`p = 0,006`) y `60/60` registros offline sincronizados en `2,6 s`.
- **Diapositiva 10 (SUS y transparencia científica · 1:00):** Destaca el puntaje **SUS de `85,2 ± 4,9 / 100`** (excelente tras solo 20 min de inducción) y recalca el rigor científico del grupo: los errores bajaron de `11,7 %` a `1,7 %` (`p = 0,061`, no significativo aún con `n = 60`), y las metas de ahorro químico (`>= 12 %`) y merma (`< 0,5 %`) se declaran como proyecciones a verificar en 2 ciclos de exportación.
- **Diapositiva 11 (Conclusiones y recomendaciones · 0:55):** Sintetiza las 4 conclusiones alineadas a cada objetivo y las recomendaciones prácticas (despliegue por bloques, pruebas mensuales de restauración NAS, cifrado SQLite e integración futura con postcosecha y ERP).
- **Diapositiva 12 (Cierre · 0:20):** Agradece al tribunal, al tutor (Ing. Diego Paul Palma Rivera) y a ValentRoses S.A., y abre el espacio de preguntas indicando que toda la evidencia técnica está en `github.com/Fereris-Coder/7mo-U`.

---

## Reparto Rápido para Preguntas del Tribunal
- **¿Cómo funciona la finca / la app offline / el catálogo?** -> Responde **Angel**.
- **¿Cómo protegen SQL Server / COBIT / RACI / Git / las 30 pruebas?** -> Responde **Guido**.
- **¿Por qué `p = 0,061` en errores / cómo calcularon el SUS / qué falta para producción?** -> Responde **Felipe**.
