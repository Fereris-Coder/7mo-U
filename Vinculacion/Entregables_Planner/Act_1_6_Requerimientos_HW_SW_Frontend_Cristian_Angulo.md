# Actividad 1.6 — Requerimientos de Hardware y Software para la Implementación de Planes de Negocios en la App

> **Proyecto:** Sistema de Gestión de Emprendedores (Fase 1) + Módulo SIME — Planes de Negocios (Fase 2)  
> **Entidad Beneficiaria:** GAD Municipal de San Miguel de Ibarra — Unidad de Desarrollo Económico Local  
> **Área:** Equipo de Desarrollo Frontend (en coordinación con Backend e Infraestructura/BD)  
> **Responsables:** Cristian Mauricio Angulo Chiliquinga · Felipe Renato Ricaurte Solis  
> **Fecha:** Diciembre 2026  

---

## 1. Alcance del Documento
Especificar los requerimientos técnicos mínimos y recomendados de **Software, Hardware, Red y Almacenamiento** necesarios para desarrollar, desplegar y operar el módulo digital de **Planes / Modelos de Negocio (Extensión SIME v1.5)** dentro de la aplicación web del GAD Municipal de Ibarra, incluyendo el procesamiento en cliente del simulador financiero a 5 años (20 trimestres) y la generación de documentos descargables en **PDF** y **Word (`.docx`)**.

---

## 2. Requerimientos de Software

### 2.1. Stack de Aplicación Frontend (Módulo Planes de Negocios — SIME)
Verificado sobre `package.json` del repositorio oficial (`municipio-ibarra-frontend`):

| Componente / Librería | Versión Requerida | Rol en la Implementación de Planes de Negocio |
|---|---|---|
| **Entorno de Ejecución Node.js** | `v20.x LTS` mín. / `v24.13.x` rec. | Compilación SSR, Server Actions y generación de rutas API de reportes |
| **Gestor de Paquetes** | `npm 10+` / `11.8.0` | Gestión determinista de dependencias (`package-lock.json`) |
| **Framework Web** | `Next.js 16.2.7` (App Router + Turbopack) | Renderizado híbrido, rutas protegidas por rol y proxy de reportes |
| **Librería UI y Compilador** | `React 19.2.4` + `babel-plugin-react-compiler 1.0` | Recálculo reactivo sin latencia en el simulador de 20 trimestres (T1–T20) |
| **Lenguaje y Tipado** | `TypeScript 5.x` | Contratos estrictos para las 28 tablas SIME y catálogos dinámicos |
| **Estilos y Componentes** | `Tailwind CSS v4` + `shadcn/ui 4.10` (`radix-ui 1.5`) | Formularios accesibles de 16 pasos, Lienzo Canvas de 9 bloques y Matriz FODA |
| **Gestión de Estado y Formularios** | `Zustand 5.0.14` + `React Hook Form 7.79` + `Zod 4.4.3` | Persistencia de progreso (`1–16`) y validación matemática/estructural por sección |
| **Motor de Exportación Word** | `docx 9.7.1` + `docx-preview 0.4.0` | Generación en cliente/servidor del Plan de Negocios editable en formato `.docx` |
| **Motor de Exportación PDF** | `@react-pdf/renderer 4.6.1` | Renderizado de reportes ejecutivos y fichas en formato PDF institucional |

### 2.2. Stack de Servidor Backend y Base de Datos (Integración)
* **Backend API REST:** `Node.js` + `Express 5.2.1` + `TypeScript` + `Sequelize 6.37.8` + `express-fileupload 1.5.2` (requerido para carga de fotografías de productos `mn_propuesta_producto.imagen`) + `jsonwebtoken 9.0.3`.
* **Motor de Base de Datos:** `MariaDB 10.4.32` (o `10.6+ LTS`), codificación `utf8mb4` / `utf8mb4_spanish_ci`, con soporte para triggers (`trg_mn_progreso_inicializar`) y claves foráneas transaccionales (`InnoDB`).
* **Sistema Operativo de Servidor:** Ubuntu Server `22.04 / 24.04 LTS` (64 bits) o Windows Server `2022` con proxy inverso `Nginx` / `IIS`.

### 2.3. Software Requerido en el Cliente (Usuarios Finales: Analistas, Supervisores y Pasantes)
* **Navegador Web Moderno (últimas 2 versiones):** Google Chrome `125+`, Microsoft Edge `125+` o Mozilla Firefox `126+` (con soporte nativo para CSS `oklch` y `Blob` API para descargas PDF/DOCX).
* **Visor / Editor Ofimático:** Microsoft Word `2019+` / LibreOffice Writer `7.6+` (para edición posterior de `.docx`) y lector PDF estándar.

---

## 3. Requerimientos de Hardware

### 3.1. Servidor de Aplicación y Base de Datos (Despliegue Institucional GAD)

| Recurso | Mínimo (Piloto / Pruebas) | Recomendado (Producción GAD Ibarra) | Justificación Técnica |
|---|---|---|---|
| **Procesador (CPU)** | 2 vCPU (x86_64, 2.4 GHz+) | **4 vCPU** (2.8 GHz+) | Compilación SSR de Next.js 16, generación concurrente de PDFs y consultas de reportes |
| **Memoria RAM** | 4 GB RAM | **8 GB RAM** | ~1.5 GB Node Frontend + ~1 GB Node Backend + ~2–3 GB buffer pool MariaDB |
| **Almacenamiento (SSD NVMe)** | 40 GB SSD | **100 GB SSD NVMe** | Sistema operativo, base de datos `db_modeloemp` + almacenamiento de imágenes de productos de emprendedores (`mn_propuesta_producto`) y respaldos |
| **Interfaz de Red** | 100 Mbps | **1 Gbps** (Baja latencia interna) | Transferencia ágil de fotografías `multipart/form-data` y descarga de documentos PDF/DOCX |

### 3.2. Estaciones de Trabajo — Equipo de Desarrollo
* **CPU:** 4 núcleos / 8 hilos (Intel Core i5 / AMD Ryzen 5 o superior).
* **RAM:** **16 GB RAM** recomendado (8 GB mínimo) para ejecutar simultáneamente `Next.js Turbopack`, `RestServer`, cliente de BD e IDE.
* **Disco:** 15 GB de espacio libre en SSD.

### 3.3. Equipos de Usuarios Finales (Analistas / Ventanilla GAD y Dispositivos Móviles)
* **PC / Laptop de Analista:** Dual-Core 2.0 GHz+, **4 GB RAM** (8 GB recomendado), resolución mínima `1366 × 768 px` (`1920 × 1080 px` recomendada para visualizar cómodamente la tabla de 20 trimestres y el Lienzo Canvas de 9 bloques).
* **Tablets / Móviles (Consulta y Asesoría en campo):** Android `11+` / iOS `15+`, 3 GB RAM+, pantalla `6.1"` o superior (interfaz responsiva Tailwind CSS).

---

## 4. Requerimientos de Almacenamiento de Archivos y Seguridad
1. **Imágenes de Portafolio (`mn_propuesta_producto.imagen`):** Restringir en Frontend y Backend formatos `.jpg`, `.png`, `.webp` con peso máximo sugerido de **2 MB por imagen** (estimación para 1,000 planes con 3 productos c/u ≈ **6 GB** anuales).
2. **Seguridad y Sesiones:** Tráfico cifrado bajo **HTTPS (TLS 1.2/1.3)**, autenticación mediante **JWT** con control de rutas por rol (`rol_ruta_acceso`) y bloqueo automático tras intentos fallidos en `auditoria_acceso`.
