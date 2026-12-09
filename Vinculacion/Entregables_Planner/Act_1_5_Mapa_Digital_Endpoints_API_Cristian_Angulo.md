# Actividad 1.5 — Recolección de Información Digital (Mapa de Servicios y Endpoints API)

> **Proyecto:** Sistema de Gestión de Emprendedores (Fase 1) + Módulo SIME (Fase 2)  
> **Entidad Beneficiaria:** GAD Municipal de San Miguel de Ibarra  
> **Área:** Equipo de Desarrollo Frontend  
> **Responsable:** Cristian Mauricio Angulo Chiliquinga  
> **Líder de Área:** Felipe Renato Ricaurte Solis  
> **Fecha:** Diciembre 2026  

---

## 1. Objetivo
Levantar el inventario digital de comunicación cliente-servidor del proyecto Frontend (`municipio-ibarra-frontend`), documentando la configuración del cliente HTTP, los servicios REST implementados para Fase 1 y Fase 2 (SIME), y los parámetros de conexión hacia el entorno de pruebas.

---

## 2. Parámetros Digitales de Conexión (Entorno de Pruebas)
* **Variable de entorno Frontend (`.env.local`):** `NEXT_PUBLIC_API_BASE_URL=http://localhost:9000/api`
* **Repositorio Frontend del equipo:** `https://github.com/Fereris-Coder/municipio-ibarra-frontend.git`
* **Repositorio Backend de referencia:** `https://github.com/EdwinMaurizioOrtega/Vinculacion_RestServer_Backend` (`Express 5 + Sequelize + TypeScript`, puerto `9000`).
* **Servidor MariaDB de pruebas (desplegado por área de BD):** `162.246.16.98:3306` — Esquema `db_modeloemp` (incluye extensión SIME v1.5).
* **Cliente HTTP centralizado:** `src/lib/https.ts` (manejo uniforme de encabezados `Authorization: Bearer <token>`, serialización JSON / `FormData` y normalización de errores en `src/lib/get-api-error-message.ts`).

---

## 3. Inventario de Servicios Frontend y Endpoints Consumidos

### 3.1. Seguridad, Usuarios y Fase 1 (SRGE)
| Módulo | Archivo de Servicio en `src/features/` | Funciones / Operaciones | Estado en Frontend |
|---|---|---|---|
| **Autenticación y Roles** | `auth/services/auth.service.ts`, `role.service.ts`, `session.service.ts` | Login JWT, validación de sesión activa, lectura dinámica de permisos y rutas por rol (`rol_ruta_acceso`) | Operativo |
| **Catálogos Fase 1** | `registro-emprendedor/services/catalog.service.ts` | Carga dinámica de sectores, parroquias, género, nivel de instrucción, tipos de asistencia, estados | Operativo (Cero IDs quemados) |
| **Registro y Gestión Emprendedor** | `registro-emprendedor/services/entrepreneur.service.ts`, `entrepreneur-form.service.ts` | Creación por pasos, guardado de borrador, consulta por ID/cédula, actualización y cambio de estado | Operativo |
| **Usuarios Municipales** | `usuarios/services/user.service.ts`, `user-role.service.ts`, `perfil.service.ts` | CRUD de funcionarios, asignación de roles (`ADMIN`, `SUPERVISOR`, `PASANTE`, `LECTOR`) y perfil | Operativo |
| **Dashboard y Reportes** | `dashboard/services/dashboard.service.ts`, `reportes/services/reportes.service.ts` | Métricas agregadas por sector/género/parroquia y datos fuente para reportes PDF (`/api/reportes/[slug]/pdf`) | Operativo |

### 3.2. Extensión Fase 2 — Módulo SIME (Planes de Negocio)
| Servicio en `src/features/modelo-negocio/services/` | Endpoints REST Mapeados | Propósito Técnico |
|---|---|---|
| `sime.service.ts` (`catalogService`) | `GET /sime/catgruposeccion`<br>`GET /sime/catbloquecanvas`<br>`GET /sime/catcuadrantefoda`<br>`GET /sime/catcategoriainsumo`<br>`GET /sime/catunidadmedida`<br>`GET /sime/catcategoriainversion`<br>`GET /sime/cattiposerviciofijo`<br>`GET /sime/catestadomodelo` | Carga concurrente (`Promise.all`) y normalización booleana (`activo`, `es_terminal`) de los 8 catálogos SIME. |
| `modelo-negocio-crud.service.ts` (`modeloNegocioService`) | `GET / POST /sime/modelonegocio`<br>`GET / PUT / DELETE /sime/modelonegocio/:id`<br>`PUT /sime/modelonegocio/:id/estado`<br>+ sub-rutas de las 16 secciones (`introduccion`, `contexto`, `objetivos`, `propuestavalor`, `portafolio`, `costos`, `proyeccion`, `canvas`, `foda`, `progreso`) | Persistencia integral de los 16 pasos del Modelo de Negocio, subida de imágenes de productos y control de progreso (`mn_progreso_modelo`). |

---

## 4. Conclusiones Técnicas para Integración (`Actividad 1.9` y `1.10`)
1. El Frontend ya cuenta con tipado estricto de DTOs (`modelo-negocio-api.types.ts`) y normalizadores de banderas semánticas (`es_terminal`, `activo`), cumpliendo la regla arquitectónica de **cero IDs quemados**.
2. Durante la fase de pruebas integradas se validará con el equipo de Backend que todas las rutas bajo el prefijo `/api/sime/*` estén publicadas y sincronizadas contra el esquema `db_modeloemp` v1.5 en `162.246.16.98`.
