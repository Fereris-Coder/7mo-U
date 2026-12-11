# Actividad 1.8 — Diseño de Layout Base, Navegación Dinámica por Roles y Arquitectura UI (Frontend)

> **Proyecto:** Sistema de Gestión de Emprendedores (Fase 1) + Módulo SIME (Fase 2)  
> **Entidad Beneficiaria:** GAD Municipal de San Miguel de Ibarra  
> **Área:** Equipo de Desarrollo Frontend  
> **Responsable:** Felipe Renato Ricaurte Solis *(Líder de Área Frontend)*  
> **Subtarea Planner:** `[FE - Renato] Definir layout base (Sidebar dinámico por rol + Header + Tema Tailwind/shadcn)`  
> **Fecha:** Diciembre 2026  

---

## 1. Objetivo del Entregable
Definir y documentar el diseño del **Layout Base** de la aplicación web en **Next.js 16 (App Router) + React 19 + Tailwind CSS v4 + shadcn/ui**, garantizando navegación dinámica controlada por roles (`rol_ruta_acceso`), coherencia visual institucional del GAD Ibarra y estandarización de componentes para todo el equipo Frontend.

---

## 2. Arquitectura de Layouts por Grupo de Rutas

| Grupo de Rutas (`src/app/`) | Layout Aplicado | Elementos Principales | Control de Acceso |
|---|---|---|---|
| **`(public)`** (`/`, `/registro`, `/iniciar-sesion`) | Layout Público | Header institucional con escudo GAD Ibarra, Hero con gradiente rojo institucional y Footer | Acceso abierto; botón *Registrar Emprendimiento* condicionado a sesión activa |
| **`(auth)`** (`/login`) | Layout Centrado | Tarjeta de autenticación (`shadcn/ui Card`), validación Zod y alertas `Sonner` | Redirección automática a `/inicio` si ya existe JWT válido |
| **`(dashboard)`** (`/inicio`, `/emprendedores`, `/emprendimientos`, `/asesorias/*`, `/formularios/*`, `/reportes/*`, `/usuarios`) | Shell Administrativo | **Sidebar lateral colapsable** + **Header superior** (usuario activo, rol y cerrar sesión) + área de contenido responsiva | Protección por middleware/proxy y filtrado dinámico de menú según `rol_ruta_acceso` |

---

## 3. Diseño del Menú Lateral Dinámico por Rol (`Sidebar`)
Cumpliendo la regla arquitectónica del Manual Técnico V3 (**cero IDs quemados**), el Sidebar renderiza únicamente las rutas autorizadas para el rol del usuario autenticado:

* **ADMIN:** Acceso total (`/inicio`, `/emprendedores`, `/emprendimientos`, `/asesorias/modelo-negocio`, `/asesorias/plan-negocios`, `/formularios/*`, `/reportes`, `/usuarios`).
* **SUPERVISOR:** Supervisión, revisión de modelos SIME, reportes y gestión operativa (sin administración global de usuarios).
* **PASANTE:** Registro de emprendedores (`/registro`), seguimiento de formularios y llenado de borradores SIME.
* **LECTOR:** Consulta de indicadores en `/inicio` y visualización de reportes autorizados.

---

## 4. Tema Visual y Librería de Componentes (`Tailwind v4 + shadcn/ui`)
* **Tipografía:** `Inter` (`--font-inter-sans`, `lang="es-EC"`).
* **Tokens institucionales (`src/app/globals.css`):** `--primary: oklch(0.55 0.22 25)` (rojo GAD Ibarra), `--secondary: oklch(0.145 0 0)`, `--radius: 0.625rem`.
* **Componentes base estandarizados:** `Button`, `Card`, `Dialog`, `Table`, `Form`, `Input`, `Select`, `Tabs`, `Badge` y `Toaster` (`Sonner`), reutilizados por todos los módulos de Fase 1 y Fase 2 (SIME).
