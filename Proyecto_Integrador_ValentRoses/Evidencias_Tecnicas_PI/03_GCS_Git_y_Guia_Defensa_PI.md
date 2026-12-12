# Gestión de Configuración de Software (GCS — Git) y Guía de Defensa del Proyecto Integrador

**Empresa:** Florícola ValentRoses S.A. (Tabacundo, Pichincha, Ecuador)  
**Autores (Grupo 4):** Felipe Renato Ricaurte Solis, Angel Stalim Aucancela Tamay, Guido Fernando Rea Valverde  
**Tutor:** Ing. Diego Paul Palma Rivera  
**Alineación normativa:** COBIT 2019 (`BAI06` Gestión de Cambios de TI, `BAI10` Gestión de la Configuración), ITIL 4, ISO/IEC 38500:2024, ISO/IEC 27001:2022, NIST CSF 2.0, LOPDP (2021).

---

## 1. Evidencia de Gestión de Configuración de Software (GCS — COBIT BAI06 / BAI10)

### 1.1 Modelo de Ramas Git (`GitFlow` simplificado)

| Rama | Propósito | Política de Protección y Fusión |
| :--- | :--- | :--- |
| `main` | Línea base de producción (`v1.0.0-piloto`) desplegada en IIS DMZ y paquete APK piloto | Rama protegida; solo recibe merges desde `release/*` o `hotfix/*` tras revisión y `30/30 PASS` |
| `develop` | Rama de integración continua de Android (Kotlin), API .NET 8 (Dapper) y Portal Angular (PrimeNG) | Integración diaria mediante Pull Requests con validación de esquema y build verde |
| `feature/*` | Desarrollo aislado por módulo (`feature/android-sqlite-sync`, `feature/api-jwt-rbac`, `feature/angular-heatmap`) | Se crea desde `develop` y se elimina al fusionarse |
| `release/*` | Congelamiento de versión previo a paso a producción (`release/v1.0.0-piloto`) | Permite únicamente corrección de defectos críticos, actualización de versión y QA final |

### 1.2 Convención de Commits (Conventional Commits)

```text
<tipo>(<alcance>): <descripción breve en imperativo>

Ejemplos trazables a BAI06:
- feat(android-offline): implementar cola SQLite con sincronización automática al reconectar Wi-Fi
- feat(api-dmz): validar catálogo jerárquico bloque-nave-cama-cuadro y plagas en Dapper
- fix(security): rechazar tokens JWT con algoritmo none y bloquear accesos fuera de rol RBAC
- docs(pi-evidencias): agregar libro piloto n=120, encuesta SUS n=10 y suite de 30 pruebas
```

### 1.3 Etiquetado Semántico (Tags de Línea Base — BAI10)

- **`v1.0.0-piloto`**: Línea base oficial validada en el piloto operativo (`n = 120`: 60 Papel/Excel vs. 60 App Móvil; SUS `n = 10` = `85,2 ± 4,9 / 100`; suite de seguridad `30/30 PASS`).
- Trazabilidad completa de artefactos: código fuente, scripts SQL de catálogo, colección Postman v2.1, evidencias estadísticas y documentación oficial de 27 páginas bajo control de versiones.

### 1.4 Lista de Verificación Pre-Despliegue (Checklist BAI06)

- [ ] **Compilación y pruebas:** Build limpio de APK Android, API .NET 8 y bundle Angular PrimeNG; suite de seguridad `run_security_suite.py` con `30/30 PASS`.
- [ ] **Seguridad y secretos:** Sin credenciales, cadenas de conexión SQL ni llaves JWT en el repositorio (uso exclusivo de variables de entorno / IIS Application Pool y `.gitignore`).
- [ ] **Segmentación de red:** IIS publicado únicamente por HTTPS puerto 443 en DMZ; puerto 1433 de SQL Server cerrado hacia redes externas/Wi-Fi de invernaderos.
- [ ] **Respaldo y continuidad:** Respaldo verificado en NAS local antes de migración de esquema y autonomía energética confirmada en UPS de 6 kVA.
- [ ] **Aprobación de cambio:** Registro de cambio aprobado (BAI06) con plan de rollback a la etiqueta Git anterior (`git checkout v1.0.0-piloto`).

---

## 2. Guion de Defensa Oral en Vivo — 5 Minutos (Grupo 4)

Distribución equilibrada para los tres integrantes, articulando las **5 asignaturas del 7mo semestre** con las métricas exactas del documento oficial de 27 páginas.

### Minuto 0:00 – 1:40 | **Felipe Renato Ricaurte Solis** — *Contexto, Arquitectura Empresarial (TOGAF 10) y Gobierno de TI (COBIT 2019 / ISO 38500 / ITIL 4 / Costeo ABC)*
- **Problema en Florícola ValentRoses S.A. (Tabacundo):** El monitoreo fitosanitario en papel y Excel demoraba **312,5 ± 38,4 min** (más de 5 horas) en estar disponible para decisión agronómica, con **11,7 % (7/60)** de errores de transcripción y **86,7 % (52/60)** de completitud jerárquica.
- **Gobierno y Arquitectura:** Alineamos la solución con **TOGAF 10th ed.**, **COBIT 2019 (EDM/PBRM)**, **ISO/IEC 38500:2024** e **ITIL 4**, definiendo un **SLA >= 99,80 %** y transparencia financiera mediante **Costeo ABC**: **USD 45/bloque/mes**, **USD 35/ha Wi-Fi** y **USD 0,008/tallo**.
- **Puente:** *"Con el marco de gobierno y costos claros, Angel detalla la arquitectura técnica offline-first y los controles de ciberseguridad."*

### Minuto 1:40 – 3:20 | **Angel Stalim Aucancela Tamay** — *Arquitectura Móvil/Web, Redes DMZ/LAN y Seguridad (ISO 27001:2022 / NIST CSF 2.0 / LOPDP)*
- **Stack técnico:** App **Android nativa (Kotlin + SQLite Offline-First)** para captura en invernaderos sin cobertura continua, sincronizando contra una **API REST .NET 8 (Dapper)** alojada en **IIS en DMZ (HTTPS 443)**, separada de **SQL Server en LAN (puerto 1433 bloqueado al exterior)**, con **Portal Angular (PrimeNG)** y mapas de calor por jerarquía `bloque -> nave -> cama -> cuadro` y plagas `ácaros, trips, botritis`.
- **Seguridad y continuidad:** Implementamos **JWT + RBAC** (`monitoreador`, `supervisor agrónomo`, `administrador`), cumplimiento **ISO/IEC 27001:2022**, **NIST CSF 2.0** y **LOPDP (2021)**, además de continuidad con **NAS + UPS 6 kVA** y control de versiones **Git (BAI06/BAI10)**.
- **Evidencia:** Suite ejecutable de **30/30 pruebas PASS** (`15/15` tramas mal formadas o fuera de catálogo rechazadas con `400` + `15/15` accesos no autorizados/JWT/RBAC/SQLi/LAN 1433 bloqueados con `401/403`).
- **Puente:** *"Guido presenta ahora la validación empírica del piloto de 120 registros y la evaluación de usabilidad SUS."*

### Minuto 3:20 – 5:00 | **Guido Fernando Rea Valverde** — *Validación Estadística del Piloto (`n = 120`), Usabilidad SUS (`n = 10`) y Conclusiones*
- **Resultados del piloto (`n = 120`: 60 Papel/Excel vs. 60 App Móvil):**
  1. **Disponibilidad del reporte:** de `312,5 ± 38,4 min` a **`4,6 ± 1,2 min`** (**`-98,5 %`**, Mann-Whitney U, `p < 0,001`).
  2. **Captura por cama:** de `3,9 ± 0,8 min` a **`1,4 ± 0,3 min`** (**`-64,1 %`**, t de Student, `p < 0,001`).
  3. **Errores de transcripción:** de `11,7 % (7/60)` a **`1,7 % (1/60)`** (**`-85,5 %`**, Fisher exact bilateral, `p = 0,061`).
  4. **Completitud jerárquica:** de `86,7 % (52/60)` a **`100 % (60/60)`** (**`+13,3 pp`**, Fisher exact bilateral, `p = 0,006`).
  5. **Sincronización sin señal:** **`60/60`** registros en **`2,6 ± 0,5 s`** (0 pérdida).
- **Usabilidad SUS (`n = 10`, 7 monitoreadores y 3 supervisores, inducción 20 min):** **`85,2 ± 4,9 / 100`** (rango `77,5–92,5`, nivel Excelente).
- **Cierre:** Solución probada en campo, segura, gobernable y respaldada con evidencia auditable en Excel, Postman, Python y Git.
