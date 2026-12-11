# Informe Mensual de Actividades — Vinculación con la Sociedad (Diciembre 2026)

> **Estudiante:** Felipe Renato Ricaurte Solis  
> **Rol en el Proyecto:** Líder del Área de Frontend  
> **Proyecto:** Sistema de Gestión de Emprendedores (Fase 1) + Módulo SIME — Planes de Negocios (Fase 2)  
> **Entidad Beneficiaria:** GAD Municipal de San Miguel de Ibarra — Unidad de Desarrollo Económico Local  
> **Periodo Reportado:** 01 al 09 de diciembre de 2026  
> **Total de Horas Cumplidas:** **24 horas**  

---

## 1. Resumen Ejecutivo del Mes
Durante el periodo del 01 al 09 de diciembre de 2026 se lideró la gestión técnica, documental y operativa del equipo de **Frontend (7 integrantes)** en el repositorio oficial (`https://github.com/Fereris-Coder/municipio-ibarra-frontend.git`) y en el tablero **Microsoft Planner (`Vinculación O26M27`)**. Se completaron avances críticos de programación en la rama `develop` (seguridad por roles, catálogos dinámicos y módulo SIME v1.5), se elaboraron y cargaron los entregables documentales de las **Actividades 1.5, 1.6 y 1.8**, y se brindó soporte técnico directo al equipo para la integración Frontend ↔ Backend ↔ Base de Datos.

---

## 2. Registro Detallado de Actividades (24 Horas)

| Fecha | Actividad / Tarea Planner | Descripción de la Actividad Realizada | Evidencia / Respaldo | Horas |
|---|---|---|---|---|
| **01/12/2026** | `Act. 1.7` / `1.9` | Auditoría de repositorio GitHub (`Fereris-Coder/municipio-ibarra-frontend`), revisión de estado de las 7 ramas por integrante y control de avance en Microsoft Planner. | Tablero Planner `Vinculación O26M27` / Repo GitHub | **2 h** |
| **02/12/2026** | `Act. 1.3` / `1.7` | Preparación técnica para la segunda reunión con el GAD de Ibarra (`Guion_Maestro_Frontend_Ibarra.pdf`) y coordinación con el equipo para cierre de levantamiento. | `Guion_Maestro_Frontend_Ibarra.pdf` | **3 h** |
| **03/12/2026** | `Act. 1.8` / `1.9` | Programación e integración en rama `develop`: token en `FormData` y catálogo dinámico (`1594a7c`), permisos por rol `PASANTE`/`LECTOR` y ruta `/asesorias/plan-negocios` (`1be58f6`), Canvas/FODA dinámico, costos fijos y SIME v1.5 (`4fc5145`). Actualización de checklists en Planner (`1.8` `5/5`, `1.9` `4/8`). | Commits `1594a7c`, `1be58f6`, `4fc5145` en `develop` / Planner `1.8` y `1.9` | **5 h** |
| **04/12/2026** | `Act. 1.5` / `1.6` | Elaboración y estructuración de entregables técnicos Frontend: identidad gráfica (`globals.css`/`layout.tsx`), auditoría documental Fase 1, mapa de endpoints API (`/sime/*`) y ficha de requerimientos HW/SW (`Next.js 16`, `React 19`, `MariaDB`). | 4 documentos `.docx` en `Entregables_Planner/` | **4 h** |
| **05/12/2026** | `Act. 1.7` | Seguimiento semanal de avance del equipo Frontend en Planner y GitHub; coordinación para el registro individual de evidencias mensuales. | Mensajes de seguimiento y tablero Planner | **2 h** |
| **07/12/2026** | `Act. 1.5` / `1.6` | Carga formal de los 4 entregables `.docx` en las tarjetas `Actividad 1.5` y `Actividad 1.6` de Microsoft Planner y verificación de pendientes de `Act. 1.9` (`4/8`). | Adjuntos y comentarios verificados en Planner `1.5` y `1.6` | **2 h** |
| **08/12/2026** | `Act. 1.9` / `1.10` | Soporte técnico a integrante del equipo (`feature/dashboard-reportes`) para conexión Frontend (`localhost:3000`) ↔ Backend (`localhost:9000/api-docs`) ↔ Base de Datos de pruebas (`162.246.16.98` / `db_modeloemp`) y validación de login JWT (`/loginvinculacion`). | Capturas de Swagger UI, login y consola `npm run dev` | **3 h** |
| **09/12/2026** | `Act. 1.8` / `1.7` | Elaboración del entregable de diseño del Layout Base Frontend (`Act_1_8_Diseno_Layout_Base_Frontend_Felipe_Ricaurte.docx`), publicación de registro en Chat de tareas de `Actividad 1.8` y consolidación del informe mensual. | `Act_1_8_Diseno_Layout_Base_Frontend_Felipe_Ricaurte.docx` / Chat Planner `1.8` | **3 h** |
| **TOTAL** | | | | **24 h** |

---

## 3. Estado de Entregables y Checklists en Planner
* **Actividad 1.5** (*Recolección documental, gráfica y digital*): **3 entregables Frontend cargados** (`Identidad_Grafica`, `Auditoria_Documental_Fase1`, `Mapa_Digital_Endpoints_API`).
* **Actividad 1.6** (*Requerimientos HW/SW Planes de Negocio*): **1 entregable Frontend cargado** (`Requerimientos_HW_SW_Frontend`).
* **Actividad 1.7** (*Metodología Scrum*): En ejecución, seguimiento de 7 ramas Git, guía técnica (`GUIA_EQUIPO_FRONTEND.md`) y plantilla de reportes semanales.
* **Actividad 1.8** (*Diseño de interfaz y reportes*): Checklist Frontend **`5 / 5` completado**, entregable de Layout Base generado y comentario registrado en Chat de tareas.
* **Actividad 1.9** (*Generar código*): Checklist Frontend **`4 / 8` completado** (Core/Auth, API/Catálogos, SIME G1–G3 y Finanzas/Canvas/FODA).

---

## 4. Conclusiones y Próximos Pasos
* **Conclusiones:** La arquitectura base del Frontend (`Next.js 16.2.7 + React 19.2.4 + Tailwind v4 + shadcn/ui`) compila sin errores y cuenta con conectividad verificada hacia el Backend (`Express 5`) y la base de datos de pruebas (`MariaDB`). Toda la gestión documental de `1.5`, `1.6` y `1.8` se encuentra respaldada en Microsoft Planner.
* **Próximos pasos:** Completar los 4 ítems restantes de `Actividad 1.9` mediante Pull Requests hacia `develop` (Portal/Wizard Fase 1, CRUDs Admin, Dashboard/Reportes PDF-DOCX y pruebas E2E) para dar inicio formal a las pruebas integrales de `Actividad 1.10`.

---

**Felipe Renato Ricaurte Solis**  
Líder de Área Frontend — Proyecto Vinculación O26M27  
Fecha de emisión: 10 de diciembre de 2026
