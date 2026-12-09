# Actividad 1.5 — Recolección Documental y Auditoría Funcional Fase 1 (Frontend)

> **Proyecto:** Sistema de Gestión de Emprendedores (Fase 1) + Módulo SIME (Fase 2)  
> **Entidad Beneficiaria:** GAD Municipal de San Miguel de Ibarra  
> **Área:** Equipo de Desarrollo Frontend  
> **Responsable:** Fernando Raul Castro Querembas  
> **Líder de Área:** Felipe Renato Ricaurte Solis  
> **Fecha:** Diciembre 2026  

---

## 1. Objetivo
Contrastar la documentación oficial entregada (*Manual del Usuario v2*, *Manual Técnico V3* y *Diccionario de Datos SIME v1.5*) contra la implementación real en el repositorio `municipio-ibarra-frontend`, identificando el estado exacto de cada módulo y las brechas visuales o funcionales a cubrir por el equipo.

---

## 2. Documentación Base Analizada
1. `Manual del Usuario-2.docx` — Recorrido funcional de 16 secciones (Portal, Wizard de 6 pasos, Login, Dashboard, Emprendimientos, Emprendedores, Usuarios y anexo de Modelo de Negocio).
2. `Manual_Tecnico_Sistema_Gestion_Emprendedores_V3_FINAL.pdf` — Arquitectura, roles (`ADMIN`, `SUPERVISOR`, `PASANTE`, `LECTOR`) y reglas de catálogos dinámicos.
3. `Diccionario_Datos_db_sime_v1_Ibarra_v1.5.docx` / `db_modeloemp_extension_SIME.sql` — Estructura de las 28 tablas nuevas del módulo SIME.

---

## 3. Matriz Comparativa: Manual de Usuario vs. Sistema Actual

| # | Módulo en Manual de Usuario | Ruta en Frontend (`src/app`) | Estado Actual | Observaciones / Brechas Detectadas |
|---|---|---|---|---|
| 1 | Portada / Landing Pública | `/` (`src/features/landing`) | Implementado con cambio de regla | El botón **"Registrar Emprendimiento"** solo aparece si existe sesión activa (`session` en `hero.tsx`). No aparece para visitantes anónimos. |
| 2 | Consulta Pública de Estado | *(Removida en rama previa)* | Pendiente / Por validar con GAD | En el historial Git (`feature/remove-unused-landing-actions`) se ocultaron acciones públicas porque el registro lo opera personal municipal autenticado. |
| 3 | Wizard Registro Emprendedor (Pasos 1 a 6) | `/registro` (`src/features/registro-emprendedor`) | Implementado | Incluye Pago inicial, Datos personales, Situación actual, Intenciones, Info del emprendimiento (condicional) y Asistencia técnica + Zustand store. |
| 4 | Inicio de Sesión | `/iniciar-sesion` y `/login` | Implementado | Autenticación JWT conectada a `auth.service.ts` y manejo de sesión/roles (`role.service.ts`). |
| 5 | Dashboard de Gestión | `/inicio` (`src/features/dashboard`) | Implementado | Tarjetas de indicadores y gráficas estadísticas alimentadas por `dashboard.service.ts`. |
| 6 | Gestión de Emprendimientos | `/emprendimientos` y `/emprendedores/[id]/emprendimiento/nuevo` | Implementado | Listado paginado, creación de múltiples emprendimientos por emprendedor, edición y eliminación. |
| 7 | Gestión de Emprendedores | `/emprendedores` y `/emprendedores/[id]/editar` | Implementado | Tabla general con búsqueda global, vista detalle, edición de datos personales y activación/desactivación. |
| 8 | Formularios Complementarios | `/formularios/asistencia` y `/formularios/referencia` | Implementado | Vistas administrativas de seguimiento técnico y referencias. |
| 9 | Gestión de Usuarios | `/usuarios` (`src/features/usuarios`) | Implementado | Administración de usuarios municipales, asignación de roles y vigencia. |
| 10 | Módulo SIME (Modelo de Negocio - 16 Pasos) | `/asesorias/modelo-negocio` | En integración E2E | Interfaz de 16 pasos, simulador a 20 trimestres, Canvas, FODA y generador `.docx` (`generate-modelo-negocio-docx.ts`) creados; requiere validación E2E contra endpoints SIME del Backend. |
| 11 | Reportes PDF | `/reportes/[slug]` y `/api/reportes/[slug]/pdf` | Implementado (Fase 1) | Generación con `@react-pdf/renderer`; falta homologar formato PDF final del documento SIME junto al `.docx`. |

---

## 4. Hallazgo Crítico Documentado ("Registrar Emprendimiento" en Portada)
Durante las pruebas preliminares de los equipos se reportó que en la página principal (`/`) no aparecía el botón **Registrar Emprendimiento** mostrado en capturas antiguas.  
* **Causa raíz verificada en código (`src/features/landing/components/hero.tsx`, líneas 24–54):** El componente evalúa `{session ? (<Link href="/registro">Registrar Emprendimiento</Link> ...) : (<Link href="/iniciar-sesion">Iniciar Sesión</Link>)}`.
* **Explicación funcional:** La cohorte anterior restringió el acceso al registro únicamente a funcionarios/pasantes con sesión iniciada. Una vez autenticado con credenciales válidas (`admin.ibarra` / `pasante`), tanto el botón en portada como la ruta `/registro` se habilitan correctamente.
