# Actividad 1.5 — Recolección de Información Gráfica y Digital (Identidad Visual Frontend)

> **Proyecto:** Sistema de Gestión de Emprendedores (Fase 1) + Módulo SIME (Fase 2)  
> **Entidad Beneficiaria:** GAD Municipal de San Miguel de Ibarra  
> **Área:** Equipo de Desarrollo Frontend  
> **Responsable:** Allison Jazmin Rodriguez Bermeo  
> **Líder de Área:** Felipe Renato Ricaurte Solis  
> **Fecha:** Diciembre 2026  

---

## 1. Objetivo del Levantamiento
Documentar los activos gráficos, paleta cromática institucional, tipografía, tokens de diseño y estructura visual existentes en el repositorio Frontend (`municipio-ibarra-frontend`) desarrollado sobre **Next.js 16 + Tailwind CSS v4 + shadcn/ui**, garantizando coherencia estética en las pantallas de Fase 1 y Fase 2 (SIME).

---

## 2. Tipografía y Configuración Regional
Extraído de `src/app/layout.tsx`:
* **Fuente principal (`--font-inter-sans`):** `Inter` (`next/font/google`, subconjunto `latin`, antialiasing activado).
* **Idioma / Región configurada:** `es-EC` (Español — Ecuador).
* **Sistema de notificaciones visuales:** `Sonner` (`Toaster richColors`, posición `top-right`, tema `light`).

---

## 3. Paleta de Colores y Tokens de Diseño (`Tailwind CSS v4`)
Extraído de `src/app/globals.css` (espacio de color perceptualmente uniforme `oklch`):

| Token CSS | Valor en Código (`:root`) | Uso en la Interfaz | Referencia Visual |
|---|---|---|---|
| `--primary` | `oklch(0.55 0.22 25)` | Botones principales, enlaces activos, indicadores de paso e identidad roja institucional del GAD Ibarra | Rojo Institucional |
| `--primary-foreground` | `oklch(0.985 0 0)` | Texto sobre botones y encabezados primarios | Blanco Puro |
| `--secondary` | `oklch(0.145 0 0)` | Acciones secundarias, contraste fuerte y textos destacados | Gris Carbón / Negro |
| `--background` | `oklch(1 0 0)` | Fondo general de páginas y formularios | Blanco |
| `--foreground` | `oklch(0.145 0 0)` | Texto principal de lectura | Gris Muy Oscuro |
| `--muted` | `oklch(0.97 0 0)` | Fondos suaves de tarjetas, tablas y paneles laterales | Gris Claro |
| `--muted-foreground` | `oklch(0.556 0 0)` | Textos secundarios, etiquetas de apoyo y placeholders | Gris Medio |
| `--destructive` | `oklch(0.577 0.245 27.325)` | Alertas de error, validaciones fallidas y acciones de desactivación | Rojo Alerta |
| `--border` / `--input` | `oklch(0.922 0 0)` | Bordes de inputs, tablas y divisores de sección | Gris Borde |
| `--radius` | `0.625rem` (`10px`) | Radio base de bordes en tarjetas, modales e inputs | Bordes redondeados |

* **Gradiente institucional en portada (`src/features/landing/components/hero.tsx`):**  
  `radial-gradient(60% 120% at 50% 50%, hsla(0,0%,100%,0) 0, rgba(226,17,26,0.08) 100%)`

---

## 4. Inventario de Recursos Gráficos Digitales (`public/`)

| Archivo en Repositorio | Ruta | Tamaño | Uso Identificado |
|---|---|---|---|
| `escudo-ibarra.png` | `public/images/escudo-ibarra.png` | 264.1 KB | Escudo oficial GAD Ibarra en alta resolución (PNG transparente) para encabezados y reportes |
| `escudo-ibarra.jpg` | `public/images/escudo-ibarra.jpg` | 117.4 KB | Variante JPG del escudo institucional |
| `escudo.png` | `public/images/escudo.png` | 60.9 KB | Escudo compacto para barra lateral / login |
| `escudo-1.png` | `public/images/escudo-1.png` | 13.9 KB | Miniatura de escudo / icono institucional |
| `politicalwp_crowd.jpg` | `public/images/politicalwp_crowd.jpg` | 972.7 KB | Fotografía de fondo / banner institucional |
| `OIP.webp` | `public/images/OIP.webp` | 29.9 KB | Recurso gráfico complementario en formato WebP |

---

## 5. Catálogo de Vistas y Rutas Verificadas en el Sistema
Compilación verificada sin errores (`Next.js 16.2.7`):
1. **Portal Público y Acceso:** `/` (Landing institucional), `/iniciar-sesion`, `/login`, `/registro` (Wizard de 6 pasos).
2. **Panel Administrativo (Fase 1):** `/inicio` (Dashboard estadístico), `/emprendedores`, `/emprendedores/[id]/editar`, `/emprendedores/[id]/emprendimiento/nuevo`, `/emprendimientos`, `/formularios/asistencia`, `/formularios/referencia`, `/usuarios`.
3. **Módulo Planes de Negocio — SIME (Fase 2):** `/asesorias`, `/asesorias/modelo-negocio` (Listado + Wizard de 16 pasos), `/asesorias/modelo-marketing`.
4. **Reportería Institucional:** `/reportes`, `/reportes/[slug]`, `/api/reportes/[slug]/pdf`.
