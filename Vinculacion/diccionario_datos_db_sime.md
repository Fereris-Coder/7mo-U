# Diccionario de Datos — Módulo SIME en `db_modeloemp`

> **Proyecto:** SIME — Sistema de Información de Modelos de Negocio  
> **Entidad:** GAD Municipal San Miguel de Ibarra — Unidad de Desarrollo Económico Local  
> **Base de datos:** `db_modeloemp` (extensión SIME integrada)  
> **Motor:** MariaDB 10.4.32  
> **Codificación:** `utf8mb4` / `utf8mb4_spanish_ci`  
> **Versión:** 1.5 — + campo aumento_anual_cfijos en mn_proyeccion_supuestos  
> **Fecha de elaboración:** 2026  
> **Fuente:** Formulario digital "Modelo de Negocio" — sistema SIME  
> **Seguridad:** Usa directamente las tablas de seguridad existentes en `db_modeloemp`

---

## Índice de tablas

| # | Tabla | Módulo | Descripción breve |
|---|-------|--------|-------------------|
| — | `cat_sector_emprendimiento` | Catálogo (existente) | Sectores productivos — reutilizado de db_modeloemp |
| 2 | [`cat_grupo_seccion`](#2-cat_grupo_seccion) | Catálogo | Grupos del formulario (G1–G4) |
| 3 | [`cat_bloque_canvas`](#3-cat_bloque_canvas) | Catálogo | 9 bloques del Modelo Canvas |
| 4 | [`cat_cuadrante_foda`](#4-cat_cuadrante_foda) | Catálogo | 4 cuadrantes del análisis FODA |
| 5 | [`cat_categoria_insumo`](#5-cat_categoria_insumo) | Catálogo | Categorías de costos variables |
| 6 | [`cat_categoria_inversion`](#6-cat_categoria_inversion) | Catálogo | Categorías de inversión inicial |
| 7 | [`cat_unidad_medida`](#7-cat_unidad_medida) | Catálogo | Unidades de medida de insumos |
| 8 | [`cat_tipo_servicio_fijo`](#8-cat_tipo_servicio_fijo) | Catálogo | Tipos de costos fijos mensuales |
| 9 | [`cat_estado_modelo`](#9-cat_estado_modelo) | Catálogo | Flujo de estados del modelo de negocio |
| 10 | [`modelo_negocio`](#10-modelo_negocio) | Principal | Encabezado del formulario por trámite |
| 10b | [`mn_progreso_modelo`](#mn_progreso_modelo) | Progreso | Estado de guardado de los 16 pasos del formulario |
| 11 | [`mn_introduccion`](#11-mn_introduccion) | Sección G2 | Reseña introductoria e importancia |
| 12 | [`mn_contexto`](#12-mn_contexto) | Sección G2 | Antecedentes, justificación y objetivo general |
| 13 | [`mn_objetivo_especifico`](#13-mn_objetivo_especifico) | Sección G2 | Lista de objetivos específicos |
| 14 | [`mn_conclusiones`](#14-mn_conclusiones) | Sección G4 | Conclusiones del modelo |
| 15 | [`mn_canvas`](#15-mn_canvas) | Sección G4 | 9 bloques del Modelo Canvas |
| 16 | [`mn_foda`](#16-mn_foda) | Sección G4 | Análisis FODA (4 cuadrantes) |
| 17 | [`mn_propuesta_valor`](#17-mn_propuesta_valor) | Sección G3 | Propuesta de valor |
| 18 | [`mn_portafolio_producto`](#18-mn_portafolio_producto) | Sección G3 | Portafolio de productos y precios |
| 19 | [`mn_clientes_canales`](#19-mn_clientes_canales) | Sección G3 | Segmentos, canales, relación, ingresos |
| 20 | [`mn_recursos_actividades`](#20-mn_recursos_actividades) | Sección G3 | Recursos, actividades y socios clave |
| 21 | [`mn_costo_variable`](#21-mn_costo_variable) | Costos | Insumos y materiales (costos variables) |
| 22 | [`mn_costo_fijo`](#22-mn_costo_fijo) | Costos | Costos fijos mensuales |
| 23 | [`mn_inversion_inicial`](#23-mn_inversion_inicial) | Costos | Inversión inicial |
| 24 | [`mn_proyeccion_supuestos`](#24-mn_proyeccion_supuestos) | Financiero | Supuestos de proyección 5 años |
| 25 | [`modelo_log_estado`](#25-modelo_log_estado) | Log | Bitácora de cambios de estado |
| — | **— MÓDULO DE SEGURIDAD COMPARTIDO —** | — | — |
| ext | `cat_rol` | Seguridad | Roles y visibilidad de rutas Angular (existente en db_modeloemp) |
| ext | `rol_ruta_acceso` | Seguridad | Rutas por rol (existente en db_modeloemp) |
| ext | `cat_estado_usuario` | Seguridad | Estados de cuenta de usuario (existente en db_modeloemp) |
| ext | `usuario` | Externo | Cuentas de funcionarios del GAD ← FK cruzada |
| ext | `usuario_rol` | Seguridad | Asignación de roles por usuario (existente en db_modeloemp) |
| ext | `perfil_usuario` | Seguridad | Perfil institucional del usuario (existente en db_modeloemp) |
| ext | `auditoria_acceso` | Seguridad | Bitácora de eventos de acceso (existente en db_modeloemp) |

---

## Convenciones del diccionario

| Símbolo | Significado |
|---------|-------------|
| 🔑 PK | Llave primaria (`PRIMARY KEY`) |
| 🔗 FK | Llave foránea interna (`FOREIGN KEY` en `db_sime`) |
| 🔗 FK | Llave foránea local dentro de `db_modeloemp` |
| 🔒 UQ | Restricción de unicidad (`UNIQUE`) |
| ✅ NN | Campo obligatorio (`NOT NULL`) |
| ⬜ NULL | Campo opcional (`NULL` permitido) |
| ⚙️ AI | Auto incremental (`AUTO_INCREMENT`) |

---

## MÓDULO A — Catálogos

> Almacenan los valores fijos del formulario. Todos tienen `activo TINYINT(1)` para baja lógica.

---

### `cat_sector_emprendimiento` *(catálogo reutilizado de db_modeloemp)*

**Descripción:** El módulo SIME no crea una tabla de sectores propia. La tabla `cat_sector_emprendimiento` —  
ya definida en `db_modeloemp` y usada por el formulario de referencias generales — se reutiliza directamente  
mediante la FK `fk_mn_sector` en `modelo_negocio`. Esto garantiza que ambos módulos compartan el mismo  
catálogo de sectores sin duplicaciones.

| Campo relevante | Descripción |
|-----------------|-------------|
| `id` | PK referenciada por `modelo_negocio.id_sector` |
| `descripcion` | Nombre del sector: Artesanías, Textil, Tecnología, Gastronomía… |
| `activo` | Baja lógica — los sectores inactivos no aparecen en el formulario SIME |

> **Referencia:** `modelo_negocio.id_sector` → `cat_sector_emprendimiento.id`  
> **Constraint:** `fk_mn_sector FOREIGN KEY (id_sector) REFERENCES cat_sector_emprendimiento(id)`

---

### 2. `cat_grupo_seccion`

**Descripción:** Los 4 grupos del flujo del formulario SIME tal como aparecen en el menú lateral del sistema.

| Campo | Tipo | Restricciones | Default | Descripción |
|-------|------|---------------|---------|-------------|
| `id` | `INT` | 🔑 PK · ✅ NN · ⚙️ AI | — | Identificador único autoincremental |
| `codigo` | `VARCHAR(20)` | 🔒 UQ · ✅ NN | — | Código técnico: `G1`, `G2`, `G3`, `G4` |
| `descripcion` | `VARCHAR(60)` | ✅ NN | — | Nombre del grupo visible en la interfaz |
| `orden` | `TINYINT` | ✅ NN | — | Posición en el menú lateral |
| `activo` | `TINYINT(1)` | ✅ NN | `1` | Baja lógica |

**Valores:**

| id | codigo | descripcion | orden |
|----|--------|-------------|:-----:|
| 1 | G1 | Datos generales | 1 |
| 2 | G2 | Documento | 2 |
| 3 | G3 | Modelo de negocio | 3 |
| 4 | G4 | Cierre | 4 |

---

### 3. `cat_bloque_canvas`

**Descripción:** Los 9 bloques del Modelo Canvas de Osterwalder (Business Model Canvas). Se usan como FK en `mn_canvas` para estructurar el lienzo.

| Campo | Tipo | Restricciones | Default | Descripción |
|-------|------|---------------|---------|-------------|
| `id` | `INT` | 🔑 PK · ✅ NN · ⚙️ AI | — | Identificador único autoincremental |
| `codigo` | `VARCHAR(5)` | 🔒 UQ · ✅ NN | — | Código CSS de área del canvas: `kp`, `ka`, `kr`, `vp`, `cr`, `ch`, `cs`, `co`, `rs` |
| `descripcion` | `VARCHAR(60)` | ✅ NN | — | Nombre del bloque del canvas |
| `orden` | `TINYINT` | ✅ NN | — | Posición en el lienzo |
| `activo` | `TINYINT(1)` | ✅ NN | `1` | Baja lógica |

**Valores:**

| id | codigo | descripcion |
|----|--------|-------------|
| 1 | kp | Socios clave |
| 2 | ka | Actividades clave |
| 3 | kr | Recursos clave |
| 4 | vp | Propuesta de valor |
| 5 | cr | Relación con clientes |
| 6 | ch | Canales |
| 7 | cs | Segmentos de clientes |
| 8 | co | Estructura de costos |
| 9 | rs | Fuentes de ingreso |

---

### 4. `cat_cuadrante_foda`

**Descripción:** Los 4 cuadrantes del análisis FODA. Cada cuadrante tiene un código de un carácter y un color institucional en la interfaz.

| Campo | Tipo | Restricciones | Default | Descripción |
|-------|------|---------------|---------|-------------|
| `id` | `INT` | 🔑 PK · ✅ NN · ⚙️ AI | — | Identificador único autoincremental |
| `codigo` | `CHAR(1)` | 🔒 UQ · ✅ NN | — | Código del cuadrante: `F`, `O`, `D`, `A` |
| `descripcion` | `VARCHAR(30)` | ✅ NN | — | Nombre del cuadrante |
| `orden` | `TINYINT` | ✅ NN | — | Posición en el lienzo FODA |
| `activo` | `TINYINT(1)` | ✅ NN | `1` | Baja lógica |

**Valores:** F — Fortalezas · O — Oportunidades · D — Debilidades · A — Amenazas

---

### 5. `cat_categoria_insumo`

**Descripción:** Categorías de costos variables usadas en la tabla de insumos y materiales del formulario.

| Campo | Tipo | Restricciones | Default | Descripción |
|-------|------|---------------|---------|-------------|
| `id` | `INT` | 🔑 PK · ✅ NN · ⚙️ AI | — | Identificador único autoincremental |
| `descripcion` | `VARCHAR(40)` | ✅ NN | — | Nombre de la categoría |
| `activo` | `TINYINT(1)` | ✅ NN | `1` | Baja lógica |

**Valores:** Materia prima · Mano de obra · Insumo · Empaque · Otro

---

### 6. `cat_categoria_inversion`

**Descripción:** Categorías de inversión inicial del emprendimiento.

| Campo | Tipo | Restricciones | Default | Descripción |
|-------|------|---------------|---------|-------------|
| `id` | `INT` | 🔑 PK · ✅ NN · ⚙️ AI | — | Identificador único autoincremental |
| `descripcion` | `VARCHAR(40)` | ✅ NN | — | Nombre de la categoría |
| `activo` | `TINYINT(1)` | ✅ NN | `1` | Baja lógica |

**Valores:** Maquinaria · Equipos · Mobiliario · Adecuaciones · Capital de trabajo · Financiamiento · Otro

---

### 7. `cat_unidad_medida`

**Descripción:** Unidades de medida para los insumos de la tabla de costos variables.

| Campo | Tipo | Restricciones | Default | Descripción |
|-------|------|---------------|---------|-------------|
| `id` | `INT` | 🔑 PK · ✅ NN · ⚙️ AI | — | Identificador único autoincremental |
| `descripcion` | `VARCHAR(20)` | ✅ NN | — | Nombre de la unidad |
| `activo` | `TINYINT(1)` | ✅ NN | `1` | Baja lógica |

**Valores:** unidades · kilogramos · gramos · libras · litros · mililitros · funda · paquete · docena · metro · hora · otro

---

### 8. `cat_tipo_servicio_fijo`

**Descripción:** Tipos de costos fijos mensuales más comunes para el formulario de estructura de costos.

| Campo | Tipo | Restricciones | Default | Descripción |
|-------|------|---------------|---------|-------------|
| `id` | `INT` | 🔑 PK · ✅ NN · ⚙️ AI | — | Identificador único autoincremental |
| `descripcion` | `VARCHAR(60)` | ✅ NN | — | Descripción del servicio o costo fijo |
| `activo` | `TINYINT(1)` | ✅ NN | `1` | Baja lógica |

**Valores:** Servicio de agua · Servicio de luz · Servicio de internet · Arriendo · Mantenimiento del equipo básico · Teléfono · Transporte · Otro

---

### 9. `cat_estado_modelo`

**Descripción:** Define el flujo de aprobación del modelo de negocio dentro de SIME. Los estados `APROBADO` y `RECHAZADO` son terminales. El campo `es_terminal = 1` permite que Angular bloquee transiciones desde esos estados.

**Debe crearse ANTES de `modelo_negocio`** (la entidad principal lo referencia como FK).

| Campo | Tipo | Restricciones | Default | Descripción |
|-------|------|---------------|---------|-------------|
| `id` | `INT` | 🔑 PK · ✅ NN · ⚙️ AI | — | Identificador único autoincremental |
| `codigo` | `VARCHAR(20)` | 🔒 UQ · ✅ NN | — | Código técnico: `BORRADOR`, `EN_REVISION`, `APROBADO`, `RECHAZADO` |
| `descripcion` | `VARCHAR(80)` | ✅ NN | — | Etiqueta visible en la interfaz |
| `es_terminal` | `TINYINT(1)` | ✅ NN | `0` | `1` = estado final del flujo; no permite nuevas transiciones |
| `orden` | `TINYINT` | ✅ NN | — | Posición en el flujo de trabajo |
| `activo` | `TINYINT(1)` | ✅ NN | `1` | Baja lógica |

**Flujo de estados:**

```
BORRADOR ──► EN_REVISION ──► APROBADO  (terminal)
                         └──► RECHAZADO (terminal)
```

| id | codigo | descripcion | Terminal | orden |
|----|--------|-------------|:--------:|:-----:|
| 1 | BORRADOR | Borrador — modelo en construcción | ❌ | 1 |
| 2 | EN_REVISION | En revisión — entregado al supervisor | ❌ | 2 |
| 3 | APROBADO | Aprobado — modelo validado y entregado | ✅ | 3 |
| 4 | RECHAZADO | Rechazado — requiere correcciones | ✅ | 4 |

---

## MÓDULO B — Entidad Principal

---

### 10. `modelo_negocio`

**Descripción:** Encabezado del formulario "Modelo de Negocio" asociado a un trámite específico. Un mismo emprendimiento puede tener múltiples modelos en diferentes convocatorias (diferente `n_tramite`). Los campos del grupo G1 marcados con `source=true` en el formulario SIME se completan automáticamente desde el sistema de registro previo (`db_modeloemp`).

El campo `id_usuario_registro` es una **FK cruzada** hacia `usuario` — identifica al analista de la Unidad de Desarrollo Económico que creó el modelo.

| Campo | Tipo | Restricciones | Default | Descripción |
|-------|------|---------------|---------|-------------|
| `id` | `INT` | 🔑 PK · ✅ NN · ⚙️ AI | — | Identificador único autoincremental |
| `n_tramite` | `VARCHAR(25)` | 🔒 UQ · ✅ NN | — | Número de trámite municipal (ej: `ATPE-00071-2025`) |
| `fecha_ingreso` | `DATE` | ✅ NN | — | Fecha de ingreso del trámite al sistema |
| `nombre_emprendimiento` | `VARCHAR(150)` | ✅ NN | — | Nombre comercial del emprendimiento |
| `id_sector` | `INT` | 🔗 FK → `cat_sector_emprendimiento.id` · ✅ NN | — | Sector productivo. Reutiliza catálogo existente de db_modeloemp |
| `producto_linea` | `VARCHAR(100)` | ⬜ NULL | — | Producto o línea principal (ej: `Elaboración de bolos`) |
| `analista` | `VARCHAR(150)` | ✅ NN | — | Nombre completo del analista responsable del trámite |
| `observaciones` | `TEXT` | ⬜ NULL | — | Notas internas del analista (no aparecen en el documento final) |
| `id_estado` | `INT` | 🔗 FK → `cat_estado_modelo.id` · ✅ NN | `1` (BORRADOR) | Estado actual del modelo en el flujo de aprobación |
| `fecha_registro` | `DATETIME` | ✅ NN | `CURRENT_TIMESTAMP` | Fecha y hora de creación del registro |
| `fecha_actualizacion` | `DATETIME` | ✅ NN | `CURRENT_TIMESTAMP ON UPDATE` | Última modificación del encabezado |
| `id_usuario_registro` | `INT` | 🔗 FK → `usuario.id` · ⬜ NULL | — | Analista que creó el modelo. FK local dentro de `db_modeloemp` |
| `activo` | `TINYINT(1)` | ✅ NN | `1` | Baja lógica |

**Restricciones e índices:**

| Nombre | Tipo | Columna(s) | Comportamiento |
|--------|------|------------|----------------|
| `pk_modelo_negocio` | PRIMARY KEY | `id` | — |
| `uq_modelo_negocio_tram` | UNIQUE | `n_tramite` | Un trámite = un modelo |
| `fk_mn_sector` | FOREIGN KEY | `id_sector` → `cat_sector.id` | `ON UPDATE CASCADE · ON DELETE RESTRICT` |
| `fk_mn_estado` | FOREIGN KEY | `id_estado` → `cat_estado_modelo.id` | `ON UPDATE CASCADE · ON DELETE RESTRICT` |
| `fk_mn_usuario_reg` | **FK CRUZADA** | `id_usuario_registro` → `usuario.id` | `ON UPDATE CASCADE · ON DELETE SET NULL` |
| `idx_mn_estado` | INDEX | `id_estado` | Listados de bandeja por estado |
| `idx_mn_analista` | INDEX | `analista` | Búsquedas por analista responsable |
| `idx_mn_tramite` | INDEX | `n_tramite` | Búsquedas por número de trámite |

---

## MÓDULO C — Secciones del Formulario

> Cada sección del formulario SIME tiene su propia tabla. Todas tienen relación **1:1** con `modelo_negocio` (excepto las listas: `mn_objetivo_especifico`, `mn_portafolio_producto`, `mn_canvas`, `mn_foda`, `mn_costo_variable`, `mn_costo_fijo`, `mn_inversion_inicial` que son **1:N**). Todas usan `ON DELETE CASCADE` para que al eliminar un modelo se eliminen sus secciones.

---

### 11. `mn_introduccion`

**Descripción:** Sección G2-01 — Introducción. Contiene la reseña del emprendimiento y la importancia del documento como instrumento de gestión.

| Campo | Tipo | Restricciones | Default | Descripción |
|-------|------|---------------|---------|-------------|
| `id` | `INT` | 🔑 PK · ✅ NN · ⚙️ AI | — | Identificador único autoincremental |
| `id_modelo` | `INT` | 🔗 FK → `modelo_negocio.id` · 🔒 UQ · ✅ NN | — | Modelo de negocio al que pertenece (1:1) |
| `introduccion` | `TEXT` | ⬜ NULL | — | Reseña introductoria del emprendimiento |
| `importancia` | `TEXT` | ⬜ NULL | — | Importancia del modelo de negocio como documento |

---

### 12. `mn_contexto`

**Descripción:** Secciones G2-02 / G2-03 / G2-04 agrupadas — Antecedentes, Justificación y Objetivo General. Los objetivos específicos son una lista separada en `mn_objetivo_especifico`.

| Campo | Tipo | Restricciones | Default | Descripción |
|-------|------|---------------|---------|-------------|
| `id` | `INT` | 🔑 PK · ✅ NN · ⚙️ AI | — | Identificador único autoincremental |
| `id_modelo` | `INT` | 🔗 FK → `modelo_negocio.id` · 🔒 UQ · ✅ NN | — | Modelo de negocio al que pertenece (1:1) |
| `antecedentes` | `TEXT` | ⬜ NULL | — | Cómo nació la idea y su evolución inicial |
| `justificacion` | `TEXT` | ⬜ NULL | — | Por qué el emprendimiento y el modelo son necesarios |
| `impacto` | `TEXT` | ⬜ NULL | — | ▶ NUEVO v1.2 — Impacto esperado en el entorno social y económico |
| `objetivo_general` | `TEXT` | ⬜ NULL | — | Objetivo general del modelo de negocio |

---

### 13. `mn_objetivo_especifico`

**Descripción:** Lista de objetivos específicos del modelo de negocio. Relación **1:N** con `modelo_negocio`. El campo `orden` permite presentarlos numerados en el documento final.

| Campo | Tipo | Restricciones | Default | Descripción |
|-------|------|---------------|---------|-------------|
| `id` | `INT` | 🔑 PK · ✅ NN · ⚙️ AI | — | Identificador único autoincremental |
| `id_fuente_ingreso` | `INT` | 🔗 FK → `mn_fuente_ingreso.id` · ✅ NN | — | Fuente de ingreso a la que pertenece el producto |
| `codigo_producto` | `VARCHAR(30)` | 🔗 FK → `mn_propuesta_producto.codigo_producto` · ⬜ NULL | — | ▶ NUEVO v1.4 — Hereda el código del producto desde la propuesta de valor |
| `orden` | `TINYINT` | ✅ NN | `1` | Orden de presentación del producto |
| `precio` | `DECIMAL(10,2)` | ⬜ NULL | — | Precio de venta unitario en USD |
| `peso` | `INT` | ⬜ NULL | — | Peso del producto en gramos | `INT` | ⬜ NULL | — | ▶ NUEVO v1.2 — Peso del producto en gramos |

---

---

### `mn_propuesta_producto` *(tabla hija de mn_propuesta_valor — v1.2)*

**Descripción:** Almacena el detalle de cada producto incluido en la propuesta de valor. Relación **1:N** con `mn_propuesta_valor` — una propuesta puede tener múltiples productos con código, nombre e imagen.

**▶ v1.4 — Cambio de diseño:** `codigo_producto` es ahora la **clave primaria natural** de esta tabla (reemplaza al `id` autoincremental). Este código es heredado por `mn_portafolio_producto` como FK, vinculando cada ítem del portafolio con su producto definido en la propuesta de valor.

| Campo | Tipo | Restricciones | Default | Descripción |
|-------|------|---------------|---------|-------------|
| `codigo_producto` | `VARCHAR(30)` | 🔑 PK · ✅ NN | — | ▶ v1.4 — Clave primaria natural del producto. Código único heredado por `mn_portafolio_producto` |
| `id_propuesta` | `INT` | 🔗 FK → `mn_propuesta_valor.id` · ✅ NN | — | Propuesta de valor a la que pertenece el producto |
| `nombre` | `VARCHAR(100)` | ✅ NN | — | Nombre del producto |
| `imagen` | `TEXT` | ⬜ NULL | — | Ruta física o URL de la imagen del producto (`TEXT` — sin límite de longitud) |

---

### `mn_fuente_ingreso` *(nueva — v1.2)*

**Descripción:** Agrupa las fuentes o líneas de ingreso del modelo de negocio. Relación **1:N** con `modelo_negocio` (un modelo puede tener varias fuentes) y **1:N** con `mn_portafolio_producto` (cada fuente agrupa varios productos).

| Campo | Tipo | Restricciones | Default | Descripción |
|-------|------|---------------|---------|-------------|
| `id` | `INT` | 🔑 PK · ✅ NN · ⚙️ AI | — | Identificador único autoincremental |
| `id_modelo` | `INT` | 🔗 FK → `modelo_negocio.id` · ✅ NN | — | Modelo de negocio al que pertenece |
| `fuente_ingreso` | `TEXT` | ✅ NN | — | Descripción de la fuente o línea de ingreso |

---


### 19. `mn_clientes_canales`

**Descripción:** Sección G3 — Canvas: Segmentos de clientes, Canales de distribución, Relación con clientes y descripción narrativa de Fuentes de ingreso. Relación 1:1.

| Campo | Tipo | Restricciones | Default | Descripción |
|-------|------|---------------|---------|-------------|
| `id` | `INT` | 🔑 PK · ✅ NN · ⚙️ AI | — | Identificador único autoincremental |
| `id_modelo` | `INT` | 🔗 FK → `modelo_negocio.id` · 🔒 UQ · ✅ NN | — | Modelo de negocio al que pertenece (1:1) |
| `segmentos` | `TEXT` | ⬜ NULL | — | Descripción de los segmentos de clientes objetivo |
| `canales` | `TEXT` | ⬜ NULL | — | Canales de distribución y contacto con clientes |
| `relacion` | `TEXT` | ⬜ NULL | — | Tipo de relación y estrategia de fidelización |
| `ingresos_texto` | `TEXT` | ⬜ NULL | — | Descripción narrativa de las fuentes de ingreso |

---

### 20. `mn_recursos_actividades`

**Descripción:** Sección G3 — Canvas: Recursos clave (financieros, físicos, mobiliario, local), Actividades clave y Socios clave. Relación 1:1.

| Campo | Tipo | Restricciones | Default | Descripción |
|-------|------|---------------|---------|-------------|
| `id` | `INT` | 🔑 PK · ✅ NN · ⚙️ AI | — | Identificador único autoincremental |
| `id_modelo` | `INT` | 🔗 FK → `modelo_negocio.id` · 🔒 UQ · ✅ NN | — | Modelo de negocio al que pertenece (1:1) |
| `recursos_financieros` | `TEXT` | ⬜ NULL | — | Fuentes de financiamiento y capital |
| `recursos_fisicos` | `TEXT` | ⬜ NULL | — | Equipos, materiales e insumos disponibles |
| `mobiliario` | `TEXT` | ⬜ NULL | — | Mobiliario funcional para la producción |
| `local` | `TEXT` | ⬜ NULL | — | Descripción del local o punto de operación |
| `actividades` | `TEXT` | ⬜ NULL | — | Actividades clave del proceso productivo |
| `socios` | `TEXT` | ⬜ NULL | — | Socios clave, alianzas y colaboradores |

---

## MÓDULO D — Estructura de Costos y Proyección

---

### 21. `mn_costo_variable`

**Descripción:** Tabla de insumos y materiales del formulario de Estructura de costos (sección G3). Cada fila representa un ítem de costo variable. El **costo total** (`cantidad × costo_unitario`) se calcula en la capa de aplicación — no se almacena para evitar inconsistencias.

| Campo | Tipo | Restricciones | Default | Descripción |
|-------|------|---------------|---------|-------------|
| `id` | `INT` | 🔑 PK · ✅ NN · ⚙️ AI | — | Identificador único autoincremental |
| `id_modelo` | `INT` | 🔗 FK → `modelo_negocio.id` · ✅ NN | — | Modelo de negocio al que pertenece |
| `id_categoria` | `INT` | 🔗 FK → `cat_categoria_insumo.id` · ✅ NN | — | Categoría del insumo (Materia prima, Mano de obra, etc.) |
| `descripcion` | `VARCHAR(150)` | ✅ NN | — | Descripción del insumo o material |
| `cantidad` | `DECIMAL(10,3)` | ✅ NN | `0` | Cantidad utilizada por lote/unidad |
| `id_unidad` | `INT` | 🔗 FK → `cat_unidad_medida.id` · ⬜ NULL | — | Unidad de medida de la cantidad |
| `costo_unitario` | `DECIMAL(10,2)` | ✅ NN | `0.00` | Costo por unidad de medida en USD |

> **Campo calculado (no almacenado):** `costo_total = cantidad × costo_unitario` — calculado en NestJS/.NET y mostrado en la tabla del formulario.

---

### 22. `mn_costo_fijo`

**Descripción:** Tabla de costos fijos mensuales del emprendimiento. El total se suma en la aplicación para los supuestos de la proyección financiera.

| Campo | Tipo | Restricciones | Default | Descripción |
|-------|------|---------------|---------|-------------|
| `id` | `INT` | 🔑 PK · ✅ NN · ⚙️ AI | — | Identificador único autoincremental |
| `id_modelo` | `INT` | 🔗 FK → `modelo_negocio.id` · ✅ NN | — | Modelo de negocio al que pertenece |
| `detalle` | `VARCHAR(150)` | ✅ NN | — | Descripción del costo fijo (ej: Servicio de agua) |
| `valor` | `DECIMAL(10,2)` | ✅ NN | `0.00` | Valor mensual en USD |

---

### 23. `mn_inversion_inicial`

**Descripción:** Tabla de inversión inicial del emprendimiento. Incluye maquinaria, equipos, adecuaciones y fuentes de financiamiento.

| Campo | Tipo | Restricciones | Default | Descripción |
|-------|------|---------------|---------|-------------|
| `id` | `INT` | 🔑 PK · ✅ NN · ⚙️ AI | — | Identificador único autoincremental |
| `id_modelo` | `INT` | 🔗 FK → `modelo_negocio.id` · ✅ NN | — | Modelo de negocio al que pertenece |
| `id_categoria` | `INT` | 🔗 FK → `cat_categoria_inversion.id` · ✅ NN | — | Categoría de la inversión |
| `descripcion` | `VARCHAR(150)` | ✅ NN | — | Descripción del ítem de inversión |
| `costo` | `DECIMAL(10,2)` | ✅ NN | `0.00` | Costo estimado en USD |

---

### 24. `mn_proyeccion_supuestos`

**Descripción:** Supuestos de entrada para la proyección financiera a 5 años (20 trimestres). La proyección completa (tabla trimestral + gráfico de barras anuales) se **calcula en la capa de aplicación** a partir de estos 7 valores. Relación 1:1 con `modelo_negocio`.

| Campo | Tipo | Restricciones | Default | Descripción |
|-------|------|---------------|---------|-------------|
| `id` | `INT` | 🔑 PK · ✅ NN · ⚙️ AI | — | Identificador único autoincremental |
| `id_modelo` | `INT` | 🔗 FK → `modelo_negocio.id` · 🔒 UQ · ✅ NN | — | Modelo de negocio al que pertenece (1:1) |
| `precio` | `DECIMAL(10,2)` | ✅ NN | `1.00` | Precio de venta unitario en USD |
| `costos_fijos` | `DECIMAL(10,2)` | ✅ NN | `0.00` | Costos fijos trimestrales totales en USD |
| `crecimiento` | `DECIMAL(5,2)` | ✅ NN | `0.00` | Tasa de crecimiento trimestral en % |
| `start_units` | `INT` | ✅ NN | `0` | Unidades vendidas en el primer trimestre (T1) |
| `var_ratio` | `DECIMAL(5,2)` | ✅ NN | `0.00` | Costos variables como porcentaje del ingreso |
| `margen` | `DECIMAL(5,2)` | ✅ NN | `0.00` | Margen de ganancia objetivo en % |
| `aumento_anual_cfijos` | `DECIMAL(18,4)` | ✅ NN | `0.0000` | Incremento anual aplicado a los costos fijos *(v1.5)* |

> **Fórmula de proyección (implementada en la app):**
> - `ingreso_T(i) = start_units × precio × (1 + crecimiento/100)^i`
> - `costos_var_T(i) = ingreso_T(i) × var_ratio / 100`
> - `costos_fijos_T(i) = costos_fijos × (1 + aumento_anual_cfijos/100)^(año(i) − 1)`
> - `utilidad_T(i) = ingreso_T(i) − costos_fijos_T(i) − costos_var_T(i)`

---

## MÓDULO E — Log de Trazabilidad

---

### 25. `modelo_log_estado`

**Descripción:** Bitácora **append-only** de cambios de estado en `modelo_negocio`. Solo se inserta cuando `id_estado` cambia de valor, activado por el trigger `trg_modelo_log_estado`. El campo `id_usuario` es una **FK cruzada** hacia `usuario` para identificar al funcionario responsable del cambio.

| Campo | Tipo | Restricciones | Default | Descripción |
|-------|------|---------------|---------|-------------|
| `id` | `BIGINT` | 🔑 PK · ✅ NN · ⚙️ AI | — | Identificador de alta capacidad |
| `id_modelo` | `INT` | 🔗 FK → `modelo_negocio.id` · ✅ NN | — | Modelo cuyo estado cambió |
| `id_estado_anterior` | `INT` | 🔗 FK → `cat_estado_modelo.id` · ✅ NN | — | Estado desde el que se transicionó (`OLD.id_estado`) |
| `id_estado_nuevo` | `INT` | 🔗 FK → `cat_estado_modelo.id` · ✅ NN | — | Estado al que se transicionó (`NEW.id_estado`) |
| `id_usuario` | `INT` | 🔗 FK → `usuario.id` · ⬜ NULL | — | Funcionario que realizó el cambio. `NULL` = proceso automático |
| `motivo` | `VARCHAR(300)` | ⬜ NULL | — | Justificación del cambio ingresada desde la interfaz |
| `fecha_cambio` | `DATETIME` | ✅ NN | `CURRENT_TIMESTAMP` | Fecha y hora exacta del cambio (reloj del servidor) |
| `ip_origen` | `VARCHAR(45)` | ⬜ NULL | — | IP del cliente que originó la operación |

**Trigger:** `trg_modelo_log_estado` — `AFTER UPDATE ON modelo_negocio`.

---

## MÓDULO D — Seguridad (Compartido con db_modeloemp)

> Las tablas de seguridad **no existen en `db_sime`**. Se acceden mediante referencias cruzadas. La aplicación Angular/NestJS usa las mismas credenciales y tokens JWT de `db_modeloemp` para autenticar a los funcionarios que usan SIME.

```
cat_rol             → roles y visibilidad de rutas Angular
rol_ruta_acceso     → rutas específicas por rol
cat_estado_usuario  → estados de cuenta
usuario             ← FK local desde modelo_negocio.id_usuario_registro
                       y modelo_log_estado.id_usuario
usuario_rol         → asignación de roles
perfil_usuario      → datos institucionales
auditoria_acceso    → eventos de login centralizados
```

---

## Diagrama de relaciones (resumen)

```
cat_sector_emprendimiento ───────────────────► modelo_negocio ◄── usuario (FK local)
(existente en db_modeloemp)
cat_estado_modelo ───────────────────────────►       │
                                                     │── mn_introduccion        (1:1)
                                                     │── mn_contexto             (1:1)
                                                     │── mn_objetivo_especifico  (1:N)
                                                     │── mn_conclusiones         (1:1)
                                                     │── mn_canvas ◄── cat_bloque_canvas
                                                     │── mn_foda ◄── cat_cuadrante_foda
                                                     │── mn_propuesta_valor      (1:1)
                                                     │── mn_portafolio_producto  (1:N)
                                                     │── mn_clientes_canales     (1:1)
                                                     │── mn_recursos_actividades (1:1)
                                                     │── mn_costo_variable ◄── cat_categoria_insumo
                                                     │                     ◄── cat_unidad_medida
                                                     │── mn_costo_fijo           (1:N)
                                                     │── mn_inversion_inicial ◄── cat_categoria_inversion
                                                     │── mn_proyeccion_supuestos (1:1)
                                                     │
                                                     └──► modelo_log_estado ◄── cat_estado_modelo
                                                                           ◄── usuario (FK local)
```

---

## Políticas de integridad referencial

| Política | Aplicación | Efecto |
|----------|-----------|--------|
| `ON UPDATE CASCADE` | Todos los FK internos hacia catálogos | Si cambia un id de catálogo, se propaga a tablas hijas |
| `ON DELETE RESTRICT` | FK hacia `modelo_negocio` desde el log | Impide eliminar un modelo con historial de estados |
| `ON DELETE CASCADE` | Todas las secciones → `modelo_negocio` | Al eliminar un modelo, sus secciones se eliminan |
| `ON DELETE SET NULL` | `id_usuario_registro`, `id_usuario` en log | Si se elimina el usuario en `db_modeloemp`, el campo queda NULL sin perder el registro |

---


---

### `mn_progreso_modelo`

**Descripción:** Registra el estado de guardado de cada uno de los **16 pasos** del formulario Modelo de Negocio. Al crear un nuevo `modelo_negocio`, la aplicación inserta automáticamente 16 filas (una por paso) con `estado = 0`. El analista actualiza cada fila a `estado = 1` cuando guarda la sección correspondiente desde Angular. El campo `fecha_guardado` y `id_usuario_guardado` se actualizan en cada guardado para trazabilidad completa.

**Relación:** 1:N con `modelo_negocio` — exactamente 16 filas por modelo. Restricción `UNIQUE (id_modelo, paso_numero)` garantiza un registro por paso por modelo.

| Campo | Tipo | Restricciones | Default | Descripción |
|-------|------|---------------|---------|-------------|
| `id` | `INT` | 🔑 PK · ✅ NN · ⚙️ AI | — | Identificador único autoincremental |
| `id_modelo` | `INT` | 🔗 FK → `modelo_negocio.id` · ✅ NN | — | Modelo de negocio al que pertenece |
| `paso_numero` | `TINYINT` | ✅ NN | — | Número de paso en el flujo del formulario (1–16) |
| `paso_descripcion` | `VARCHAR(100)` | ✅ NN | — | Nombre legible del paso mostrado en la interfaz Angular |
| `estado` | `TINYINT(1)` | ✅ NN | `0` | `0` = no guardado · `1` = guardado |
| `fecha_guardado` | `DATETIME` | ⬜ NULL | — | Fecha y hora en que el analista guardó este paso por última vez |
| `id_usuario_guardado` | `INT` | 🔗 FK → `usuario.id` · ⬜ NULL | — | Analista que realizó el último guardado del paso |
| `fecha_registro` | `DATETIME` | ✅ NN | `CURRENT_TIMESTAMP` | Fecha de creación del registro (al crear el modelo) |
| `fecha_actualizacion` | `DATETIME` | ✅ NN | `CURRENT_TIMESTAMP ON UPDATE` | Última modificación automática del registro |

**Restricciones e índices:**

| Nombre | Tipo | Columna(s) | Comportamiento |
|--------|------|------------|----------------|
| `pk_mn_progreso_modelo` | PRIMARY KEY | `id` | — |
| `uq_mn_progreso_paso` | UNIQUE | `id_modelo, paso_numero` | Un paso por modelo — evita duplicados |
| `fk_mnpm_modelo` | FOREIGN KEY | `id_modelo` → `modelo_negocio.id` | `ON UPDATE CASCADE · ON DELETE CASCADE` |
| `fk_mnpm_usuario_guardado` | FOREIGN KEY | `id_usuario_guardado` → `usuario.id` | `ON UPDATE CASCADE · ON DELETE SET NULL` |
| `idx_mnpm_modelo` | INDEX | `id_modelo, paso_numero` | Consulta rápida del progreso por modelo |

**Los 16 pasos del formulario SIME:**

| # | paso_descripcion |
|:-:|-----------------|
| 1 | Datos generales |
| 2 | Introducción |
| 3 | Antecedentes |
| 4 | Justificación |
| 5 | Impacto |
| 6 | Objetivo general |
| 7 | Objetivos específicos |
| 8 | Propuesta de valor |
| 9 | Portafolio de productos |
| 10 | Segmentos de clientes |
| 11 | Canales |
| 12 | Relación con clientes |
| 13 | Fuentes de ingreso |
| 14 | Recursos clave |
| 15 | Actividades clave |
| 16 | Conclusiones |

> **Inicialización automática via trigger:** El trigger `trg_mn_progreso_inicializar` (`AFTER INSERT ON modelo_negocio`) inserta automáticamente los 16 registros con `estado = 0` al crear cada modelo. No requiere llamada adicional desde la aplicación.

---

## Control de Versiones del Modelo

| Versión | Fecha | Descripción | Responsable |
|---------|-------|-------------|-------------|
| **1.0** | **2026** | **Modelo inicial: 25 tablas propias — catálogos, formulario SIME y log. Módulo de seguridad compartido con `db_modeloemp` mediante FK cruzadas.** | Unidad de Sistemas |
| **1.5** | **2026** | **`mn_proyeccion_supuestos`: + `aumento_anual_cfijos DECIMAL(18,4) DEFAULT 0` — incremento anual de costos fijos en la proyección financiera.** | Unidad de Sistemas |

---

## Glosario de siglas y términos

| Término | Significado |
|---------|-------------|
| BMC | Business Model Canvas — Modelo Canvas de Osterwalder |
| FODA | Fortalezas, Oportunidades, Debilidades, Amenazas |
| FK× | Foreign Key cruzada — referencia entre bases de datos distintas |
| GAD | Gobierno Autónomo Descentralizado |
| SIME | Sistema de Información de Modelos de Negocio |
| SMV | Salario Mínimo Vital |
| T1…T20 | Trimestres 1 al 20 de la proyección financiera a 5 años |

---

*Documento generado a partir del script `db_modeloemp_extension_SIME.sql`.*  
*Versión 1.5 — Municipio de Ibarra — Unidad de Desarrollo Económico Local — 2026*
