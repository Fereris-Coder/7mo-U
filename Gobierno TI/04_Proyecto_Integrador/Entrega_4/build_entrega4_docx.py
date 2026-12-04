import docx
import os
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

DOCX_OUT = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI\04_Proyecto_Integrador\Entrega_4\GRUPO 4_Entrega4_Proyecto_GobiernoTI.docx"
ASSETS_DIR = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI\04_Proyecto_Integrador\Entrega_4\assets"

doc = docx.Document()

# Configuración de márgenes estándar (1 pulgada = 2.54 cm)
for s in doc.sections:
    s.top_margin = Inches(1)
    s.bottom_margin = Inches(1)
    s.left_margin = Inches(1)
    s.right_margin = Inches(1)

# Estilo base Normal
style_normal = doc.styles['Normal']
style_normal.font.name = 'Times New Roman'
style_normal.font.size = Pt(12)
style_normal.font.color.rgb = RGBColor(15, 23, 42)

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tcPr.append(shd)

def add_p(text, bold=False, size=11, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=6, space_before=0, line_spacing=1.15):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.line_spacing = line_spacing
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(size)
    run.font.bold = bold
    return p

def add_h1(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(16)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(12)
    run.font.bold = True
    return p

def add_h2(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(11.5)
    run.font.bold = True
    return p

def add_body(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(11)
    return p

def add_caption(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(8)
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(9.5)
    run.font.italic = True
    return p

def add_bib(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.left_indent = Pt(22)
    p.paragraph_format.first_line_indent = Pt(-22)
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = Pt(10)
    return p

# ==============================================================================
# 1. CARÁTULA OFICIAL
# ==============================================================================
add_p("UNIVERSIDAD REGIONAL AUTÓNOMA DE LOS ANDES “UNIANDES”", bold=True, size=16, space_before=10, space_after=4)
add_p("FACULTAD DE SISTEMAS MERCANTILES\nCARRERA DE SOFTWARE (MODALIDAD EN LÍNEA)", bold=False, size=11, space_after=16)
add_p("GOBIERNO DE TECNOLOGÍAS TIC", bold=True, size=12, space_after=16)

add_p("TÍTULO DEL PROYECTO:\nDISEÑO DE UN MODELO DE GOBIERNO Y GESTIÓN DE TECNOLOGÍAS DE LA INFORMACIÓN PARA SUPERMERCADOS LA CANASTA S.A. BAJO ESTÁNDARES COBIT 2019 E ISO/IEC 38500", bold=True, size=11, space_after=20)
add_p("ENTREGA 4: ARQUITECTURA EMPRESARIAL E INSTRUMENTOS DE GESTIÓN Y ORGANIZACIONAL (FRECUENTE 2)", bold=True, size=12, space_after=26)

add_p("INTEGRANTES (GRUPO 4):\n• Angel Stalin Aucancela Tamay\n• Felipe Renato Ricaurte Solis\n• Guido Fernando Rea Valverde", bold=True, size=11, space_after=24, line_spacing=1.3)
add_p("DOCENTE:\nIng. Enrique Villalta, MSc.", bold=False, size=11, space_after=22)
add_p("ASIGNATURA: Gobierno de Tecnologías TIC\nCARRERA: Software – Séptimo Semestre (Paralelo “A”)", bold=False, size=10, space_after=26)
add_p("Ambato – Ecuador\nNoviembre, 2026", bold=False, size=11, space_after=10)

# Salto de página para el contenido
p_br = doc.add_paragraph()
p_br.add_run().add_break(WD_BREAK.PAGE)

# ==============================================================================
# 2. ÍNDICE GENERAL DEL PROYECTO
# ==============================================================================
add_p("ÍNDICE GENERAL", bold=True, size=13, space_after=12)
add_p("10. Arquitectura Empresarial de Supermercados La Canasta S.A. .................................................... 2", bold=False, size=10.5, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=3)
add_p("    10.1 Arquitectura de la Información y Gobernanza de Datos ........................................................ 2", bold=False, size=10, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=3)
add_p("    10.2 Arquitectura de los Sistemas de Información (Portafolio de Aplicaciones) ................................ 4", bold=False, size=10, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=3)
add_p("    10.3 Arquitectura Tecnológica e Infraestructura Híbrida ............................................................. 6", bold=False, size=10, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=3)
add_p("11. Instrumentos de Gestión del Departamento de TI .................................................................... 8", bold=False, size=10.5, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=3)
add_p("    11.1 Modelos de Asignación de Costos de TI ............................................................................ 8", bold=False, size=10, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=3)
add_p("    11.2 Acuerdos de Nivel de Servicio (SLA) y Catálogo de Servicios ................................................. 10", bold=False, size=10, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=3)
add_p("    11.3 Indicadores Clave de Desempeño (KPIs) y Tablero de Control de TI ...................................... 12", bold=False, size=10, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=3)
add_p("Referencias Bibliográficas (Normas APA 7ma Edición) ................................................................... 14", bold=False, size=10.5, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=14)

p_sep = doc.add_paragraph()
p_sep.paragraph_format.space_after = Pt(12)

# ==============================================================================
# 10. ARQUITECTURA EMPRESARIAL
# ==============================================================================
add_h1("10. ARQUITECTURA EMPRESARIAL DE SUPERMERCADOS LA CANASTA S.A.")

add_body(
    "La Arquitectura Empresarial (AE) representa el mapa maestro conceptual, organizativo y tecnológico que permite alinear "
    "las capacidades operativas y estratégicas de las Tecnologías de la Información con la misión y metas de negocio de la organización. "
    "Conforme establece el estándar internacional TOGAF (The Open Group, 2022), estructurar la arquitectura empresarial demanda descomponer "
    "la complejidad institucional en dominios claramente definidos pero estrechamente integrados: Arquitectura de Negocio, Arquitectura de la Información, "
    "Arquitectura de Sistemas de Información y Arquitectura Tecnológica. En el contexto de Supermercados La Canasta S.A., empresa minorista "
    "con 6 sucursales en la provincia de Tungurahua y 185 colaboradores, el diagnóstico organizacional previo (Entregas 1 y 2) evidenció "
    "la existencia de severos 'silos de información', desconexión en tiempo real de los puntos de venta (POS) y ausencia de un catálogo maestro "
    "de datos unificado. La presente entrega formula el diseño integral de las arquitecturas de información, sistemas e infraestructura, "
    "junto con los instrumentos de gestión que garantizan su gobernabilidad operativa y financiera."
)

# ------------------------------------------------------------------------------
# 10.1 Arquitectura de la Información
# ------------------------------------------------------------------------------
add_h2("10.1 Arquitectura de la Información y Gobernanza de Datos")

add_body(
    "La Arquitectura de la Información define la estructura, el ciclo de vida, la calidad, la seguridad y el flujo mediante el cual "
    "los datos se capturan, procesan y transforman en conocimiento accionable para la toma de decisiones directivas y operativas. "
    "Como fundamentan Bliznak et al. (2024) y Bernardo et al. (2024), una gobernanza de datos eficaz exige erradicar la fragmentación mediante "
    "la designación de propietarios del dato (Data Owners), la estandarización de catálogos maestros y el establecimiento de reglas de validación en el origen. "
    "Para superar el rezago actual —donde cada sucursal consolida inventarios al cierre del día mediante planillas Excel no sincronizadas—, "
    "se establece una arquitectura de datos moderna basada en el paradigma Lakehouse y procesamiento transaccional en tiempo real."
)

# Insertar Figura 3
fig3_path = os.path.join(ASSETS_DIR, "figura3_arquitectura_informacion_canasta.png")
if os.path.exists(fig3_path):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(6)
    p_img.paragraph_format.space_after = Pt(2)
    run_img = p_img.add_run()
    run_img.add_picture(fig3_path, width=Inches(6.2))
add_caption("Figura 3. Arquitectura de la Información y Gobernanza de Datos de Supermercados La Canasta S.A. Fuente: Elaboración propia.")

add_body(
    "El modelo se estructura en tres capas funcionales complementadas por un marco transversal de Gobierno y Calidad de Datos:"
)
add_body(
    "1. Capa de Ingesta y Fuentes Operativas: Captura los eventos transaccionales en el instante exacto en que ocurren. Incluye las 28 cajas registradoras POS, "
    "balanzas electrónicas del área de carnes y verduras, lectores de código de barras omnidireccionales, el portal web de proveedores donde se registran "
    "órdenes de despacho, la aplicación móvil de compras y los sistemas biométricos de talento humano. Todo evento genera un mensaje estructurado en formato JSON."
)
add_body(
    "2. Capa de Procesamiento y Almacenamiento Central (Cloud Lakehouse): Los mensajes transaccionales fluyen a través de un bus de eventos con Apache Kafka, "
    "garantizando tolerancia a fallas. Los datos limpios se integran en una base de datos relacional transaccional (Azure SQL / PostgreSQL) respaldada por un "
    "catálogo maestro de datos (Master Data Management - MDM) que unifica el código SKU de productos, precios y clientes. Paralelamente, se almacenan copias "
    "inmutables en Amazon S3 / Azure Blob con cifrado AES-256."
)
add_body(
    "3. Capa de Explotación y Analítica de Negocio: Expone modelos tabulares optimizados para la visualización en Power BI. La Gerencia General, "
    "la Jefatura de Compras y los Administradores de Sucursal acceden a tableros de control con indicadores de margen comercial, rotación de inventarios, "
    "alertas de quiebre de stock y predicción de demanda estacional."
)

# Tabla de Dominios de Datos y Dueños del Dato
add_body("A continuación, la Tabla 3 formaliza la matriz de dominios de datos institucionales, su ciclo de vida y sus responsabilidades de gobernanza:")

t3 = doc.add_table(rows=7, cols=4)
t3.style = 'Table Grid'
t3.alignment = WD_TABLE_ALIGNMENT.CENTER

t3_headers = ["Dominio de Datos", "Origen del Dato", "Almacenamiento y Repositorio", "Propietario / Dueño del Dato (Data Owner)"]
t3_rows = [
    ["Catálogo de Artículos y Precios", "Jefatura de Compras y Categorías", "Base Central ERP (Maestro MDM)", "Jefe Comercial / Compras"],
    ["Ventas y Transacciones POS", "Cajas de Cobro (28 POS en 6 tiendas)", "Base Local SQLite → Azure SQL Central", "Administradores de Sucursal"],
    ["Inventario, Stock y Mermas", "Bodega Central y Bodegas de Sucursal", "Módulo de Inventario ERP Cloud", "Jefe de Logística y Almacén"],
    ["Clientes y Programa 'Club Canasta'", "App Móvil, Portal Web y Cajas", "Módulo CRM y Base de Fidelización", "Jefe de Marketing y Ventas"],
    ["Facturación y Comprobantes SRI", "Servicio API Facturación Electrónica", "Repositorio XML SRI + Azure SQL", "Contador General"],
    ["Talento Humano y Nómina", "Relojes Biométricos y RRHH", "Módulo Nómina ERP + Nube RRHH", "Jefe de Talento Humano"]
]

for c_i, h in enumerate(t3_headers):
    cell = t3.rows[0].cells[c_i]
    set_cell_background(cell, '1E3A8A')
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run(h)
    r.font.name = 'Times New Roman'
    r.font.size = Pt(9)
    r.font.bold = True
    r.font.color.rgb = RGBColor(255, 255, 255)

for r_i, row_data in enumerate(t3_rows):
    row = t3.rows[r_i + 1]
    bg_color = 'F8FAFC' if r_i % 2 == 0 else 'FFFFFF'
    for c_i, val in enumerate(row_data):
        cell = row.cells[c_i]
        set_cell_background(cell, bg_color)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(2.5)
        p.paragraph_format.space_after = Pt(2.5)
        r = p.add_run(val)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(8.5)
        if c_i == 0:
            r.font.bold = True

t3.columns[0].width = Inches(1.5)
t3.columns[1].width = Inches(1.5)
t3.columns[2].width = Inches(1.8)
t3.columns[3].width = Inches(1.7)

add_caption("Tabla 3. Matriz de Dominios de Datos, Repositorios y Gobernanza de Responsables. Fuente: Elaboración propia basada en DAMA-DMBOK y TOGAF.")

# ------------------------------------------------------------------------------
# 10.2 Arquitectura de Sistemas de Información
# ------------------------------------------------------------------------------
add_h2("10.2 Arquitectura de los Sistemas de Información (Portafolio de Aplicaciones)")

add_body(
    "La Arquitectura de Sistemas de Información define el catálogo ordenado de aplicaciones de software, su funcionalidad de soporte "
    "a los procesos operativos y la interoperabilidad mediante la cual intercambian servicios y transacciones (Syamfithriani et al., 2024). "
    "En la situación actual de Supermercados La Canasta S.A., los puntos de venta operaban sobre un software empaquetado antiguo desconectado "
    "de la contabilidad central, lo que obligaba a digitadores a ingresar manualmente facturas de compras y notas de crédito. "
    "La solución arquitectónica propuesta adopta un esquema orientado a servicios (SOA) orquestado por un núcleo ERP Cloud unificado."
)

# Insertar Figura 4
fig4_path = os.path.join(ASSETS_DIR, "figura4_arquitectura_sistemas_canasta.png")
if os.path.exists(fig4_path):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(6)
    p_img.paragraph_format.space_after = Pt(2)
    run_img = p_img.add_run()
    run_img.add_picture(fig4_path, width=Inches(6.2))
add_caption("Figura 4. Mapa Integrado de Sistemas de Información y Flujo de Servicios. Fuente: Elaboración propia.")

add_body(
    "Los sistemas clave que conforman el portafolio arquitectónico y sus mecanismos de integración son los siguientes:"
)
add_body(
    "• Sistema ERP Central (SAP Business One / Odoo Enterprise Cloud): Constituye la columna vertebral transaccional. "
    "Integra en una única base de datos los módulos de Finanzas, Compras, Gestión de Proveedores, Control de Activos Fijos y Contabilidad General. "
    "Permite el costeo automático por sucursal y la consolidación de balances en tiempo real."
)
add_body(
    "• Sistema de Puntos de Venta (POS) Front-Desk: Instalado en las 28 cajas registradoras. Diseñado con capacidad de operación dual "
    "(online/offline): durante la operación regular consulta precios y fidelización vía API REST hacia el servidor central; ante una eventual "
    "caída del enlace de Internet, conmuta de forma transparente a una base de datos local SQLite, almacenando las ventas en una cola transaccional "
    "que se sincroniza automáticamente al restablecerse la conectividad, eliminando por completo la detención del cobro a los clientes."
)
add_body(
    "• Bus de Integración y API Gateway: Componente de middleware que expone endpoints seguros mediante HTTPS TLS 1.3 y autenticación con tokens JWT. "
    "Administra la comunicación bidireccional con entidades externas: autorización de comprobantes electrónicos con el SRI (WebService SOAP/REST), "
    "procesamiento de pagos electrónicos con tarjetas de crédito/débito y pasarelas de pago móvil, e intercambio de órdenes de compra B2B con proveedores clave."
)
add_body(
    "• Plataforma Omnicanal y CRM 'Club La Canasta': Habilita la compra a través de la aplicación móvil nativa y la tienda virtual web, "
    "administrando el saldo de puntos de clientes, promociones dirigidas y notificaciones automáticas vía WhatsApp Business API."
)

# Tabla 4: Portafolio de Sistemas
add_body("La Tabla 4 resume las especificaciones técnicas y el nivel de criticidad operativa de cada sistema del portafolio:")

t4 = doc.add_table(rows=6, cols=5)
t4.style = 'Table Grid'
t4.alignment = WD_TABLE_ALIGNMENT.CENTER

t4_headers = ["Sistema / Aplicación", "Tipo de Software", "Procesos Soportados", "Criticidad Operativa", "Mecanismo de Integración"]
t4_rows = [
    ["ERP Cloud Central", "Empaquetado SaaS", "Contabilidad, Compras, Inventario y Finanzas", "Misión Crítica (Tier 1)", "Base SQL Central / Servicios REST"],
    ["POS Front-Desk Cajas", "Cliente Ligero Híbrido", "Cobro, Facturación, Control de Gaveta", "Misión Crítica (Tier 1)", "API REST + Cola SQLite Offline"],
    ["Facturación Electrónica SRI", "Microservicio API", "Generación XML, Firma y Autorización SRI", "Alta (Tier 1)", "WebServices SOAP / HTTPS REST"],
    ["CRM & E-commerce", "Desarrollo Cloud Web/App", "Ventas en Línea, Puntos y Fidelización", "Media-Alta (Tier 2)", "API Gateway con Tokens JWT"],
    ["Portal B2B Proveedores", "Portal Web Extranet", "Citas de Entrega y Facturación de Compras", "Media (Tier 3)", "Servicios REST hacia ERP"]
]

for c_i, h in enumerate(t4_headers):
    cell = t4.rows[0].cells[c_i]
    set_cell_background(cell, '1E3A8A')
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run(h)
    r.font.name = 'Times New Roman'
    r.font.size = Pt(8.5)
    r.font.bold = True
    r.font.color.rgb = RGBColor(255, 255, 255)

for r_i, row_data in enumerate(t4_rows):
    row = t4.rows[r_i + 1]
    bg_color = 'F8FAFC' if r_i % 2 == 0 else 'FFFFFF'
    for c_i, val in enumerate(row_data):
        cell = row.cells[c_i]
        set_cell_background(cell, bg_color)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(2.5)
        p.paragraph_format.space_after = Pt(2.5)
        r = p.add_run(val)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(8)
        if c_i == 0:
            r.font.bold = True

t4.columns[0].width = Inches(1.3)
t4.columns[1].width = Inches(1.2)
t4.columns[2].width = Inches(1.8)
t4.columns[3].width = Inches(1.1)
t4.columns[4].width = Inches(1.1)

add_caption("Tabla 4. Portafolio de Sistemas de Información, Procesos y Niveles de Criticidad. Fuente: Elaboración propia.")

# ------------------------------------------------------------------------------
# 10.3 Arquitectura Tecnológica
# ------------------------------------------------------------------------------
add_h2("10.3 Arquitectura Tecnológica e Infraestructura Híbrida")

add_body(
    "La Arquitectura Tecnológica comprende los componentes de infraestructura física, virtualizada y de comunicaciones que sustentan "
    "la ejecución confiable y segura de las aplicaciones y el flujo de datos. En concordancia con los marcos de ciberseguridad NIST CSF 2.0 "
    "(Pascoe et al., 2024) y la norma ISO/IEC 27001 (ISO, 2022), la topología tecnológica de Supermercados La Canasta S.A. se diseña bajo un "
    "modelo híbrido distribuido que combina la elasticidad de la nube pública con la resiliencia en el borde (Edge Computing) de cada sucursal."
)

# Insertar Figura 5
fig5_path = os.path.join(ASSETS_DIR, "figura5_arquitectura_tecnologica_canasta.png")
if os.path.exists(fig5_path):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(6)
    p_img.paragraph_format.space_after = Pt(2)
    run_img = p_img.add_run()
    run_img.add_picture(fig5_path, width=Inches(6.2))
add_caption("Figura 5. Topología de Infraestructura Tecnológica, Comunicaciones y Seguridad Perimetral. Fuente: Elaboración propia.")

add_body(
    "La infraestructura se divide estratégicamente en tres entornos operacionales:"
)
add_body(
    "1. Nube Pública de Alta Disponibilidad (AWS / Microsoft Azure): Aloja el clúster de servidores de aplicación del ERP en contenedores Docker/Kubernetes, "
    "protegidos tras un balanceador de carga elástico (ALB) y un Firewall de Aplicaciones Web (WAF) que bloquea ataques de inyección SQL y denegación de servicio (DDoS). "
    "La base de datos relacional opera en configuración Multi-AZ con replicación síncrona, garantizando un tiempo objetivo de recuperación (RTO) inferior a 15 minutos."
)
add_body(
    "2. Centro de Datos Matriz Ambato (On-Premises): Actúa como centro de comando administrativo local. Contiene el controlador de dominio Active Directory "
    "para autenticación centralizada de usuarios, el servidor de monitoreo de red (Zabbix) con sondas hacia cada sucursal, un sistema de almacenamiento NAS "
    "para respaldos locales rápidos y un sistema de respaldo ininterrumpido de energía (UPS) de 10 kVA capaz de soportar hasta 2 horas de corte eléctrico."
)
add_body(
    "3. Red de Área Amplia y Conectividad en 6 Sucursales (SD-WAN): En cada tienda se despliega un firewall UTM (Fortinet FortiGate) que gestiona dos enlaces "
    "de Internet con diferentes proveedores (fibra óptica principal y respaldo 4G LTE) con conmutación automática (failover). La red interna de cada local se segmenta "
    "estrictamente mediante VLANs: VLAN 10 (Puntos de Venta POS - tráfico priorizado con QoS), VLAN 20 (Cámaras de Seguridad CCTV), VLAN 30 (Administración y Bodega) "
    "y VLAN 40 (Wi-Fi de clientes aislada con aislamiento de clientes)."
)

# ==============================================================================
# 11. INSTRUMENTOS DE GESTIÓN DEL DEPARTAMENTO DE TI
# ==============================================================================
add_h1("11. INSTRUMENTOS DE GESTIÓN DEL DEPARTAMENTO DE TI")

add_body(
    "Para que la Dirección de Tecnologías de la Información opere como un socio estratégico del negocio y no como un centro de gastos descontrolado, "
    "requiere instrumentos formales de gestión que transparenten el costo de los servicios informáticos, comprometan niveles de servicio con "
    "las unidades de negocio y monitoricen el rendimiento técnico mediante métricas cuantitativas (Pérez, 2025; ISACA, 2018). "
    "A continuación, se formulan los tres instrumentos cardinales adoptados por la organización."
)

# ------------------------------------------------------------------------------
# 11.1 Modelos de Asignación de Costos
# ------------------------------------------------------------------------------
add_h2("11.1 Modelos de Asignación de Costos de TI")

add_body(
    "La gestión financiera de TI busca determinar con precisión cuánto cuesta entregar cada servicio tecnológico a las distintas áreas "
    "y sucursales de Supermercados La Canasta S.A. Conforme expone Pérez (2025), las empresas que prorratean el gasto de informática como un simple "
    "gasto general terminan generando ineficiencias, sobreutilización de recursos y falta de responsabilidad presupuestaria. "
    "Para resolver esto, se adopta un modelo mixto de Asignación de Costos Basado en Actividades (Activity-Based Costing - ABC) y Costeo por Usuario/Servicio."
)

# Tabla 5: Modelo de Costeo de TI
add_body("La Tabla 5 establece la estructura de costeo, los inductores de asignación (cost drivers) y las tarifas imputadas a cada unidad operativa:")

t5 = doc.add_table(rows=6, cols=5)
t5.style = 'Table Grid'
t5.alignment = WD_TABLE_ALIGNMENT.CENTER

t5_headers = ["Centro de Servicio TI", "Componentes de Costo Incluidos", "Inductor de Costo (Cost Driver)", "Tarifa Mensual Imputada", "Área Usuaria Asignada"]
t5_rows = [
    ["Puesto de Venta POS", "Hardware POS, lector, impresora térmica, red y soporte", "Número de cajas registradoras activas", "$85,00 por caja / mes", "Operaciones / Cada Sucursal"],
    ["Puesto Administrativo", "PC de escritorio, licencia Office 365, acceso ERP y LAN", "Número de empleados de oficina con PC", "$55,00 por usuario / mes", "Administración, Contabilidad, RRHH"],
    ["Servicio ERP Cloud", "Licenciamiento SaaS, cómputo en nube Azure y base SQL", "Número de licencias concurrentes ERP", "$70,00 por usuario / mes", "Comercial, Compras, Bodega"],
    ["Conectividad SD-WAN", "Enlaces de fibra óptica, backup 4G LTE y firewall UTM", "Sucursal física interconectada", "$140,00 por tienda / mes", "Cada una de las 6 Sucursales"],
    ["Facturación SRI", "Certificado digital de firma, timbrado y custodia XML", "Volumen de comprobantes emitidos", "$0,012 por comprobante XML", "Contabilidad / Operaciones"]
]

for c_i, h in enumerate(t5_headers):
    cell = t5.rows[0].cells[c_i]
    set_cell_background(cell, '1E3A8A')
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run(h)
    r.font.name = 'Times New Roman'
    r.font.size = Pt(8.5)
    r.font.bold = True
    r.font.color.rgb = RGBColor(255, 255, 255)

for r_i, row_data in enumerate(t5_rows):
    row = t5.rows[r_i + 1]
    bg_color = 'F8FAFC' if r_i % 2 == 0 else 'FFFFFF'
    for c_i, val in enumerate(row_data):
        cell = row.cells[c_i]
        set_cell_background(cell, bg_color)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(2.5)
        p.paragraph_format.space_after = Pt(2.5)
        r = p.add_run(val)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(8)
        if c_i == 0:
            r.font.bold = True

t5.columns[0].width = Inches(1.3)
t5.columns[1].width = Inches(1.7)
t5.columns[2].width = Inches(1.4)
t5.columns[3].width = Inches(1.1)
t5.columns[4].width = Inches(1.1)

add_caption("Tabla 5. Modelo de Asignación de Costos de TI por Servicio e Inductores. Fuente: Elaboración propia basada en Pérez (2025).")

add_body(
    "Este esquema permite a cada Administrador de Sucursal auditar el gasto tecnológico de su tienda en el estado de resultados mensual, "
    "fomentando el cuidado del equipamiento y justificando la inversión técnica en función directa del volumen de ventas procesado."
)

# ------------------------------------------------------------------------------
# 11.2 Acuerdos de Nivel de Servicio (SLA)
# ------------------------------------------------------------------------------
add_h2("11.2 Acuerdos de Nivel de Servicio (SLA) y Catálogo de Servicios")

add_body(
    "Un Acuerdo de Nivel de Servicio (Service Level Agreement - SLA) es el compromiso contractual interno suscrito entre el Departamento de TI "
    "y las direcciones usuarias para definir formalmente la disponibilidad, los tiempos de atención y la calidad esperada de los servicios informáticos (AXELOS, 2019). "
    "En una cadena de supermercados donde 10 minutos de inactividad en cajas causan el abandono de carritos de compras y pérdidas económicas irreversibles, "
    "los SLAs diferencian de manera rigurosa la atención por nivel de severidad del incidente."
)

# Tabla 6: Matriz de SLA
add_body("La Tabla 6 detalla la matriz de acuerdos de nivel de servicio para los servicios críticos de Supermercados La Canasta S.A.:")

t6 = doc.add_table(rows=5, cols=5)
t6.style = 'Table Grid'
t6.alignment = WD_TABLE_ALIGNMENT.CENTER

t6_headers = ["Servicio de TI", "Disponibilidad Comprometida", "Nivel de Severidad", "Tiempo Máximo de Respuesta", "Tiempo Máximo de Solución (RTO)"]
t6_rows = [
    ["Cobro y Facturación POS", "99.90% (Lunes a Domingo 07:00 a 22:00)", "Crítica (Severidad 1 - Tienda detenida)", "Menor a 10 minutos", "Menor a 45 minutos"],
    ["Servidor ERP Cloud", "99.80% (Horario operativo continuo 24/7)", "Crítica (Severidad 1 - Falla total ERP)", "Menor a 15 minutos", "Menor a 60 minutos"],
    ["Conectividad y Enlaces WAN", "99.70% (Mensual acumulado)", "Alta (Severidad 2 - Caída enlace primario)", "Menor a 15 minutos (Failover aut.)", "Menor a 2 horas (Soporte ISP)"],
    ["Soporte a Estaciones PC", "98.50% (Horario administrativo laborable)", "Media (Severidad 3 - Usuario individual)", "Menor a 1 hora", "Menor a 4 horas laborables"]
]

for c_i, h in enumerate(t6_headers):
    cell = t6.rows[0].cells[c_i]
    set_cell_background(cell, '1E3A8A')
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run(h)
    r.font.name = 'Times New Roman'
    r.font.size = Pt(8.5)
    r.font.bold = True
    r.font.color.rgb = RGBColor(255, 255, 255)

for r_i, row_data in enumerate(t6_rows):
    row = t6.rows[r_i + 1]
    bg_color = 'F8FAFC' if r_i % 2 == 0 else 'FFFFFF'
    for c_i, val in enumerate(row_data):
        cell = row.cells[c_i]
        set_cell_background(cell, bg_color)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(2.5)
        p.paragraph_format.space_after = Pt(2.5)
        r = p.add_run(val)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(8)
        if c_i == 0:
            r.font.bold = True

t6.columns[0].width = Inches(1.3)
t6.columns[1].width = Inches(1.6)
t6.columns[2].width = Inches(1.4)
t6.columns[3].width = Inches(1.1)
t6.columns[4].width = Inches(1.2)

add_caption("Tabla 6. Acuerdos de Nivel de Servicio (SLA) para Sistemas Operativos de La Canasta S.A. Fuente: Elaboración propia basada en ITIL 4.")

# ------------------------------------------------------------------------------
# 11.3 Indicadores Clave de Desempeño (KPIs)
# ------------------------------------------------------------------------------
add_h2("11.3 Indicadores Clave de Desempeño (KPIs) y Tablero de Control de TI")

add_body(
    "Siguiendo los lineamientos del marco COBIT 2019 (ISACA, 2018), el éxito del gobierno tecnológico se mide a través del Cuadro de Mando "
    "Integral de TI (IT Balanced Scorecard), asegurando que los esfuerzos operativos se traduzcan en valor tangible para el negocio minorista. "
    "Se establecen métricas distribuidas en cuatro perspectivas fundamentales:"
)

# Tabla 7: Tablero de KPIs de TI
t7 = doc.add_table(rows=7, cols=5)
t7.style = 'Table Grid'
t7.alignment = WD_TABLE_ALIGNMENT.CENTER

t7_headers = ["Perspectiva CMI", "Objetivo Estratégico", "Indicador Clave (KPI)", "Meta Mensual", "Fórmula de Cálculo"]
t7_rows = [
    ["Financiera", "Optimizar costo de operación TI", "Variación presupuestaria de TI", "± 5% del presupuesto", "(Gasto Real - Gasto Planificado) / Planificado"],
    ["Financiera", "Reducir pérdidas por mermas", "Ahorro por precisión de inventario", "≥ $15.000 / trimestre", "Mermas Históricas - Mermas con ERP Cloud"],
    ["Clientes / Negocio", "Continuidad de servicio en cajas", "Disponibilidad del Sistema POS", "≥ 99.90% mensual", "(Horas Operativas - Horas Caída) / Horas Operativas"],
    ["Clientes / Negocio", "Velocidad de atención al cliente", "Tiempo medio de cobro por cliente", "≤ 45 segundos / transacción", "Tiempo Total en Caja / Número de Clientes Atendidos"],
    ["Procesos Internos", "Resolución oportuna de fallas", "Cumplimiento de SLAs de soporte", "≥ 95% de incidentes", "(Tickets cerrados en SLA / Total tickets) * 100"],
    ["Aprendizaje / TI", "Cultura de ciberseguridad", "Tasa de respuesta a simulacros phishing", "≤ 3% de empleados vulnerables", "(Usuarios que abrieron enlace / Total evaluados) * 100"]
]

for c_i, h in enumerate(t7_headers):
    cell = t7.rows[0].cells[c_i]
    set_cell_background(cell, '1E3A8A')
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run(h)
    r.font.name = 'Times New Roman'
    r.font.size = Pt(8.5)
    r.font.bold = True
    r.font.color.rgb = RGBColor(255, 255, 255)

for r_i, row_data in enumerate(t7_rows):
    row = t7.rows[r_i + 1]
    bg_color = 'F8FAFC' if r_i % 2 == 0 else 'FFFFFF'
    for c_i, val in enumerate(row_data):
        cell = row.cells[c_i]
        set_cell_background(cell, bg_color)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(2.5)
        p.paragraph_format.space_after = Pt(2.5)
        r = p.add_run(val)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(8)
        if c_i == 0:
            r.font.bold = True

t7.columns[0].width = Inches(1.1)
t7.columns[1].width = Inches(1.5)
t7.columns[2].width = Inches(1.4)
t7.columns[3].width = Inches(1.1)
t7.columns[4].width = Inches(1.5)

add_caption("Tabla 7. Tablero de Indicadores Clave de Desempeño (KPIs) para TI. Fuente: Elaboración propia basada en COBIT 2019 y CMI.")

add_body(
    "La revisión de este tablero de indicadores se efectúa de manera mensual en la sesión ordinaria del Comité de Gobierno de TI, "
    "permitiendo al Gerente General, al Director Financiero y al CIO analizar desviaciones y aprobar acciones preventivas inmediatas."
)

# ==============================================================================
# 12. CONCLUSIONES DEL CAPÍTULO ARQUITECTÓNICO
# ==============================================================================
add_h1("12. CONCLUSIONES Y SÍNTESIS ARQUITECTÓNICA")

add_body(
    "1. La formulación de la Arquitectura Empresarial bajo el estándar TOGAF permitió transformar una operación minorista históricamente fragmentada "
    "en un ecosistema digital integrado, donde los datos fluyen en tiempo real desde los puntos de venta hacia el núcleo ERP Cloud sin intermediación manual."
)
add_body(
    "2. La implementación del modelo de operación híbrida (Cloud + Edge Offline) para las 28 cajas registradoras erradica la vulnerabilidad de parálisis comercial "
    "ante cortes de Internet, blindando la continuidad del negocio y asegurando el cumplimiento tributario ante el Servicio de Rentas Internas."
)
add_body(
    "3. La formalización de instrumentos de gestión como el costeo por actividad (ABC), los acuerdos de nivel de servicio (SLA) con metas de 99.90% "
    "y los KPIs alineados con COBIT 2019 consolidan la transición del departamento de TI de un simple taller de reparaciones a un motor estratégico de rentabilidad."
)

# ==============================================================================
# REFERENCIAS BIBLIOGRÁFICAS (APA 7MA EDICIÓN)
# ==============================================================================
add_h1("REFERENCIAS BIBLIOGRÁFICAS (NORMAS APA 7MA EDICIÓN)")

add_bib("AXELOS. (2019). ITIL Foundation: ITIL 4 Edition. TSO (The Stationery Office).")
add_bib("Bernardo, B. M. V., São Mamede, H., Barroso, J. M. P., & Santos, V. M. P. D. (2024). Data governance & quality management—Innovation and breakthroughs across different fields. Journal of Innovation & Knowledge, 9(4), Artículo 100598. https://doi.org/10.1016/j.jik.2024.100598")
add_bib("Bliznak, K., Munk, M., & Pilkova, A. (2024). A systematic review of recent literature on data governance (2017–2023). IEEE Access, 12, 149875–149888. https://doi.org/10.1109/ACCESS.2024.3476373")
add_bib("DAMA International. (2017). DAMA-DMBOK: Data management body of knowledge (2.ª ed.). Technics Publications.")
add_bib("Falagán, M. (2020). Arquitectura empresarial y alineación estratégica de TI. Editorial Universitaria.")
add_bib("Henderson, J. C., & Venkatraman, N. (1993). Strategic alignment: Leveraging information technology for transforming organizations. IBM Systems Journal, 32(1), 472–484. https://doi.org/10.1147/sj.382.0472")
add_bib("Information Systems Audit and Control Association [ISACA]. (2018). COBIT 2019 framework: Governance and management objectives. ISACA.")
add_bib("International Organization for Standardization [ISO]. (2015). Information technology — Governance of IT for the organization (ISO/IEC Standard No. 38500:2015).")
add_bib("International Organization for Standardization [ISO]. (2022). Information security, cybersecurity and privacy protection — Information security management systems — Requirements (ISO/IEC Standard No. 27001:2022).")
add_bib("Khairina, D. M., Purwanto, P., & Nugraheni, D. M. K. (2024). Systematic literature review on evaluation models and methods in enterprise architecture research. Bulletin of Electrical Engineering and Informatics, 13(4), 2851–2864. https://doi.org/10.11591/eei.v13i4.6943")
add_bib("Laudon, K. C., & Laudon, J. P. (2024). Management information systems: Managing the digital firm (17.ª ed., global edition). Pearson.")
add_bib("Limia, M., & López, X. (2024). Arquitectura de la información. Universidade de Santiago de Compostela. https://elibro.net/es/ereader/uniandesecuador/276412")
add_bib("Martínez-Echevarría y García de Dueñas, A., González Sánchez, S., & Bethencourt Rodríguez, G. (2025). Gobierno corporativo y sostenibilidad: retos y oportunidades. Tirant lo Blanch. https://elibro.net/es/ereader/uniandesecuador/285436")
add_bib("Pascoe, C., Quinn, S., & Scarfone, K. (2024). The NIST Cybersecurity Framework (CSF) 2.0 (NIST CSWP 29). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.CSWP.29")
add_bib("Pérez, D. (2025). Domina la gestión de tu negocio (1.ª ed.). Editorial Tébar Flores / e-Libro. https://elibro.net/es/ereader/uniandesecuador/281332")
add_bib("Rodríguez Bouza, B. (2024). Estrategia 360: qué diferencia a las empresas que triunfan de las que fracasan. Marcombo. https://elibro.net/es/ereader/uniandesecuador/281738")
add_bib("Syamfithriani, T. S., Wibisono, Y., Munir, M., Wibowo, L. A., & Rahayu, A. (2024). Systematic literature review: The role of enterprise architecture in digital transformation in the era of the fourth industrial revolution. En Proceedings of the 8th Global Conference on Business, Management, and Entrepreneurship (pp. 418–425). Atlantis Press. https://doi.org/10.2991/978-94-6463-443-3_55")
add_bib("The Open Group. (2022). The TOGAF® standard, 10th edition: Architecture development method (ADM). Van Haren Publishing.")

# Guardar documento
doc.save(DOCX_OUT)
print("DOCX successfully generated:", DOCX_OUT)
