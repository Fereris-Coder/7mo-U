-- ============================================================
--  EXTENSIÓN SIME — db_modeloemp
--  Motor:       MariaDB 10.4.32
--  Versión:     1.5
--  Proyecto:    SIME — Sistema de Información de Modelos de Negocio
--  Entidad:     GAD Municipal San Miguel de Ibarra
--               Unidad de Desarrollo Económico Local
--
--  Descripción:
--    Agrega el módulo SIME directamente en db_modeloemp.
--    Digitaliza el formulario "Modelo de Negocio" en 16 secciones
--    organizadas en 4 grupos:
--      G1 Datos generales · G2 Documento
--      G3 Modelo de negocio · G4 Cierre
--
--    Al estar en la misma base de datos, las FK hacia usuario,
--    auditoria_acceso y demás tablas de seguridad son FK normales
--    (sin sintaxis db_modeloemp.tabla).
--
--  REQUISITO:
--    Ejecutar DESPUÉS de db_modeloemp_COMPLETO.sql (v5.1+).
--    La tabla usuario debe existir antes de este script.
--    La tabla cat_sector_emprendimiento debe existir (ya incluida
--    en db_modeloemp_COMPLETO.sql). modelo_negocio.id_sector
--    referencia directamente cat_sector_emprendimiento.id.
--
--  ORDEN DE CREACIÓN (resuelve todas las FK):
--   BLOQUE 1  — Catálogos SIME sin dependencias    (tablas 29–35)
--               cat_sector eliminado — usa cat_sector_emprendimiento
--   BLOQUE 2  — cat_estado_modelo                  (tabla  36)
--               DEBE ir ANTES de modelo_negocio
--   BLOQUE 3  — Entidad principal modelo_negocio   (tabla  37)
--   BLOQUE 4  — Secciones del documento G2         (tablas 38–41)
--   BLOQUE 5  — Secciones Canvas / FODA            (tablas 42–43)
--   BLOQUE 6  — Secciones G3 modelo de negocio     (tablas 44–49)
--               mn_propuesta_producto (45) nueva — hija de mn_propuesta_valor
--               mn_fuente_ingreso (46) nueva — padre de mn_portafolio_producto
--   BLOQUE 7  — Estructura de costos y proyección  (tablas 50–53)
--   BLOQUE 8  — Progreso del formulario SIME       (tabla  54)
--   BLOQUE 9  — Log de estado del modelo           (tabla  55)
--   BLOQUE 10 — Índices de rendimiento
--   BLOQUE 11 — Trigger de cambio de estado (trg_modelo_log_estado)
--   BLOQUE 8b — Trigger de inicialización progreso (trg_mn_progreso_inicializar)
--              Se ejecuta AFTER INSERT ON modelo_negocio — precarga 16 pasos
-- ============================================================

USE db_modeloemp;

-- ============================================================
-- BLOQUE 1 — CATÁLOGOS SIME
--   NOTA: cat_sector_emprendimiento ya existe en db_modeloemp
--   y es usada directamente por modelo_negocio.id_sector.
--   No se crea cat_sector en este script.
-- ============================================================

-- ------------------------------------------------------------
-- 29. cat_grupo_seccion
--     Los 4 grupos del flujo del formulario SIME
-- ------------------------------------------------------------
CREATE TABLE cat_grupo_seccion (
  id          INT          NOT NULL AUTO_INCREMENT,
  codigo      VARCHAR(20)  NOT NULL COMMENT 'G1, G2, G3, G4',
  descripcion VARCHAR(60)  NOT NULL,
  orden       TINYINT      NOT NULL,
  activo      TINYINT(1)   NOT NULL DEFAULT 1,
  CONSTRAINT pk_cat_grupo_seccion     PRIMARY KEY (id),
  CONSTRAINT uq_cat_grupo_seccion_cod UNIQUE (codigo)
) ENGINE=InnoDB COMMENT='Grupos del formulario SIME: Datos generales, Documento, Modelo de negocio, Cierre';

INSERT INTO cat_grupo_seccion (codigo, descripcion, orden) VALUES
  ('G1', 'Datos generales',    1),
  ('G2', 'Documento',          2),
  ('G3', 'Modelo de negocio',  3),
  ('G4', 'Cierre',             4);

-- ------------------------------------------------------------
-- 30. cat_bloque_canvas
--     9 bloques del Modelo Canvas (Business Model Canvas)
-- ------------------------------------------------------------
CREATE TABLE cat_bloque_canvas (
  id          INT          NOT NULL AUTO_INCREMENT,
  codigo      VARCHAR(5)   NOT NULL COMMENT 'kp, ka, kr, vp, cr, ch, cs, co, rs',
  descripcion VARCHAR(60)  NOT NULL,
  orden       TINYINT      NOT NULL,
  activo      TINYINT(1)   NOT NULL DEFAULT 1,
  CONSTRAINT pk_cat_bloque_canvas     PRIMARY KEY (id),
  CONSTRAINT uq_cat_bloque_canvas_cod UNIQUE (codigo)
) ENGINE=InnoDB COMMENT='Bloques del Modelo Canvas de Osterwalder — módulo SIME';

INSERT INTO cat_bloque_canvas (codigo, descripcion, orden) VALUES
  ('kp', 'Socios clave',          1),
  ('ka', 'Actividades clave',     2),
  ('kr', 'Recursos clave',        3),
  ('vp', 'Propuesta de valor',    4),
  ('cr', 'Relación con clientes', 5),
  ('ch', 'Canales',               6),
  ('cs', 'Segmentos de clientes', 7),
  ('co', 'Estructura de costos',  8),
  ('rs', 'Fuentes de ingreso',    9);

-- ------------------------------------------------------------
-- 31. cat_cuadrante_foda
--     4 cuadrantes del análisis FODA
-- ------------------------------------------------------------
CREATE TABLE cat_cuadrante_foda (
  id          INT          NOT NULL AUTO_INCREMENT,
  codigo      CHAR(1)      NOT NULL COMMENT 'F, O, D, A',
  descripcion VARCHAR(30)  NOT NULL,
  orden       TINYINT      NOT NULL,
  activo      TINYINT(1)   NOT NULL DEFAULT 1,
  CONSTRAINT pk_cat_cuadrante_foda     PRIMARY KEY (id),
  CONSTRAINT uq_cat_cuadrante_foda_cod UNIQUE (codigo)
) ENGINE=InnoDB COMMENT='Cuadrantes del análisis FODA — módulo SIME';

INSERT INTO cat_cuadrante_foda (codigo, descripcion, orden) VALUES
  ('F', 'Fortalezas',    1),
  ('O', 'Oportunidades', 2),
  ('D', 'Debilidades',   3),
  ('A', 'Amenazas',      4);

-- ------------------------------------------------------------
-- 32. cat_categoria_insumo
--     Categorías de la tabla de costos variables
-- ------------------------------------------------------------
CREATE TABLE cat_categoria_insumo (
  id          INT          NOT NULL AUTO_INCREMENT,
  descripcion VARCHAR(40)  NOT NULL,
  activo      TINYINT(1)   NOT NULL DEFAULT 1,
  CONSTRAINT pk_cat_categoria_insumo PRIMARY KEY (id)
) ENGINE=InnoDB COMMENT='Categorías de insumos y costos variables — módulo SIME';

INSERT INTO cat_categoria_insumo (descripcion) VALUES
  ('Materia prima'),('Mano de obra'),('Insumo'),('Empaque'),('Otro');

-- ------------------------------------------------------------
-- 33. cat_categoria_inversion
--     Categorías de la tabla de inversión inicial
-- ------------------------------------------------------------
CREATE TABLE cat_categoria_inversion (
  id          INT          NOT NULL AUTO_INCREMENT,
  descripcion VARCHAR(40)  NOT NULL,
  activo      TINYINT(1)   NOT NULL DEFAULT 1,
  CONSTRAINT pk_cat_categoria_inversion PRIMARY KEY (id)
) ENGINE=InnoDB COMMENT='Categorías de inversión inicial — módulo SIME';

INSERT INTO cat_categoria_inversion (descripcion) VALUES
  ('Maquinaria'),('Equipos'),('Mobiliario'),('Adecuaciones'),
  ('Capital de trabajo'),('Financiamiento'),('Otro');

-- ------------------------------------------------------------
-- 34. cat_unidad_medida
--     Unidades de medida para insumos
-- ------------------------------------------------------------
CREATE TABLE cat_unidad_medida (
  id          INT          NOT NULL AUTO_INCREMENT,
  descripcion VARCHAR(20)  NOT NULL,
  activo      TINYINT(1)   NOT NULL DEFAULT 1,
  CONSTRAINT pk_cat_unidad_medida PRIMARY KEY (id)
) ENGINE=InnoDB COMMENT='Unidades de medida para insumos y materiales — módulo SIME';

INSERT INTO cat_unidad_medida (descripcion) VALUES
  ('unidades'),('kilogramos'),('gramos'),('libras'),
  ('litros'),('mililitros'),('funda'),('paquete'),
  ('docena'),('metro'),('hora'),('otro');

-- ------------------------------------------------------------
-- 35. cat_tipo_servicio_fijo
--     Tipos de costos fijos mensuales más comunes
-- ------------------------------------------------------------
CREATE TABLE cat_tipo_servicio_fijo (
  id          INT          NOT NULL AUTO_INCREMENT,
  descripcion VARCHAR(60)  NOT NULL,
  activo      TINYINT(1)   NOT NULL DEFAULT 1,
  CONSTRAINT pk_cat_tipo_servicio_fijo PRIMARY KEY (id)
) ENGINE=InnoDB COMMENT='Tipos de costos fijos mensuales — módulo SIME';

INSERT INTO cat_tipo_servicio_fijo (descripcion) VALUES
  ('Servicio de agua'),('Servicio de luz'),('Servicio de internet'),
  ('Arriendo'),('Mantenimiento del equipo básico'),
  ('Teléfono'),('Transporte'),('Otro');

-- ============================================================
-- BLOQUE 2 — cat_estado_modelo
--   DEBE crearse ANTES de modelo_negocio porque ese formulario
--   tiene FK hacia esta tabla.
-- ============================================================

-- ------------------------------------------------------------
-- 36. cat_estado_modelo
--     Flujo de aprobación del modelo de negocio:
--       BORRADOR    → en elaboración por el analista
--       EN_REVISION → enviado al supervisor para validación
--       APROBADO    → validado y entregado al emprendedor
--       RECHAZADO   → requiere correcciones por el analista
-- ------------------------------------------------------------
CREATE TABLE cat_estado_modelo (
  id          INT          NOT NULL AUTO_INCREMENT,
  codigo      VARCHAR(20)  NOT NULL
    COMMENT 'BORRADOR, EN_REVISION, APROBADO, RECHAZADO',
  descripcion VARCHAR(80)  NOT NULL,
  es_terminal TINYINT(1)   NOT NULL DEFAULT 0
    COMMENT '1 = estado final; Angular bloquea nuevas transiciones',
  orden       TINYINT      NOT NULL,
  activo      TINYINT(1)   NOT NULL DEFAULT 1,
  CONSTRAINT pk_cat_estado_modelo     PRIMARY KEY (id),
  CONSTRAINT uq_cat_estado_modelo_cod UNIQUE (codigo)
) ENGINE=InnoDB COMMENT='Estados del ciclo de vida del modelo de negocio — módulo SIME';

INSERT INTO cat_estado_modelo (codigo, descripcion, es_terminal, orden) VALUES
  ('BORRADOR',    'Borrador — modelo en construcción',         0, 1),
  ('EN_REVISION', 'En revisión — entregado al supervisor',     0, 2),
  ('APROBADO',    'Aprobado — modelo validado y entregado',    1, 3),
  ('RECHAZADO',   'Rechazado — requiere correcciones',         1, 4);

-- ============================================================
-- BLOQUE 3 — ENTIDAD PRINCIPAL: modelo_negocio
-- ============================================================

-- ------------------------------------------------------------
-- 37. modelo_negocio
--     Encabezado del formulario "Modelo de Negocio".
--     Una persona puede tener más de un modelo en distintas
--     fechas o convocatorias (trámites diferentes).
--     id_usuario_registro referencia a usuario (misma BD).
-- ------------------------------------------------------------
CREATE TABLE modelo_negocio (
  id                      INT           NOT NULL AUTO_INCREMENT,
  -- Datos del trámite
  n_tramite               VARCHAR(25)   NOT NULL
    COMMENT 'Número de trámite municipal — ej: ATPE-00071-2025',
  fecha_ingreso           DATE          NOT NULL,
  -- Datos del emprendedor (pre-cargados desde el registro previo)
  nombre_emprendimiento   VARCHAR(150)  NOT NULL,
  id_sector               INT           NOT NULL
    COMMENT 'FK → cat_sector_emprendimiento.id — reutiliza catálogo existente de db_modeloemp',
  producto_linea          VARCHAR(100)  NULL COMMENT 'Producto o línea principal',
  -- Analista responsable
  analista                VARCHAR(150)  NOT NULL,
  observaciones           TEXT          NULL COMMENT 'Notas internas del analista (no se imprimen)',
  -- Estado del flujo de aprobación
  id_estado               INT           NOT NULL DEFAULT 1
    COMMENT 'FK → cat_estado_modelo.id — flujo: BORRADOR→EN_REVISION→APROBADO/RECHAZADO',
  -- Control
  fecha_registro          DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP,
  fecha_actualizacion     DATETIME      NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  id_usuario_registro     INT           NULL
    COMMENT 'FK → usuario.id — analista que creó el modelo en el sistema',
  activo                  TINYINT(1)    NOT NULL DEFAULT 1,
  CONSTRAINT pk_modelo_negocio      PRIMARY KEY (id),
  CONSTRAINT uq_modelo_negocio_tram UNIQUE (n_tramite),
  CONSTRAINT fk_mn_sector           FOREIGN KEY (id_sector)
    REFERENCES cat_sector_emprendimiento(id) ON UPDATE CASCADE ON DELETE RESTRICT,
  CONSTRAINT fk_mn_estado           FOREIGN KEY (id_estado)
    REFERENCES cat_estado_modelo(id) ON UPDATE CASCADE ON DELETE RESTRICT,
  CONSTRAINT fk_mn_usuario_reg      FOREIGN KEY (id_usuario_registro)
    REFERENCES usuario(id)           ON UPDATE CASCADE ON DELETE SET NULL
) ENGINE=InnoDB COMMENT='Encabezado del formulario Modelo de Negocio por trámite — módulo SIME';

-- ============================================================
-- BLOQUE 4 — SECCIONES DEL DOCUMENTO (G2)
--   Relación 1:1 con modelo_negocio salvo mn_objetivo_especifico
-- ============================================================

-- ------------------------------------------------------------
-- 38. mn_introduccion
--     Sección G2-01: reseña introductoria e importancia
-- ------------------------------------------------------------
CREATE TABLE mn_introduccion (
  id           INT  NOT NULL AUTO_INCREMENT,
  id_modelo    INT  NOT NULL,
  introduccion TEXT NULL COMMENT 'Reseña introductoria del emprendimiento',
  importancia  TEXT NULL COMMENT 'Importancia del modelo como documento de gestión',
  CONSTRAINT pk_mn_introduccion PRIMARY KEY (id),
  CONSTRAINT uq_mn_introduccion UNIQUE (id_modelo),
  CONSTRAINT fk_mni_modelo      FOREIGN KEY (id_modelo)
    REFERENCES modelo_negocio(id) ON UPDATE CASCADE ON DELETE CASCADE
) ENGINE=InnoDB COMMENT='Sección G2-01 — Introducción del modelo de negocio';

-- ------------------------------------------------------------
-- 39. mn_contexto
--     Secciones G2-02/03/04: antecedentes, justificación,
--     objetivo general. Los objetivos específicos van en
--     mn_objetivo_especifico (1:N).
-- ------------------------------------------------------------
CREATE TABLE mn_contexto (
  id               INT  NOT NULL AUTO_INCREMENT,
  id_modelo        INT  NOT NULL,
  antecedentes     TEXT NULL,
  justificacion    TEXT NULL,
  impacto          TEXT NULL COMMENT 'Impacto esperado del emprendimiento en el entorno social y económico',
  objetivo_general TEXT NULL,
  CONSTRAINT pk_mn_contexto PRIMARY KEY (id),
  CONSTRAINT uq_mn_contexto UNIQUE (id_modelo),
  CONSTRAINT fk_mnc_modelo  FOREIGN KEY (id_modelo)
    REFERENCES modelo_negocio(id) ON UPDATE CASCADE ON DELETE CASCADE
) ENGINE=InnoDB COMMENT='Secciones G2-02/03/04 — Antecedentes, Justificación, Impacto y Objetivo general';

-- ------------------------------------------------------------
-- 40. mn_objetivo_especifico
--     Lista de objetivos específicos (1:N)
-- ------------------------------------------------------------
CREATE TABLE mn_objetivo_especifico (
  id          INT  NOT NULL AUTO_INCREMENT,
  id_modelo   INT  NOT NULL,
  orden       TINYINT NOT NULL DEFAULT 1,
  descripcion TEXT NOT NULL,
  CONSTRAINT pk_mn_objetivo_esp PRIMARY KEY (id),
  CONSTRAINT fk_mnoe_modelo     FOREIGN KEY (id_modelo)
    REFERENCES modelo_negocio(id) ON UPDATE CASCADE ON DELETE CASCADE
) ENGINE=InnoDB COMMENT='Objetivos específicos del modelo de negocio (lista numerada)';

-- ------------------------------------------------------------
-- 41. mn_conclusiones
--     Sección G4-01: síntesis de factibilidad
-- ------------------------------------------------------------
CREATE TABLE mn_conclusiones (
  id           INT  NOT NULL AUTO_INCREMENT,
  id_modelo    INT  NOT NULL,
  conclusiones TEXT NULL,
  CONSTRAINT pk_mn_conclusiones PRIMARY KEY (id),
  CONSTRAINT uq_mn_conclusiones UNIQUE (id_modelo),
  CONSTRAINT fk_mnco_modelo     FOREIGN KEY (id_modelo)
    REFERENCES modelo_negocio(id) ON UPDATE CASCADE ON DELETE CASCADE
) ENGINE=InnoDB COMMENT='Sección G4-01 — Conclusiones del modelo de negocio';

-- ============================================================
-- BLOQUE 5 — CANVAS Y FODA (G4-02 Anexos)
-- ============================================================

-- ------------------------------------------------------------
-- 42. mn_canvas
--     9 bloques del Modelo Canvas (N:M con cat_bloque_canvas)
-- ------------------------------------------------------------
CREATE TABLE mn_canvas (
  id          INT  NOT NULL AUTO_INCREMENT,
  id_modelo   INT  NOT NULL,
  id_bloque   INT  NOT NULL COMMENT 'FK → cat_bloque_canvas.id',
  contenido   TEXT NULL,
  CONSTRAINT pk_mn_canvas   PRIMARY KEY (id),
  CONSTRAINT uq_mn_canvas   UNIQUE (id_modelo, id_bloque),
  CONSTRAINT fk_mnca_modelo FOREIGN KEY (id_modelo)
    REFERENCES modelo_negocio(id)    ON UPDATE CASCADE ON DELETE CASCADE,
  CONSTRAINT fk_mnca_bloque FOREIGN KEY (id_bloque)
    REFERENCES cat_bloque_canvas(id) ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB COMMENT='Bloques del Modelo Canvas por modelo de negocio';

-- ------------------------------------------------------------
-- 43. mn_foda
--     4 cuadrantes del análisis FODA (N:M con cat_cuadrante_foda)
-- ------------------------------------------------------------
CREATE TABLE mn_foda (
  id            INT  NOT NULL AUTO_INCREMENT,
  id_modelo     INT  NOT NULL,
  id_cuadrante  INT  NOT NULL COMMENT 'FK → cat_cuadrante_foda.id',
  contenido     TEXT NULL,
  CONSTRAINT pk_mn_foda    PRIMARY KEY (id),
  CONSTRAINT uq_mn_foda    UNIQUE (id_modelo, id_cuadrante),
  CONSTRAINT fk_mnf_modelo FOREIGN KEY (id_modelo)
    REFERENCES modelo_negocio(id)     ON UPDATE CASCADE ON DELETE CASCADE,
  CONSTRAINT fk_mnf_cuad   FOREIGN KEY (id_cuadrante)
    REFERENCES cat_cuadrante_foda(id) ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB COMMENT='Análisis FODA por modelo de negocio';

-- ============================================================
-- BLOQUE 6 — SECCIONES G3: MODELO DE NEGOCIO
-- ============================================================

-- ------------------------------------------------------------
-- 44. mn_propuesta_valor
--     Propuesta de valor (texto) — tabla hija mn_propuesta_producto
-- ------------------------------------------------------------
CREATE TABLE mn_propuesta_valor (
  id              INT  NOT NULL AUTO_INCREMENT,
  id_modelo       INT  NOT NULL,
  propuesta_valor TEXT NULL,
  CONSTRAINT pk_mn_propuesta PRIMARY KEY (id),
  CONSTRAINT uq_mn_propuesta UNIQUE (id_modelo),
  CONSTRAINT fk_mnpv_modelo  FOREIGN KEY (id_modelo)
    REFERENCES modelo_negocio(id) ON UPDATE CASCADE ON DELETE CASCADE
) ENGINE=InnoDB COMMENT='Sección G3 — Propuesta de valor del modelo de negocio';

-- ------------------------------------------------------------
-- 45. mn_propuesta_producto
--     Tabla hija de mn_propuesta_valor (1:N).
--     codigo_producto es la CLAVE PRIMARIA NATURAL de la tabla
--     y es heredada por mn_portafolio_producto como FK,
--     vinculando cada ítem del portafolio con su producto
--     definido en la propuesta de valor.
-- ------------------------------------------------------------
CREATE TABLE mn_propuesta_producto (
  codigo_producto  VARCHAR(30)   NOT NULL
    COMMENT 'Clave primaria natural — código único del producto',
  id_propuesta     INT           NOT NULL
    COMMENT 'FK → mn_propuesta_valor.id',
  nombre           VARCHAR(100)  NOT NULL COMMENT 'Nombre del producto',
  imagen           TEXT          NULL     COMMENT 'Ruta física o URL de la imagen del producto',
  CONSTRAINT pk_mn_propuesta_prod  PRIMARY KEY (codigo_producto),
  CONSTRAINT fk_mnprod_propuesta   FOREIGN KEY (id_propuesta)
    REFERENCES mn_propuesta_valor(id) ON UPDATE CASCADE ON DELETE CASCADE
) ENGINE=InnoDB COMMENT='Detalle de productos de la propuesta de valor — codigo_producto como PK natural';

-- ------------------------------------------------------------
-- 46. mn_fuente_ingreso
--     Fuentes de ingreso del modelo de negocio (1:N con
--     modelo_negocio). Cada fuente agrupa un conjunto de
--     productos del portafolio (1:N con mn_portafolio_producto).
-- ------------------------------------------------------------
CREATE TABLE mn_fuente_ingreso (
  id              INT   NOT NULL AUTO_INCREMENT,
  id_modelo       INT   NOT NULL
    COMMENT 'FK → modelo_negocio.id',
  fuente_ingreso  TEXT  NOT NULL COMMENT 'Descripción de la fuente o línea de ingreso',
  CONSTRAINT pk_mn_fuente_ingreso  PRIMARY KEY (id),
  CONSTRAINT fk_mnfi_modelo        FOREIGN KEY (id_modelo)
    REFERENCES modelo_negocio(id) ON UPDATE CASCADE ON DELETE CASCADE
) ENGINE=InnoDB COMMENT='Fuentes de ingreso del modelo de negocio (1:N con modelo_negocio)';

-- ------------------------------------------------------------
-- 47. mn_portafolio_producto
--     Portafolio de productos por fuente de ingreso (1:N).
--     codigo_producto hereda de mn_propuesta_producto.codigo_producto
--     vinculando el precio/peso del portafolio con la definición
--     del producto en la propuesta de valor.
--     Columnas producto y descripcion eliminadas — el nombre e
--     imagen del producto residen en mn_propuesta_producto.
-- ------------------------------------------------------------
CREATE TABLE mn_portafolio_producto (
  id                INT            NOT NULL AUTO_INCREMENT,
  id_fuente_ingreso INT            NOT NULL
    COMMENT 'FK → mn_fuente_ingreso.id',
  codigo_producto   VARCHAR(30)    NULL
    COMMENT 'FK → mn_propuesta_producto.codigo_producto — hereda el producto de la propuesta',
  orden             TINYINT        NOT NULL DEFAULT 1,
  precio            DECIMAL(10,2)  NULL  COMMENT 'Precio de venta unitario en USD',
  peso              INT            NULL  COMMENT 'Peso del producto en gramos',
  CONSTRAINT pk_mn_portafolio      PRIMARY KEY (id),
  CONSTRAINT fk_mnpp_fuente        FOREIGN KEY (id_fuente_ingreso)
    REFERENCES mn_fuente_ingreso(id)      ON UPDATE CASCADE ON DELETE CASCADE,
  CONSTRAINT fk_mnpp_codigo_prod   FOREIGN KEY (codigo_producto)
    REFERENCES mn_propuesta_producto(codigo_producto) ON UPDATE CASCADE ON DELETE SET NULL
) ENGINE=InnoDB COMMENT='Portafolio de productos por fuente de ingreso — hereda codigo_producto de mn_propuesta_producto';

-- ------------------------------------------------------------
-- 48. mn_clientes_canales
--     Segmentos, canales, relación con clientes e ingresos
-- ------------------------------------------------------------
CREATE TABLE mn_clientes_canales (
  id             INT  NOT NULL AUTO_INCREMENT,
  id_modelo      INT  NOT NULL,
  segmentos      TEXT NULL COMMENT 'Descripción de los segmentos de clientes objetivo',
  canales        TEXT NULL COMMENT 'Canales de distribución y contacto',
  relacion       TEXT NULL COMMENT 'Tipo de relación y estrategia de fidelización',
  ingresos_texto TEXT NULL COMMENT 'Descripción narrativa de las fuentes de ingreso',
  CONSTRAINT pk_mn_clientes PRIMARY KEY (id),
  CONSTRAINT uq_mn_clientes UNIQUE (id_modelo),
  CONSTRAINT fk_mncc_modelo FOREIGN KEY (id_modelo)
    REFERENCES modelo_negocio(id) ON UPDATE CASCADE ON DELETE CASCADE
) ENGINE=InnoDB COMMENT='Sección G3 — Segmentos, canales, relación e ingresos';

-- ------------------------------------------------------------
-- 49. mn_recursos_actividades
--     Recursos clave (financieros, físicos, local),
--     actividades clave y socios clave
-- ------------------------------------------------------------
CREATE TABLE mn_recursos_actividades (
  id                   INT  NOT NULL AUTO_INCREMENT,
  id_modelo            INT  NOT NULL,
  recursos_financieros TEXT NULL,
  recursos_fisicos     TEXT NULL COMMENT 'Equipos, materiales e insumos disponibles',
  mobiliario           TEXT NULL,
  local                TEXT NULL COMMENT 'Descripción del local o punto de operación',
  actividades          TEXT NULL COMMENT 'Actividades clave del proceso productivo',
  socios               TEXT NULL COMMENT 'Socios clave, alianzas y colaboradores',
  CONSTRAINT pk_mn_recursos PRIMARY KEY (id),
  CONSTRAINT uq_mn_recursos UNIQUE (id_modelo),
  CONSTRAINT fk_mnra_modelo FOREIGN KEY (id_modelo)
    REFERENCES modelo_negocio(id) ON UPDATE CASCADE ON DELETE CASCADE
) ENGINE=InnoDB COMMENT='Sección G3 — Recursos clave, actividades y socios';

-- ============================================================
-- BLOQUE 7 — ESTRUCTURA DE COSTOS Y PROYECCIÓN FINANCIERA
-- ============================================================

-- ------------------------------------------------------------
-- 50. mn_costo_variable
--     Insumos y materiales (1:N).
--     costo_total = cantidad × costo_unitario → calculado en app
-- ------------------------------------------------------------
CREATE TABLE mn_costo_variable (
  id             INT           NOT NULL AUTO_INCREMENT,
  id_modelo      INT           NOT NULL,
  id_categoria   INT           NOT NULL,
  descripcion    VARCHAR(150)  NOT NULL,
  cantidad       DECIMAL(10,3) NOT NULL DEFAULT 0,
  id_unidad      INT           NULL,
  costo_unitario DECIMAL(10,2) NOT NULL DEFAULT 0.00,
  CONSTRAINT pk_mn_costo_var   PRIMARY KEY (id),
  CONSTRAINT fk_mncv_modelo    FOREIGN KEY (id_modelo)
    REFERENCES modelo_negocio(id)       ON UPDATE CASCADE ON DELETE CASCADE,
  CONSTRAINT fk_mncv_categoria FOREIGN KEY (id_categoria)
    REFERENCES cat_categoria_insumo(id) ON UPDATE CASCADE ON DELETE RESTRICT,
  CONSTRAINT fk_mncv_unidad    FOREIGN KEY (id_unidad)
    REFERENCES cat_unidad_medida(id)    ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB COMMENT='Costos variables — insumos y materiales por modelo de negocio';

-- ------------------------------------------------------------
-- 51. mn_costo_fijo
--     Costos fijos mensuales (1:N)
-- ------------------------------------------------------------
CREATE TABLE mn_costo_fijo (
  id        INT            NOT NULL AUTO_INCREMENT,
  id_modelo INT            NOT NULL,
  detalle   VARCHAR(150)   NOT NULL,
  valor     DECIMAL(10,2)  NOT NULL DEFAULT 0.00 COMMENT 'Valor mensual en USD',
  CONSTRAINT pk_mn_costo_fijo PRIMARY KEY (id),
  CONSTRAINT fk_mncf_modelo   FOREIGN KEY (id_modelo)
    REFERENCES modelo_negocio(id) ON UPDATE CASCADE ON DELETE CASCADE
) ENGINE=InnoDB COMMENT='Costos fijos mensuales por modelo de negocio';

-- ------------------------------------------------------------
-- 52. mn_inversion_inicial
--     Inversión inicial (1:N)
-- ------------------------------------------------------------
CREATE TABLE mn_inversion_inicial (
  id            INT            NOT NULL AUTO_INCREMENT,
  id_modelo     INT            NOT NULL,
  id_categoria  INT            NOT NULL,
  descripcion   VARCHAR(150)   NOT NULL,
  costo         DECIMAL(10,2)  NOT NULL DEFAULT 0.00,
  CONSTRAINT pk_mn_inversion   PRIMARY KEY (id),
  CONSTRAINT fk_mnii_modelo    FOREIGN KEY (id_modelo)
    REFERENCES modelo_negocio(id)          ON UPDATE CASCADE ON DELETE CASCADE,
  CONSTRAINT fk_mnii_categoria FOREIGN KEY (id_categoria)
    REFERENCES cat_categoria_inversion(id) ON UPDATE CASCADE ON DELETE RESTRICT
) ENGINE=InnoDB COMMENT='Inversión inicial por modelo de negocio';

-- ------------------------------------------------------------
-- 53. mn_proyeccion_supuestos
--     6 supuestos de la proyección financiera 5 años / 20 trim.
--     Los 20 trimestres se calculan en NestJS / .NET, no se
--     persisten en BD para evitar inconsistencias.
-- ------------------------------------------------------------
CREATE TABLE mn_proyeccion_supuestos (
  id           INT            NOT NULL AUTO_INCREMENT,
  id_modelo    INT            NOT NULL,
  precio       DECIMAL(10,2)  NOT NULL DEFAULT 1.00
    COMMENT 'Precio de venta unitario en USD',
  costos_fijos DECIMAL(10,2)  NOT NULL DEFAULT 0.00
    COMMENT 'Costos fijos trimestrales totales en USD',
  crecimiento  DECIMAL(5,2)   NOT NULL DEFAULT 0.00
    COMMENT 'Tasa de crecimiento trimestral en %',
  start_units  INT            NOT NULL DEFAULT 0
    COMMENT 'Unidades vendidas en el primer trimestre (T1)',
  var_ratio    DECIMAL(5,2)   NOT NULL DEFAULT 0.00
    COMMENT 'Costos variables como % del ingreso trimestral',
  margen       DECIMAL(5,2)   NOT NULL DEFAULT 0.00
    COMMENT 'Margen de ganancia objetivo en %',
  aumento_anual_cfijos DECIMAL(18,4) NOT NULL DEFAULT 0.0000
    COMMENT 'Incremento anual aplicado a los costos fijos en la proyección — agregado v1.5',
  CONSTRAINT pk_mn_proy_sup PRIMARY KEY (id),
  CONSTRAINT uq_mn_proy_sup UNIQUE (id_modelo),
  CONSTRAINT fk_mnps_modelo FOREIGN KEY (id_modelo)
    REFERENCES modelo_negocio(id) ON UPDATE CASCADE ON DELETE CASCADE
) ENGINE=InnoDB COMMENT='Supuestos proyección financiera 5 años — módulo SIME';

-- ============================================================
-- BLOQUE 8 — PROGRESO DEL FORMULARIO SIME
--   Registra el estado de guardado de cada uno de los 16 pasos
--   del formulario Modelo de Negocio. Se crea un registro por
--   cada paso cuando el modelo es creado (INSERT inicial con
--   estado = 0). El analista lo actualiza a 1 al guardar
--   cada sección desde el frontend Angular.
-- ============================================================

-- ------------------------------------------------------------
-- 54. mn_progreso_modelo
--     Seguimiento del avance por sección del formulario.
--     Relación 1:N con modelo_negocio (16 filas por modelo,
--     una por cada paso del formulario SIME).
-- ------------------------------------------------------------
CREATE TABLE mn_progreso_modelo (
  id                  INT          NOT NULL AUTO_INCREMENT,
  id_modelo           INT          NOT NULL
    COMMENT 'FK → modelo_negocio.id',
  paso_numero         TINYINT      NOT NULL
    COMMENT 'Número de paso en el flujo del formulario (1–16)',
  paso_descripcion    VARCHAR(100) NOT NULL
    COMMENT 'Nombre legible del paso para mostrar en la interfaz',
  estado              TINYINT(1)   NOT NULL DEFAULT 0
    COMMENT '0 = no guardado · 1 = guardado',
  -- Auditoría
  fecha_guardado      DATETIME     NULL
    COMMENT 'Fecha y hora en que el analista guardó este paso por última vez',
  id_usuario_guardado INT          NULL
    COMMENT 'FK → usuario.id — analista que guardó este paso',
  fecha_registro      DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP
    COMMENT 'Fecha de creación del registro (al crear el modelo)',
  fecha_actualizacion DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
    COMMENT 'Última modificación del registro',
  CONSTRAINT pk_mn_progreso_modelo    PRIMARY KEY (id),
  CONSTRAINT uq_mn_progreso_paso      UNIQUE (id_modelo, paso_numero),
  CONSTRAINT fk_mnpm_modelo           FOREIGN KEY (id_modelo)
    REFERENCES modelo_negocio(id)     ON UPDATE CASCADE ON DELETE CASCADE,
  CONSTRAINT fk_mnpm_usuario_guardado FOREIGN KEY (id_usuario_guardado)
    REFERENCES usuario(id)            ON UPDATE CASCADE ON DELETE SET NULL
) ENGINE=InnoDB COMMENT='Progreso por paso del formulario Modelo de Negocio (16 pasos)';

-- ============================================================
-- TRIGGER DE INICIALIZACIÓN DE PROGRESO
--   Se ejecuta automáticamente AFTER INSERT en modelo_negocio.
--   Inserta los 16 pasos con estado = 0 para el nuevo modelo,
--   sin necesidad de llamada manual desde la aplicación.
-- ============================================================

DELIMITER $$

CREATE TRIGGER trg_mn_progreso_inicializar
AFTER INSERT ON modelo_negocio
FOR EACH ROW
BEGIN
  INSERT INTO mn_progreso_modelo (id_modelo, paso_numero, paso_descripcion) VALUES
    (NEW.id,  1, 'Datos generales'),
    (NEW.id,  2, 'Introducción'),
    (NEW.id,  3, 'Antecedentes'),
    (NEW.id,  4, 'Justificación'),
    (NEW.id,  5, 'Impacto'),
    (NEW.id,  6, 'Objetivo general'),
    (NEW.id,  7, 'Objetivos específicos'),
    (NEW.id,  8, 'Propuesta de valor'),
    (NEW.id,  9, 'Portafolio de productos'),
    (NEW.id, 10, 'Segmentos de clientes'),
    (NEW.id, 11, 'Canales'),
    (NEW.id, 12, 'Relación con clientes'),
    (NEW.id, 13, 'Fuentes de ingreso'),
    (NEW.id, 14, 'Recursos clave'),
    (NEW.id, 15, 'Actividades clave'),
    (NEW.id, 16, 'Conclusiones');
END$$

DELIMITER ;

-- ============================================================
-- BLOQUE 9 — LOG DE ESTADO
--   Bitácora append-only de cambios de id_estado en
--   modelo_negocio. FK a usuario en la misma BD (sin cruce).
-- ============================================================

-- ------------------------------------------------------------
-- 55. modelo_log_estado
--     Solo se inserta cuando id_estado cambia (trigger).
--     id_usuario referencia usuario de esta misma BD.
-- ------------------------------------------------------------
CREATE TABLE modelo_log_estado (
  id                 BIGINT       NOT NULL AUTO_INCREMENT
    COMMENT 'BIGINT: soporta alto volumen de eventos',
  id_modelo          INT          NOT NULL
    COMMENT 'Modelo de negocio cuyo estado cambió',
  id_estado_anterior INT          NOT NULL
    COMMENT 'Estado desde el que se transicionó (valor OLD)',
  id_estado_nuevo    INT          NOT NULL
    COMMENT 'Estado al que se transicionó (valor NEW)',
  id_usuario         INT          NULL
    COMMENT 'FK → usuario.id — NULL = proceso automático',
  motivo             VARCHAR(300) NULL
    COMMENT 'Justificación del cambio ingresada desde la interfaz',
  fecha_cambio       DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
  ip_origen          VARCHAR(45)  NULL     COMMENT 'IPv4 o IPv6 del cliente',
  CONSTRAINT pk_modelo_log_estado   PRIMARY KEY (id),
  CONSTRAINT fk_mls_modelo          FOREIGN KEY (id_modelo)
    REFERENCES modelo_negocio(id)    ON UPDATE CASCADE ON DELETE RESTRICT,
  CONSTRAINT fk_mls_estado_anterior FOREIGN KEY (id_estado_anterior)
    REFERENCES cat_estado_modelo(id) ON UPDATE CASCADE ON DELETE RESTRICT,
  CONSTRAINT fk_mls_estado_nuevo    FOREIGN KEY (id_estado_nuevo)
    REFERENCES cat_estado_modelo(id) ON UPDATE CASCADE ON DELETE RESTRICT,
  CONSTRAINT fk_mls_usuario         FOREIGN KEY (id_usuario)
    REFERENCES usuario(id)           ON UPDATE CASCADE ON DELETE SET NULL
) ENGINE=InnoDB COMMENT='Log inmutable de cambios de estado del modelo de negocio';

-- ============================================================
-- BLOQUE 10 — ÍNDICES DE RENDIMIENTO
-- ============================================================

CREATE INDEX idx_mn_estado
  ON modelo_negocio (id_estado);

CREATE INDEX idx_mn_analista
  ON modelo_negocio (analista);

CREATE INDEX idx_mn_tramite
  ON modelo_negocio (n_tramite);

CREATE INDEX idx_mncv_modelo
  ON mn_costo_variable (id_modelo);

CREATE INDEX idx_mncf_modelo
  ON mn_costo_fijo (id_modelo);

CREATE INDEX idx_mnii_modelo
  ON mn_inversion_inicial (id_modelo);

-- Progreso por modelo
CREATE INDEX idx_mnpm_modelo
  ON mn_progreso_modelo (id_modelo, paso_numero);

CREATE INDEX idx_mls_modelo_fecha
  ON modelo_log_estado (id_modelo, fecha_cambio);

CREATE INDEX idx_mls_estado_nuevo_fecha
  ON modelo_log_estado (id_estado_nuevo, fecha_cambio);

-- ============================================================
-- BLOQUE 11 — TRIGGER DE CAMBIO DE ESTADO
--
--   AFTER UPDATE sobre modelo_negocio.
--   Solo dispara cuando id_estado cambia de valor.
--
--   La aplicación (NestJS / .NET) debe inyectar ANTES del UPDATE:
--     SET @app_usuario_id    = <id del usuario en sesión>;
--     SET @app_motivo_cambio = '<justificación del cambio>';
--     SET @app_ip_origen     = '<ip del cliente>';
--
--   Ejemplo de uso:
--     SET @app_usuario_id    = 3;
--     SET @app_motivo_cambio = 'Modelo revisado y validado';
--     SET @app_ip_origen     = '192.168.1.100';
--     UPDATE modelo_negocio
--        SET id_estado = 3  -- APROBADO
--      WHERE id = 7;
-- ============================================================

DELIMITER $$

CREATE TRIGGER trg_modelo_log_estado
AFTER UPDATE ON modelo_negocio
FOR EACH ROW
BEGIN
  IF NEW.id_estado <> OLD.id_estado THEN
    INSERT INTO modelo_log_estado (
      id_modelo,
      id_estado_anterior,
      id_estado_nuevo,
      id_usuario,
      motivo,
      fecha_cambio,
      ip_origen
    ) VALUES (
      NEW.id,
      OLD.id_estado,
      NEW.id_estado,
      @app_usuario_id,
      @app_motivo_cambio,
      NOW(),
      @app_ip_origen
    );
  END IF;
END$$

DELIMITER ;

-- ============================================================
-- FIN DEL SCRIPT — EXTENSIÓN SIME en db_modeloemp v1.0
-- Tablas agregadas: 28  (tablas 29–55, sin cat_sector)
-- Cambios v1.2:
--   modelo_negocio: eliminadas nombre_emprendedor, ci, contacto, correo, direccion
--   mn_contexto: + impacto TEXT NULL
--   mn_propuesta_producto (45): tabla hija de mn_propuesta_valor
--   mn_fuente_ingreso (46): nueva tabla padre de mn_portafolio_producto
--   mn_portafolio_producto: + peso INT NULL, FK → mn_fuente_ingreso
--   mn_propuesta_producto.imagen: VARCHAR(300) → TEXT
--   mn_progreso_modelo (54): nueva tabla, 16 pasos por modelo
--   mn_propuesta_producto.imagen: VARCHAR(300) → TEXT
--   mn_propuesta_producto: codigo → codigo_producto (PK natural, sin id AI)
--   mn_portafolio_producto: -producto -descripcion, +codigo_producto FK
--     FK → mn_propuesta_producto.codigo_producto ON UPDATE CASCADE ON DELETE SET NULL
-- Cambios v1.5:
--   mn_proyeccion_supuestos: + aumento_anual_cfijos DECIMAL(18,4) NOT NULL DEFAULT 0.0000
--     Incremento anual aplicado a los costos fijos en la proyección financiera
-- Índices nuevos:    9
-- Triggers nuevos:   1
--
-- MAPA COMPLETO DE TABLAS SIME (dentro de db_modeloemp):
--
--  CATÁLOGOS SIME (8 tablas):
--    cat_grupo_seccion       (30)
--    cat_bloque_canvas       (31)
--    cat_cuadrante_foda      (32)
--    cat_categoria_insumo    (33)
--    cat_categoria_inversion (34)
--    cat_unidad_medida       (35)
--    cat_tipo_servicio_fijo  (36)
--
--  CATÁLOGO DE ESTADO (1 tabla — antes de modelo_negocio):
--    cat_estado_modelo       (37)
--
--  ENTIDAD PRINCIPAL (1 tabla):
--    modelo_negocio                          (37)
--    FK → cat_sector_emprendimiento (existente), cat_estado_modelo, usuario
--
--  SECCIONES G2 (4 tablas, 1:1 o 1:N):
--    mn_introduccion                         (38)
--    mn_contexto                             (39)
--    mn_objetivo_especifico  (40) — 1:N
--    mn_conclusiones                         (41)
--
--  CANVAS + FODA (2 tablas, N:M):
--    mn_canvas                               (42)
--    mn_foda                                 (43)
--
--  SECCIONES G3 (4 tablas, 1:1 o 1:N):
--    mn_propuesta_valor                      (44)
--    mn_propuesta_producto   (45) — PK=codigo_producto, hija de mn_propuesta_valor
--    mn_fuente_ingreso       (46) — 1:N — padre de mn_portafolio_producto
--    mn_portafolio_producto  (47) — FK codigo_producto → mn_propuesta_producto
--    mn_clientes_canales                     (48)
--    mn_recursos_actividades                 (49)
--
--  COSTOS Y PROYECCIÓN (4 tablas):
--    mn_costo_variable       (50) — 1:N
--    mn_costo_fijo           (51) — 1:N
--    mn_inversion_inicial    (52) — 1:N
--    mn_proyeccion_supuestos (53) — 1:1
--
--  LOG (1 tabla, append-only):
--    mn_progreso_modelo                      (54) — 16 filas por modelo
--
--  LOG (1 tabla, append-only):
--    modelo_log_estado                       (55)
--    FK normal → usuario (misma BD)
--
--  SEGURIDAD (sin tablas nuevas):
--    Usa directamente: usuario, cat_rol, rol_ruta_acceso,
--    cat_estado_usuario, usuario_rol, perfil_usuario,
--    auditoria_acceso  (todas ya existentes en db_modeloemp)
-- ============================================================
