# Plan Maestro - Proyecto Integrador 7mo Semestre (Grupo 4: ValentRoses S.A.)

**Documento Oficial Vigente (27 páginas, APA 7):** `PROYECTO_INTEGRADOR_GRUPO4_VALENTROSES_OFICIAL.docx` / `.pdf`  
**Título Oficial:** *Aplicación móvil para el monitoreo, geolocalización de focos y control de plagas en cultivos florícolas de la empresa ValentRoses S.A. en la ciudad de Tabacundo*  
**Integrantes (Grupo 4):** Felipe Renato Ricaurte Solis · Angel Stalim Aucancela Tamay · Guido Fernando Rea Valverde  
**Tutor:** Ing. Diego Paul Palma Rivera  
**Período Académico:** Octubre 2026 - Marzo 2027 (Módulo de 9 semanas: 26 Oct - 27 Dic 2026)  
**Microsoft Planner PI:** https://planner.cloud.microsoft/ui/web/plan/_D90q2W4ekKvlXuT2oAea2QABaRs/view/board?tid=db49f171-9aed-4477-afdc-bcab069eb75b

---

## 1. Línea Base Oficial del PI (Datos Canónicos a Mantener en Todas las Materias)

| Dimensión | Especificación oficial del PI (27 págs.) |
| :--- | :--- |
| **Aplicaciones Móviles** | App nativa Android (**Kotlin + SQLite Offline-First**) + API REST **.NET 8 (Dapper)** + Portal analítico **Angular (PrimeNG)** con mapas de calor. Catálogo único `bloque -> nave -> cama -> cuadro` y plagas (`ácaros, trips, botritis`). |
| **Gobierno de TI** | Modelo integrado **EDM (ISO/IEC 38500:2024)** y **PBRM (COBIT 2019)**, **ITIL 4**, **TOGAF (10.ª ed.)**, Comité de TI + Comité de Auditoría/Riesgos/Cumplimiento, Matriz RACI (Tabla 2), **Costeo ABC** (`USD 45,00/bloque/mes`, `USD 35,00/ha Wi-Fi`, `USD 0,008/tallo exportado`), meta **SLA ≥ 99,80 %**. Metas proyectadas (no medidas en piloto): ahorro agroquímicos ≥ 12 %, merma < 0,5 %, cero rechazos. |
| **Seguridad Informática** | Segmentación **DMZ/LAN** (IIS en DMZ sobre **HTTPS 443**; **SQL Server** en LAN con puerto **1433** bloqueado al exterior), **JWT/RBAC** (monitoreador, supervisor agrónomo, administrador), consultas parametrizadas Dapper, respaldos diarios **NAS + UPS 6 kVA**, **ISO/IEC 27001:2022**, **NIST CSF 2.0**, **LOPDP (2021)**. |
| **Gestión de Configuración (GCS)** | Alineada a **BAI06 / BAI10** de COBIT 2019: repositorios **Git** con ramas por módulo, revisión de código, etiquetado de versiones y listas de verificación previas al despliegue. |
| **Documentos Científicos (Piloto)** | Diseño cuasiexperimental pre-post (**n = 120**: 60 papel/Excel + 60 app móvil) y usabilidad **SUS (n = 10)**: reporte `312,5 ± 38,4` a `4,6 ± 1,2 min` (`-98,5 %`, *p* < 0,001); captura `3,9 ± 0,8` a `1,4 ± 0,3 min` (`-64,1 %`, *p* < 0,001); errores `11,7 % (7/60)` a `1,7 % (1/60)` (`-85,5 %`, *p* = 0,061, no significativa); completitud `86,7 %` a `100 %` (*p* = 0,006); sincronización offline `60/60` en `2,6 ± 0,5 s`; seguridad `30/30` (15 tramas + 15 accesos); **SUS `85,2 ± 4,9 / 100`** (rango `77,5–92,5`, inducción 20 min). |

---

## 2. Calendario de Entrega Final del PI y Evaluaciones (Corte: 12/12/2026)

| Fecha | Hito / Entregable | Responsable | Estado |
| :--- | :--- | :--- | :---: |
| **Vie 11/12/2026** | Gobierno TI (`Taller 1.7`, `Entrega 6`) + Doc. Científicos (`Semana 7 Actividad`) | Grupo 4 / Felipe | Enviados en Blackboard |
| **Lun 14/12 08:00** | Gobierno TI (`Taller 1.8 COBIT 5`: infografía + `.drawio` editable alineado al PI oficial) | Grupo 4 | Listo para subir |
| **Mar 15 - Mié 16/12** | **Revisión final del PI oficial (27 págs.) con el Tutor (Ing. Diego Paul Palma Rivera)** en Tutoría S8 + Doc. Científicos `Semana 8 Padlet` (16/12) | Grupo 4 / Felipe | Pendiente |
| **Jue 17/12 23:59** | Doc. Científicos `SEMANA 8: ACTIVIDAD` (Borrador final del artículo ajustado a revista) | Felipe | Pendiente |
| **Mié 16 - Vie 18/12** | Preparar **diapositivas de defensa** y **demo en vivo / video respaldo** de la app móvil + portal | Grupo 4 | Pendiente |
| **Vie 18 - Dom 20/12** | **Entrega oficial del Proyecto Integrador (PI)** y **Evaluaciones Parcial II** | Grupo 4 / Individual | Pendiente |
| **Lun 21 - Dom 27/12** | **Evaluaciones Finales** (incl. Gobierno TI Parcial 2 el `22/12`) y cierre de actas | Individual | Pendiente |

---

## 3. Evidencias Técnicas por Validar Antes de la Defensa del PI

1. **App Móvil (Kotlin + SQLite) + API .NET 8 + Portal Angular:** Confirmar con Angel y Guido la demo ejecutable y capturas del catálogo `bloque -> nave -> cama -> cuadro`, modo offline y mapa de calor.
2. **Respaldo estadístico (Anexos 2 y 3):** Mantener en Excel la matriz de las `120` inspecciones (`60` manuales + `60` móviles) y las `10` respuestas del cuestionario SUS (`85,2/100`) para sustentar la Tabla 3.
3. **Evidencia de Seguridad (Anexo 5):** Capturas de las `30/30` pruebas (15 tramas rechazadas + 15 accesos JWT/RBAC bloqueados) y diagrama DMZ/LAN.
4. **Evidencia de GCS (Git):** Repositorio con ramas por módulo, historial de commits y tags de versión visibles.
