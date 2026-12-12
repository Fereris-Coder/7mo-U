# Reporte de Ejecución — 30 Pruebas Técnicas y de Seguridad (Anexo 5)

**Empresa:** Florícola ValentRoses S.A. (Tabacundo, Pichincha, Ecuador)  
**Proyecto Integrador — Grupo 4:** Felipe Renato Ricaurte Solis, Angel Stalim Aucancela Tamay, Guido Fernando Rea Valverde  
**Tutor:** Ing. Diego Paul Palma Rivera  
**Arquitectura evaluada:** App Android nativa (Kotlin + SQLite Offline-First) → API REST .NET 8 (Dapper) en IIS DMZ (HTTPS 443) → SQL Server en LAN (puerto 1433 bloqueado desde el exterior) + Portal Angular (PrimeNG).  
**Marco de control:** ISO/IEC 27001:2022, NIST CSF 2.0, LOPDP (2021), COBIT 2019 (DSS05 / BAI06).

---

## 1. Resumen Ejecutivo de Resultados

| Bloque de Pruebas | Casos | Resultado | Código HTTP Esperado / Obtenido | Estado |
| :--- | :---: | :---: | :---: | :---: |
| **Bloque A:** Tramas mal formadas o fuera de catálogo (`bloque -> nave -> cama -> cuadro`, plagas `ácaros, trips, botritis`) | `TC-01` a `TC-15` | **15 / 15** | `400 Bad Request` | **PASS** |
| **Bloque B:** Accesos sin autorización, JWT inválido/expirado, escalación RBAC (`monitoreador`, `supervisor agrónomo`, `administrador`), SQLi y exposición LAN 1433 | `TC-16` a `TC-30` | **15 / 15** | `401 Unauthorized` / `403 Forbidden` | **PASS** |
| **TOTAL SUITE DE SEGURIDAD Y VALIDACIÓN** | **30 casos** | **30 / 30 (100 %)** | **0 fallos / 0 falsos positivos** | **PASS** |

---

## 2. Matriz Completa de Ejecución (30 Casos)

### Bloque A — Validación de Esquema y Catálogo Jerárquico (15/15 PASS)

| ID | Categoría | Endpoint | Descripción del Caso de Prueba | Esperado | Obtenido | Estado |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| `TC-01` | Catálogo/Esquema | `POST /api/v1/monitoreos` | Bloque inexistente (`B99`) fuera del catálogo `B01–B06` | `400` | `400` | PASS |
| `TC-02` | Catálogo/Esquema | `POST /api/v1/monitoreos` | Nave inexistente (`N15`) fuera del catálogo `N01–N04` | `400` | `400` | PASS |
| `TC-03` | Catálogo/Esquema | `POST /api/v1/monitoreos` | Cama fuera de rango (`C50`, válido `C01–C24`) | `400` | `400` | PASS |
| `TC-04` | Catálogo/Esquema | `POST /api/v1/monitoreos` | Cuadro fuera de catálogo (`Q99`, válido `Q01–Q08`) | `400` | `400` | PASS |
| `TC-05` | Catálogo/Esquema | `POST /api/v1/monitoreos` | Plaga fuera de catálogo (`pulgón`; válidas: `ácaros`, `trips`, `botritis`) | `400` | `400` | PASS |
| `TC-06` | Catálogo/Esquema | `POST /api/v1/monitoreos` | Nivel de incidencia inválido (`Extrema`; válidos: `Baja`, `Media`, `Alta`) | `400` | `400` | PASS |
| `TC-07` | Catálogo/Esquema | `POST /api/v1/monitoreos` | Jerarquía incompleta: omisión del campo `cuadro` | `400` | `400` | PASS |
| `TC-08` | Catálogo/Esquema | `POST /api/v1/monitoreos` | Jerarquía incompleta: campo `bloque` enviado como cadena vacía | `400` | `400` | PASS |
| `TC-09` | Catálogo/Esquema | `POST /api/v1/monitoreos` | Falta el identificador obligatorio `observador_id` | `400` | `400` | PASS |
| `TC-10` | Catálogo/Esquema | `POST /api/v1/monitoreos` | `fecha_captura` con formato no ISO-8601 (`14/10/2026 09:15`) | `400` | `400` | PASS |
| `TC-11` | Catálogo/Esquema | `POST /api/v1/monitoreos` | Trama JSON mal formada (arreglo en lugar de objeto) | `400` | `400` | PASS |
| `TC-12` | Catálogo/Esquema | `POST /api/v1/monitoreos` | Duración `min_captura` negativa (`-2.5`) | `400` | `400` | PASS |
| `TC-13` | Catálogo/Esquema | `POST /api/v1/monitoreos` | `min_captura` con tipo de dato incorrecto (`"dos"`) | `400` | `400` | PASS |
| `TC-14` | Catálogo/Esquema | `POST /api/v1/monitoreos` | Coordenada latitud fuera del perímetro geográfico de Tabacundo (`45.2`) | `400` | `400` | PASS |
| `TC-15` | Catálogo/Esquema | `POST /api/v1/monitoreos` | Campo `observaciones` excede el límite máximo de 500 caracteres | `400` | `400` | PASS |

### Bloque B — Autenticación JWT, Control de Acceso RBAC, SQLi y Segmentación DMZ/LAN (15/15 PASS)

| ID | Categoría | Endpoint / Destino | Descripción del Caso de Prueba | Esperado | Obtenido | Estado |
| :--- | :--- | :--- | :--- | :---: | :---: | :---: |
| `TC-16` | Auth/JWT | `POST /api/v1/monitoreos` | Petición sin encabezado `Authorization` | `401` | `401` | PASS |
| `TC-17` | Auth/JWT | `POST /api/v1/monitoreos` | Encabezado `Authorization` con esquema `Basic` en lugar de `Bearer` | `401` | `401` | PASS |
| `TC-18` | Auth/JWT | `GET /api/v1/reportes/heatmap` | Token JWT truncado / estructura inválida (`abc.def`) | `401` | `401` | PASS |
| `TC-19` | Auth/JWT | `GET /api/v1/reportes/heatmap` | Token JWT con firma HMAC-SHA256 manipulada | `401` | `401` | PASS |
| `TC-20` | Auth/JWT | `POST /api/v1/monitoreos` | Token JWT expirado (`exp < now`) | `401` | `401` | PASS |
| `TC-21` | Auth/JWT | `DELETE /api/v1/usuarios/10` | Token JWT con ataque de algoritmo inseguro `alg: none` | `401` | `401` | PASS |
| `TC-22` | Auth/JWT | `POST /api/v1/monitoreos` | Token JWT con emisor (`iss`) no confiable | `401` | `401` | PASS |
| `TC-23` | Auth/JWT | `POST /api/v1/monitoreos` | Token JWT con audiencia (`aud`) distinta a la API | `401` | `401` | PASS |
| `TC-24` | RBAC | `GET /api/v1/reportes/heatmap` | Rol `monitoreador` intenta acceder a mapa de calor gerencial | `403` | `403` | PASS |
| `TC-25` | RBAC | `PUT /api/v1/catalogos/bloques` | Rol `monitoreador` intenta modificar catálogo maestro de bloques | `403` | `403` | PASS |
| `TC-26` | RBAC | `DELETE /api/v1/usuarios/10` | Rol `supervisor agrónomo` intenta eliminar cuentas de usuario | `403` | `403` | PASS |
| `TC-27` | RBAC | `POST /api/v1/monitoreos/sync` | Rol no reconocido (`invitado`) intenta sincronizar registros | `403` | `403` | PASS |
| `TC-28` | Seguridad/SQLi | `POST /api/v1/monitoreos` | Carga maliciosa SQLi (`'; DROP TABLE Monitoreos; --`) bloqueada (WAF + Dapper parametrizado) | `403` | `403` | PASS |
| `TC-29` | Seguridad/DMZ | `HTTP :80 /api/v1/reportes/heatmap` | Intento de comunicación HTTP sin cifrado TLS (solo HTTPS 443 permitido) | `403` | `403` | PASS |
| `TC-30` | Seguridad/DMZ | `TCP :1433 SQL Server LAN` | Intento de acceso directo desde exterior/DMZ a SQL Server en LAN (puerto 1433 cerrado) | `403` | `403` | PASS |

---

## 3. Reproducibilidad de la Evidencia

- **Suite automatizada local (Python):** ejecutar `python run_security_suite.py` dentro de esta carpeta para reproducir las 30 validaciones (`30/30 PASS`).
- **Colección Postman v2.1:** importar `ValentRoses_30_Pruebas_Seguridad.postman_collection.json` en Postman o ejecutar vía Newman contra la instancia IIS DMZ (`https://api.valentroses.com.ec`).
