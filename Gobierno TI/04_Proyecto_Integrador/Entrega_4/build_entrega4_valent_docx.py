import docx
import os
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

DOCX_OUT = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI\04_Proyecto_Integrador\Entrega_4\GRUPO 4_Entrega4_Proyecto_GobiernoTI.docx"
INDIV_OUT = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI\04_Proyecto_Integrador\Entrega_4\felipe_ricaurte_entrega4.docx"
ASSETS_DIR = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI\04_Proyecto_Integrador\Entrega_4\assets_valent"

doc = docx.Document()

# Configurar márgenes de 1 pulgada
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

add_p("TÍTULO DEL PROYECTO:\nDISEÑO DE UN MODELO DE GOBIERNO Y GESTIÓN DE TECNOLOGÍAS DE LA INFORMACIÓN PARA LA FLORÍCOLA VALENT ROSES BAJO ESTÁNDARES COBIT 2019 E ISO/IEC 38500", bold=True, size=11, space_after=20)
add_p("ENTREGA 4: ARQUITECTURA EMPRESARIAL E INSTRUMENTOS DE GESTIÓN Y ORGANIZACIONAL (FRECUENTE 2)", bold=True, size=12, space_after=26)

add_p("INTEGRANTES (GRUPO 4):\n• Angel Stalin Aucancela Tamay\n• Felipe Renato Ricaurte Solis\n• Guido Fernando Rea Valverde", bold=True, size=11, space_after=24, line_spacing=1.3)
add_p("DOCENTE:\nIng. Enrique Villalta, MSc.", bold=False, size=11, space_after=22)
add_p("ASIGNATURA: Gobierno de Tecnologías TIC\nCARRERA: Software – Séptimo Semestre (Paralelo “A”)", bold=False, size=10, space_after=26)
add_p("Ambato – Ecuador\nNoviembre, 2026", bold=False, size=11, space_after=10)

# Salto de página
p_br = doc.add_paragraph()
p_br.add_run().add_break(WD_BREAK.PAGE)

# ==============================================================================
# 2. ÍNDICE GENERAL DEL PROYECTO
# ==============================================================================
add_p("ÍNDICE GENERAL", bold=True, size=13, space_after=12)
add_p("10. Arquitectura Empresarial de la Florícola Valent Roses ................................................................ 2", bold=False, size=10.5, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=3)
add_p("    10.1 Arquitectura de la Información y Gobernanza del Dato Fitosanitario ........................................ 2", bold=False, size=10, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=3)
add_p("    10.2 Arquitectura de los Sistemas de Información (Portafolio de Aplicaciones) ................................ 4", bold=False, size=10, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=3)
add_p("    10.3 Arquitectura Tecnológica e Infraestructura de Finca .............................................................. 6", bold=False, size=10, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=3)
add_p("11. Instrumentos de Gestión del Departamento de TI .................................................................... 8", bold=False, size=10.5, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=3)
add_p("    11.1 Modelos de Asignación de Costos de TI en la Operación Florícola ............................................. 8", bold=False, size=10, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=3)
add_p("    11.2 Acuerdos de Nivel de Servicio (SLA) para Sistemas Operativos y de Campo ............................... 10", bold=False, size=10, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=3)
add_p("    11.3 Indicadores Clave de Desempeño (KPIs) y Tablero de Control de TI ...................................... 12", bold=False, size=10, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=3)
add_p("12. Conclusiones y Síntesis Arquitectónica ............................................................................................ 13", bold=False, size=10.5, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=3)
add_p("Referencias Bibliográficas (Normas APA 7ma Edición) ................................................................... 14", bold=False, size=10.5, align=WD_ALIGN_PARAGRAPH.LEFT, space_after=14)

p_sep = doc.add_paragraph()
p_sep.paragraph_format.space_after = Pt(12)

# ==============================================================================
# 10. ARQUITECTURA EMPRESARIAL
# ==============================================================================
add_h1("10. ARQUITECTURA EMPRESARIAL DE LA FLORÍCOLA VALENT ROSES")

add_body(
    "La Arquitectura Empresarial (AE) representa el mapa maestro conceptual, organizativo y tecnológico que permite alinear "
    "las capacidades operativas y estratégicas de las Tecnologías de la Información con la misión y metas de negocio de la organización. "
    "Conforme establece el estándar internacional TOGAF (The Open Group, 2022), estructurar la arquitectura empresarial demanda descomponer "
    "la complejidad institucional en dominios claramente definidos pero estrechamente integrados: Arquitectura de Negocio, Arquitectura de la Información, "
    "Arquitectura de Sistemas de Información y Arquitectura Tecnológica."
)
add_body(
    "En el caso de <b>Valent Roses</b>, empresa ecuatoriana dedicada a la producción y exportación de rosas de alta calidad, la arquitectura "
    "empresarial adquiere una relevancia crítica no sólo administrativa sino directamente vinculada a la sanidad del producto exportable. "
    "El ciclo operativo de la florícola se divide en fases rigurosas: cultivo intensivo en invernaderos divididos estructuralmente en bloques, "
    "naves, camas y cuadros; corte diario y monitoreo fitosanitario permanente; clasificación y embalaje en salas de postcosecha con cuartos fríos; "
    "y logística de exportación internacional sujeta a inspección fitosanitaria y certificación por parte de Agrocalidad y autorización tributaria del SRI. "
    "Cualquier plaga o enfermedad (como ácaros, trips, velloso u oídio) que no se detecte y controle a tiempo en una cama específica provoca la pérdida "
    "del tallo o el rechazo de cajas completas en puertos aéreos de destino, impactando severamente en la rentabilidad de la compañía."
)

# ------------------------------------------------------------------------------
# 10.1 Arquitectura de la Información
# ------------------------------------------------------------------------------
add_h2("10.1 Arquitectura de la Información y Gobernanza del Dato Fitosanitario")

add_body(
    "La Arquitectura de la Información en Valent Roses define qué datos se originan, cómo se capturan, dónde se almacenan, quién es responsable "
    "de su integridad y de qué forma se transforman en decisiones de manejo fitosanitario y comercial. Siguiendo las directrices de gobernanza de datos "
    "de Bliznak et al. (2024) y Bernardo et al. (2024), la información agrícola debe tratarse como un activo estratégico gobernado con catálogos maestros "
    "y validación en el punto de captura, eliminando los silos de información que Laudon y Laudon (2024) identifican como el principal origen de "
    "incoherencias operativas."
)

# Insertar Figura 3
fig3_path = os.path.join(ASSETS_DIR, "figura3_arquitectura_informacion_valent.png")
if os.path.exists(fig3_path):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(6)
    p_img.paragraph_format.space_after = Pt(2)
    run_img = p_img.add_run()
    run_img.add_picture(fig3_path, width=Inches(6.2))
add_caption("Figura 3. Arquitectura de la Información y Ciclo del Dato en Valent Roses. Fuente: Elaboración propia.")

add_body(
    "El flujo de información se organiza en tres capas coordinadas:"
)
add_body(
    "1. Capa de Ingesta en Campo (Offline/Online): Tradicionalmente, el monitoreo se realizaba en hojas de papel y se transcribía manualmente a planillas Excel "
    "al final del día, acarreando desfases de 24 horas y errores humanos. Con la implementación del sistema propio de monitoreo fitosanitario, los técnicos recorren "
    "los invernaderos con una aplicación móvil Android nativa diseñada con arquitectura 'Offline-First' que almacena los registros localmente en SQLite. "
    "Al detectar señal de red Wi-Fi o datos móviles 4G, la aplicación sincroniza la cola de registros de manera asíncrona hacia el servidor central."
)
add_body(
    "2. Capa de Validación y Almacenamiento Central SQL Server: Una API REST desarrollada en .NET 8 con el micro-ORM Dapper valida los tokens de seguridad JWT, "
    "comprueba que los códigos de cama, variedad y tipo de plaga coincidan con los catálogos oficiales de la finca y consolida la información en Microsoft SQL Server. "
    "El catálogo maestro unifica la nomenclatura técnica para toda la finca, evitando duplicidades entre los departamentos de producción, compras y postcosecha."
)
add_body(
    "3. Capa de Explotación, Analítica y Cumplimiento Normativo: Los datos consolidados alimentan el portal web en Angular con componentes PrimeNG, generando "
    "mapas de calor interactivos por bloque y cama, gráficos de incidencia y reportes inmediatos para la toma de decisiones fitosanitarias (aplicación dirigida "
    "de agroquímicos o cuarentena). Asimismo, nutre las planillas de inspección exigidas por Agrocalidad para la emisión del certificado fitosanitario de exportación."
)

# Tabla 3: Matriz de Dominios de Datos
add_body("La Tabla 3 formaliza los dominios de datos, su ciclo de vida y los dueños responsables del dato (Data Owners) en Valent Roses:")

t3 = doc.add_table(rows=7, cols=4)
t3.style = 'Table Grid'
t3.alignment = WD_TABLE_ALIGNMENT.CENTER

t3_headers = ["Dominio de Datos", "Dónde se Origina (Punto de Captura)", "Almacenamiento y Repositorio", "Responsable / Dueño del Dato (Data Owner)"]
t3_rows = [
    ["Estructura Física de Finca", "Jefatura de Producción / Agronomía", "SQL Server (Catálogo Maestro Finca)", "Jefe de Producción"],
    ["Monitoreo Fitosanitario y Plagas", "App Android Móvil (Invernaderos)", "Base Local SQLite → SQL Server", "Responsable Fitosanitario"],
    ["Cosecha y Postcosecha", "Salas de Clasificación y Empaque", "Sistema Postcosecha / Hojas de Control", "Jefe de Postcosecha"],
    ["Catálogo de Variedades y Tallos", "Dirección Agronómica", "SQL Server / ERP Administrativo", "Jefe de Cultivo"],
    ["Ventas, Clientes y Despachos", "Área Comercial de Exportación", "Módulo Comercial ERP / Documentos Embarque", "Gerencia Comercial"],
    ["Facturación y Comprobantes SRI", "Administración y Contabilidad", "ERP Contable + Servicios SRI Web", "Contador General"]
]

for c_i, h in enumerate(t3_headers):
    cell = t3.rows[0].cells[c_i]
    set_cell_background(cell, '059669')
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
    bg_color = 'ECFDF5' if r_i % 2 == 0 else 'FFFFFF'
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
t3.columns[1].width = Inches(1.6)
t3.columns[2].width = Inches(1.8)
t3.columns[3].width = Inches(1.6)

add_caption("Tabla 3. Matriz de Dominios de Datos, Repositorios y Gobernanza de Responsables en Valent Roses. Fuente: Elaboración propia.")

# ------------------------------------------------------------------------------
# 10.2 Arquitectura de Sistemas de Información
# ------------------------------------------------------------------------------
add_h2("10.2 Arquitectura de los Sistemas de Información (Portafolio de Aplicaciones)")

add_body(
    "La Arquitectura de Sistemas de Información define el catálogo ordenado de aplicaciones de software, su funcionalidad de soporte "
    "a los procesos operativos y la interoperabilidad mediante la cual intercambian servicios y transacciones (Syamfithriani et al., 2024). "
    "En Valent Roses conviven dos ecosistemas tecnológicos complementarios: un sistema propio desarrollado a medida para el control fitosanitario "
    "y un software de gestión empaquetado para el ámbito administrativo-financiero."
)

# Insertar Figura 4
fig4_path = os.path.join(ASSETS_DIR, "figura4_arquitectura_sistemas_valent.png")
if os.path.exists(fig4_path):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(6)
    p_img.paragraph_format.space_after = Pt(2)
    run_img = p_img.add_run()
    run_img.add_picture(fig4_path, width=Inches(6.2))
add_caption("Figura 4. Mapa Integrado de Sistemas de Información y Relaciones en Valent Roses. Fuente: Elaboración propia.")

add_body(
    "El portafolio de sistemas y su articulación funcional comprende:"
)
add_body(
    "• Sistema Propio de Monitoreo Fitosanitario: Desarrollado bajo una arquitectura desacoplada en tres niveles. "
    "El cliente móvil Android (Kotlin) permite a los monitoreadores capturar datos en campo; el portal web (Angular + PrimeNG) ofrece a los supervisores "
    "y gerentes cuadros de mando con filtros por nave y fecha; y el backend API REST (.NET 8 con Dapper) centraliza las reglas de validación, "
    "seguridad de usuarios mediante roles y conexión optimizada a la base de datos Microsoft SQL Server."
)
add_body(
    "• Sistema ERP Administrativo-Financiero: Software empaquetado que gestiona compras de insumos (químicos, fertilizantes, cajas de cartón, material de capuchón), "
    "inventario de insumos, control de cuentas por cobrar/pagar y nómina de los más de 120 trabajadores de campo y postcosecha."
)
add_body(
    "• Módulo de Cosecha, Postcosecha y Etiquetado: Gestiona la recepción de tallos cortados, clasificación por longitud (de 40 a 100 cm), armado de 'bonches' "
    "y generación de etiquetas de exportación con códigos de barras compatibles con las agencias de carga aéreas."
)
add_body(
    "• Interfaz de Servicios Externos: Conexión mediante servicios web seguros hacia el SRI para autorización de facturas electrónicas de exportación "
    "y generación de la documentación requerida para inspecciones de Agrocalidad."
)

# Tabla 4: Portafolio de Sistemas
t4 = doc.add_table(rows=6, cols=5)
t4.style = 'Table Grid'
t4.alignment = WD_TABLE_ALIGNMENT.CENTER

t4_headers = ["Sistema / Aplicación", "Tipo de Desarrollo", "Procesos Soportados", "Criticidad Operativa", "Mecanismo de Integración"]
t4_rows = [
    ["Sistema Monitoreo Fitosanitario", "Desarrollo propio (.NET/Angular/Android)", "Detección de plagas, mapas de calor y alerta agronómica", "Misión Crítica (Tier 1)", "API REST .NET + Base SQL Server"],
    ["App Móvil de Campo", "Nativa Android (Kotlin / SQLite)", "Captura en invernadero con soporte desconectado", "Misión Crítica (Tier 1)", "JSON HTTPS asíncrono hacia API"],
    ["ERP Administrativo-Contable", "Software empaquetado comercial", "Compras, inventario insumos, costos y contabilidad", "Alta (Tier 2)", "Base de datos LAN / Reportes"],
    ["Sistema de Postcosecha", "Módulo especializado / Etiquetado", "Clasificación de tallos, empaque y etiquetas exportación", "Misión Crítica (Tier 1)", "Impresión térmica / Exportación datos"],
    ["Servicios Externos (SRI / Agrocalidad)", "WebServices gubernamentales", "Facturación electrónica y certificados fitosanitarios", "Alta (Tier 2)", "SOAP / HTTPS REST seguro"]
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

t4.columns[0].width = Inches(1.4)
t4.columns[1].width = Inches(1.4)
t4.columns[2].width = Inches(1.6)
t4.columns[3].width = Inches(1.1)
t4.columns[4].width = Inches(1.0)

add_caption("Tabla 4. Portafolio de Sistemas de Información, Procesos y Niveles de Criticidad en Valent Roses. Fuente: Elaboración propia.")

# ------------------------------------------------------------------------------
# 10.3 Arquitectura Tecnológica
# ------------------------------------------------------------------------------
add_h2("10.3 Arquitectura Tecnológica e Infraestructura de Finca")

add_body(
    "La Arquitectura Tecnológica comprende los componentes físicos y lógicos de conectividad, cómputo y seguridad perimetral. "
    "En una empresa florícola, la infraestructura enfrenta desafíos particulares: extensiones de varias hectáreas con invernaderos "
    "metálicos y cubiertas plásticas que atenúan severamente la propagación de ondas electromagnéticas, ambientes de alta humedad relativa "
    "y polvo agrícola, así como fluctuaciones en la red eléctrica rural (Pascoe et al., 2024; ISO, 2022)."
)

# Insertar Figura 5
fig5_path = os.path.join(ASSETS_DIR, "figura5_arquitectura_tecnologica_valent.png")
if os.path.exists(fig5_path):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(6)
    p_img.paragraph_format.space_after = Pt(2)
    run_img = p_img.add_run()
    run_img.add_picture(fig5_path, width=Inches(6.2))
add_caption("Figura 5. Topología de Infraestructura Tecnológica, Red Perimetral y Seguridad en Valent Roses. Fuente: Elaboración propia.")

add_body(
    "La topología se implementa mediante tres zonas de seguridad estrictamente segregadas:"
)
add_body(
    "1. Zona Desmilitarizada (DMZ): Contiene el servidor web Windows Server con Internet Information Services (IIS). "
    "Este equipo publica la API REST (.NET 8) y el portal web en Angular bajo el dominio monitoreoapi.valentroses.com exclusivamente "
    "a través del puerto HTTPS 443 con certificado SSL válido. El servidor está aislado del resto de la red corporativa mediante reglas de firewall."
)
add_body(
    "2. Red Interna LAN (Oficinas y Datacenter de Finca): Aloja el Servidor de Base de Datos Microsoft SQL Server (puerto 1433 no visible desde internet), "
    "el servidor de aplicaciones del ERP, el sistema de almacenamiento en red (NAS) para copias de seguridad diarias automatizadas y las computadoras "
    "e impresoras térmicas de etiquetas en postcosecha. Toda la zona está protegida por un sistema de energía ininterrumpida (UPS) de 6 kVA con autonomía "
    "de hasta 60 minutos para mitigar cortes de fluido eléctrico rural."
)
add_body(
    "3. Zona de Campo (Invernaderos y Bloques Productivos): Puntos de acceso inalámbricos exteriores (Outdoor APs) de alta ganancia instalados en postes "
    "estratégicos y conectividad de respaldo 4G LTE. Los técnicos emplean tablets Android de uso rudo para registrar la información en las camas de cultivo."
)

# ==============================================================================
# 11. INSTRUMENTOS DE GESTIÓN DEL DEPARTAMENTO DE TI
# ==============================================================================
add_h1("11. INSTRUMENTOS DE GESTIÓN DEL DEPARTAMENTO DE TI")

add_body(
    "Para garantizar que la inversión en tecnología genere valor sostenible y medible para la florícola, se formalizan instrumentos de gestión "
    "basados en las mejores prácticas de COBIT 2019 (ISACA, 2018) e ITIL 4 (AXELOS, 2019), abarcando la dimensión financiera (costeo de servicios), "
    "operativa (acuerdos SLA) y de rendimiento estratégico (indicadores KPI)."
)

# ------------------------------------------------------------------------------
# 11.1 Modelos de Asignación de Costos
# ------------------------------------------------------------------------------
add_h2("11.1 Modelos de Asignación de Costos de TI en la Operación Florícola")

add_body(
    "La asignación transparente de costos informáticos permite imputar el gasto tecnológico a las áreas beneficiarias en lugar de diluirlo "
    "como un costo general indirecto (Pérez, 2025). En Valent Roses, se implementa un modelo de Costeo Basado en Actividades (ABC) adaptado "
    "a la realidad de campo, permitiendo a la Gerencia calcular el costo tecnológico real por cada tallo de rosa exportado."
)

# Tabla 5: Costos
t5 = doc.add_table(rows=6, cols=5)
t5.style = 'Table Grid'
t5.alignment = WD_TABLE_ALIGNMENT.CENTER

t5_headers = ["Centro de Servicio TI", "Componentes de Costo Incluidos", "Inductor de Costo (Cost Driver)", "Tarifa Mensual Imputada", "Área Usuaria Asignada"]
t5_rows = [
    ["Servicio de Monitoreo de Campo", "Tablet Android, licencia app, servidor API y soporte", "Número de hectáreas / bloques monitoreados", "$45,00 por bloque / mes", "Jefatura de Sanidad Vegetal"],
    ["Estaciones de Postcosecha", "PC industrial, impresora térmica, red cableada y software", "Número de líneas de clasificación y empaque", "$60,00 por estación / mes", "Jefatura de Postcosecha"],
    ["Servidor Central y Base SQL", "Servidor físico, licencias SQL Server, hosting IIS y backup", "Volumen de registros transaccionales activos", "$180,00 cuota fija mensual", "Administración Central TI"],
    ["Conectividad y Wi-Fi de Campo", "Puntos de acceso outdoor, switches PoE, antenas y fibra", "Área de cobertura en hectáreas de invernadero", "$35,00 por hectárea / mes", "Dirección de Producción"],
    ["Facturación y Despacho Aéreo", "Servicios web SRI, firma electrónica y módulos aduaneros", "Volumen de cajas de rosas exportadas", "$0,08 por caja exportada", "Área de Exportación / Finanzas"]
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

add_caption("Tabla 5. Modelo de Asignación de Costos de TI por Servicio e Inductores en Valent Roses. Fuente: Elaboración propia basada en Pérez (2025).")

# ------------------------------------------------------------------------------
# 11.2 Acuerdos de Nivel de Servicio (SLA)
# ------------------------------------------------------------------------------
add_h2("11.2 Acuerdos de Nivel de Servicio (SLA) para Sistemas Operativos y de Campo")

add_body(
    "Los Acuerdos de Nivel de Servicio (SLA) establecen el estándar formal de disponibilidad y tiempo de respuesta técnica que el área de TI "
    "garantiza a las áreas operativas de la florícola (AXELOS, 2019). Durante los periodos de 'temporada alta' (como San Valentín en enero-febrero "
    "o Día de la Madre en abril-mayo), los despachos se triplican, por lo que una falla en los sistemas de etiquetado o monitoreo de campo detiene "
    "el despacho hacia los aviones de carga, provocando pérdidas de miles de dólares."
)

# Tabla 6: SLAs
t6 = doc.add_table(rows=5, cols=5)
t6.style = 'Table Grid'
t6.alignment = WD_TABLE_ALIGNMENT.CENTER

t6_headers = ["Servicio Tecnológico", "Disponibilidad Comprometida", "Nivel de Severidad", "Tiempo Máximo de Respuesta", "Tiempo Máximo de Solución (RTO)"]
t6_rows = [
    ["API y Portal de Monitoreo", "99.80% (Lunes a Sábado 06:00 a 19:00)", "Crítica (Severidad 1 - Detención de monitoreo)", "Menor a 15 minutos", "Menor a 45 minutos"],
    ["Sistema de Postcosecha y Etiquetas", "99.90% (Temporadas 24/7 / Regular diario)", "Crítica (Severidad 1 - Empaque paralizado)", "Menor a 10 minutos", "Menor a 30 minutos"],
    ["Servidor SQL Server y Base Central", "99.85% (Operación continua 24/7)", "Crítica (Severidad 1 - Caída de base central)", "Menor a 15 minutos", "Menor a 60 minutos"],
    ["Red Wi-Fi y Conectividad de Campo", "98.50% (Soporta trabajo offline temporal)", "Media (Severidad 2 - Fallo de antena local)", "Menor a 45 minutos", "Menor a 3 horas"]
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

add_caption("Tabla 6. Matriz de Acuerdos de Nivel de Servicio (SLA) para la Operación de Valent Roses. Fuente: Elaboración propia.")

# ------------------------------------------------------------------------------
# 11.3 Indicadores Clave de Desempeño (KPIs)
# ------------------------------------------------------------------------------
add_h2("11.3 Indicadores Clave de Desempeño (KPIs) y Tablero de Control de TI")

add_body(
    "Siguiendo los lineamientos de COBIT 2019 (ISACA, 2018), el desempeño del área tecnológica se evalúa mediante un Cuadro de Mando Integral "
    "de TI articulado en cuatro perspectivas estratégicas que miden el impacto del sistema en la calidad de la rosa y la eficiencia financiera:"
)

# Tabla 7: KPIs
t7 = doc.add_table(rows=7, cols=5)
t7.style = 'Table Grid'
t7.alignment = WD_TABLE_ALIGNMENT.CENTER

t7_headers = ["Perspectiva CMI", "Objetivo Estratégico", "Indicador Clave (KPI)", "Meta Mensual / Operativa", "Fórmula de Medición"]
t7_rows = [
    ["Financiera", "Optimizar gasto en agroquímicos", "Ahorro por fumigación focalizada", "≥ 12% de reducción de químicos", "Gasto Histórico Químicos - Gasto Actual Focalizado"],
    ["Financiera", "Cero pérdidas por reclamos", "Porcentaje de merma por plagas", "Menor al 0.5% de tallos", "(Tallos Rechazados por Plaga / Total Tallos) * 100"],
    ["Clientes / Calidad", "Garantizar calidad de exportación", "Tasa de aprobación Agrocalidad", "100% de lotes inspeccionados", "(Lotes Aprobados sin Objeción / Total Lotes) * 100"],
    ["Procesos Internos", "Oportunidad del dato en campo", "Tiempo detección-aplicación", "Menor a 4 horas hábiles", "Hora de Orden de Fumigación - Hora de Registro App"],
    ["Procesos Internos", "Cobertura de muestreo semanal", "Porcentaje de camas monitoreadas", "≥ 98% de camas de finca", "(Camas Monitoreadas en Semana / Total Camas) * 100"],
    ["Tecnología / TI", "Disponibilidad de infraestructura", "Disponibilidad del Servidor API/BD", "≥ 99.80% mensual", "(Horas Activas - Horas Caída) / Horas Activas"]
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
t7.columns[3].width = Inches(1.2)
t7.columns[4].width = Inches(1.4)

add_caption("Tabla 7. Tablero de Indicadores Clave de Desempeño (KPIs) para TI en Valent Roses. Fuente: Elaboración propia.")

# ==============================================================================
# 12. CONCLUSIONES
# ==============================================================================
add_h1("12. CONCLUSIONES Y SÍNTESIS ARQUITECTÓNICA")

add_body(
    "1. La aplicación de los principios de Arquitectura Empresarial (TOGAF) en Valent Roses demuestra que el gobierno de TI "
    "es un habilitador determinante de la competitividad agrícola, transformando la toma de decisiones fitosanitarias de un modelo "
    "empírico tardío a un esquema analítico preventivo en tiempo real sustentado en datos de campo precisos."
)
add_body(
    "2. El diseño de la arquitectura de sistemas y tecnología combinando capacidades 'Offline-First' en dispositivos móviles con una "
    "API centralizada en .NET 8 y base de datos SQL Server segregada en DMZ/LAN resuelve la brecha de conectividad rural, garantizando "
    "resiliencia operativa y protección de los activos de información."
)
add_body(
    "3. La formulación de instrumentos de gestión como el costeo por actividad (ABC), los acuerdos de nivel de servicio (SLA) para temporadas "
    "críticas y el cuadro de mando de KPIs alineado con COBIT 2019 aseguran que el departamento de TI justifique su inversión mediante la reducción "
    "directa de mermas y el aseguramiento de certificaciones internacionales de exportación."
)

# ==============================================================================
# REFERENCIAS BIBLIOGRÁFICAS
# ==============================================================================
add_h1("REFERENCIAS BIBLIOGRÁFICAS (NORMAS APA 7MA EDICIÓN)")

bibs = [
    "AXELOS. (2019). ITIL Foundation: ITIL 4 Edition. TSO (The Stationery Office).",
    "Bernardo, B. M. V., São Mamede, H., Barroso, J. M. P., & Santos, V. M. P. D. (2024). Data governance & quality management—Innovation and breakthroughs across different fields. Journal of Innovation & Knowledge, 9(4), Artículo 100598. https://doi.org/10.1016/j.jik.2024.100598",
    "Bliznak, K., Munk, M., & Pilkova, A. (2024). A systematic review of recent literature on data governance (2017–2023). IEEE Access, 12, 149875–149888. https://doi.org/10.1109/ACCESS.2024.3476373",
    "Brée, T., & Karger, E. (2022). Challenges in enterprise architecture management: Overview and future research. Journal of Governance and Regulation, 11(2), 355–367. https://doi.org/10.22495/jgrv11i2siart15",
    "DAMA International. (2017). DAMA-DMBOK: Data management body of knowledge (2.ª ed.). Technics Publications.",
    "Falagán, M. (2020). Arquitectura empresarial y alineación estratégica de TI. Editorial Universitaria.",
    "Henderson, J. C., & Venkatraman, N. (1993). Strategic alignment: Leveraging information technology for transforming organizations. IBM Systems Journal, 32(1), 472–484. https://doi.org/10.1147/sj.382.0472",
    "Information Systems Audit and Control Association [ISACA]. (2018). COBIT 2019 framework: Governance and management objectives. ISACA.",
    "International Organization for Standardization [ISO]. (2015). Information technology — Governance of IT for the organization (ISO/IEC Standard No. 38500:2015).",
    "International Organization for Standardization [ISO]. (2022). Information security, cybersecurity and privacy protection — Information security management systems — Requirements (ISO/IEC Standard No. 27001:2022).",
    "Khairina, D. M., Purwanto, P., & Nugraheni, D. M. K. (2024). Systematic literature review on evaluation models and methods in enterprise architecture research. Bulletin of Electrical Engineering and Informatics, 13(4), 2851–2864. https://doi.org/10.11591/eei.v13i4.6943",
    "Laudon, K. C., & Laudon, J. P. (2024). Management information systems: Managing the digital firm (17.ª ed., global edition). Pearson.",
    "Limia, M., & López, X. (2024). Arquitectura de la información. Universidade de Santiago de Compostela. https://elibro.net/es/ereader/uniandesecuador/276412",
    "Martínez-Echevarría y García de Dueñas, A., González Sánchez, S., & Bethencourt Rodríguez, G. (2025). Gobierno corporativo y sostenibilidad: retos y oportunidades. Tirant lo Blanch. https://elibro.net/es/ereader/uniandesecuador/285436",
    "Pascoe, C., Quinn, S., & Scarfone, K. (2024). The NIST Cybersecurity Framework (CSF) 2.0 (NIST CSWP 29). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.CSWP.29",
    "Pérez, D. (2025). Domina la gestión de tu negocio (1.ª ed.). Editorial Tébar Flores / e-Libro. https://elibro.net/es/ereader/uniandesecuador/281332",
    "Rodríguez Bouza, B. (2024). Estrategia 360: qué diferencia a las empresas que triunfan de las que fracasan. Marcombo. https://elibro.net/es/ereader/uniandesecuador/281738",
    "Syamfithriani, T. S., Wibisono, Y., Munir, M., Wibowo, L. A., & Rahayu, A. (2024). Systematic literature review: The role of enterprise architecture in digital transformation in the era of the fourth industrial revolution. En Proceedings of the 8th Global Conference on Business, Management, and Entrepreneurship (pp. 418–425). Atlantis Press. https://doi.org/10.2991/978-94-6463-443-3_55",
    "The Open Group. (2022). The TOGAF® standard, 10th edition: Architecture development method (ADM). Van Haren Publishing."
]

for b in bibs:
    add_bib(b)

# Guardar documentos
doc.save(DOCX_OUT)
doc.save(INDIV_OUT)
print("DOCX successfully generated for Valent Roses:", DOCX_OUT)
