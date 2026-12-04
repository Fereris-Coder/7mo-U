import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls
import win32com.client
import os

docx_path = r"C:\Users\renat\OneDrive\UNI\7mo semestre\documentos cientificos\Tareas\Actividad_04_Semana4_Tema2_ValentRoses_Postcosecha.docx"
pdf_path = r"C:\Users\renat\OneDrive\UNI\7mo semestre\documentos cientificos\Tareas\Actividad_04_Semana4_Tema2_ValentRoses_Postcosecha.pdf"

doc = Document()

# Configuración de página A4 con márgenes de 2.54 cm (1 pulgada, Formato APA 7 estándar)
section = doc.sections[0]
section.page_width = Inches(8.27)
section.page_height = Inches(11.69)
section.top_margin = Inches(1.0)
section.bottom_margin = Inches(1.0)
section.left_margin = Inches(1.0)
section.right_margin = Inches(1.0)

COLOR_BLACK = RGBColor(0, 0, 0)
COLOR_NAVY = RGBColor(11, 37, 69)

def set_cell_background(cell, hex_color):
    tcPr = cell._element.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    tcPr.append(shd)

def add_title(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(13)
    r.bold = True
    r.font.color.rgb = COLOR_NAVY
    return p

def add_subtitle(text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(14)
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(10.5)
    r.font.color.rgb = COLOR_BLACK
    return p

def add_h1(text):
    p = doc.add_paragraph()
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(11.5)
    r.bold = True
    r.font.color.rgb = COLOR_NAVY
    return p

def add_h2(text):
    p = doc.add_paragraph()
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(10.5)
    r.bold = True
    r.font.color.rgb = COLOR_BLACK
    return p

def add_p(text, bold_prefix="", italic=False, space_after=6, align=WD_ALIGN_PARAGRAPH.JUSTIFY):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.font.name = "Times New Roman"
        rb.font.size = Pt(10)
        rb.bold = True
        rb.font.color.rgb = COLOR_BLACK
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(10)
    r.italic = italic
    r.font.color.rgb = COLOR_BLACK
    return p

def add_ref(authors_year, title_italics, source_doi):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.5)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.line_spacing = 1.15
    
    r1 = p.add_run(authors_year + " ")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(9.5)
    r1.font.color.rgb = COLOR_BLACK
    
    r2 = p.add_run(title_italics + " ")
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(9.5)
    r2.italic = True
    r2.font.color.rgb = COLOR_BLACK
    
    r3 = p.add_run(source_doi)
    r3.font.name = "Times New Roman"
    r3.font.size = Pt(9.5)
    r3.font.color.rgb = COLOR_BLACK

# ==========================================
# PORTADA ACADÉMICA LIMPIA (FORMATO APA 7)
# ==========================================
p_inst = doc.add_paragraph()
p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_inst.paragraph_format.space_before = Pt(36)
p_inst.paragraph_format.space_after = Pt(14)
r_inst = p_inst.add_run("UNIVERSIDAD REGIONAL AUTÓNOMA DE LOS ANDES\n“UNIANDES”\n\nFACULTAD DE SISTEMAS MERCANTILES\nCARRERA DE INGENIERÍA DE SOFTWARE")
r_inst.font.name = "Times New Roman"
r_inst.font.size = Pt(12)
r_inst.bold = True
r_inst.font.color.rgb = COLOR_NAVY

p_act = doc.add_paragraph()
p_act.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_act.paragraph_format.space_before = Pt(28)
p_act.paragraph_format.space_after = Pt(10)
r_act = p_act.add_run("ACTIVIDAD 03: PRÁCTICA APLICADA (SEMANA 4)\nREDACCIÓN DE LA INTRODUCCIÓN, FORMULACIÓN DEL PROBLEMA, JUSTIFICACIÓN Y OBJETIVOS")
r_act.font.name = "Times New Roman"
r_act.font.size = Pt(13)
r_act.bold = True
r_act.font.color.rgb = COLOR_NAVY

p_tema = doc.add_paragraph()
p_tema.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_tema.paragraph_format.space_before = Pt(10)
p_tema.paragraph_format.space_after = Pt(40)
r_tema = p_tema.add_run("Proyecto Integrador de Saberes (Tema 2):\nAplicación Móvil Multiplataforma con Arquitectura Cibersegura y Soporte Offline-First para la Trazabilidad de Cosecha, Recepción en Postcosecha y Control Comercial en Valent Roses")
r_tema.font.name = "Times New Roman"
r_tema.font.size = Pt(11)
r_tema.italic = True

p_datos = doc.add_paragraph()
p_datos.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_datos.paragraph_format.space_before = Pt(20)
p_datos.paragraph_format.space_after = Pt(40)
r_datos = p_datos.add_run("INTEGRANTES (GRUPO 4):\nAngel Stalin Aucancela Tamay\nFelipe Renato Ricaurte Solis\nGuido Fernando Rea Valverde\n\nDOCENTE TUTORA:\nPh.D. Susana Alexandra Arias Tapia, Msc.\n\nASIGNATURA:\nConstrucción de Documentos Científicos — Séptimo Semestre")
r_datos.font.name = "Times New Roman"
r_datos.font.size = Pt(10.5)

p_lugar = doc.add_paragraph()
p_lugar.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_lugar.paragraph_format.space_before = Pt(40)
p_lugar.paragraph_format.space_after = Pt(0)
r_lugar = p_lugar.add_run("AMBATO – ECUADOR\nNoviembre, 2026")
r_lugar.font.name = "Times New Roman"
r_lugar.font.size = Pt(10)
r_lugar.bold = True

doc.add_page_break()

# ==========================================
# CUERPO DEL TRABAJO
# ==========================================
add_title("ACTIVIDAD 03: PRÁCTICA APLICADA")
add_subtitle("Redacción de la Introducción, Problema, Justificación y Objetivos del Proyecto Integrador\nTema 2: Trazabilidad de Cosecha, Postcosecha y Control Comercial en Valent Roses (Grupo 4)")

# Tabla limpia recreada
table = doc.add_table(rows=5, cols=2)
table.alignment = WD_TABLE_ALIGNMENT.CENTER
table.autofit = False

metadata = [
    ("Asignatura y Nivel:", "Construcción de Documentos Científicos — Séptimo Semestre Software"),
    ("Docente Tutora:", "Ph.D. Susana Alexandra Arias Tapia, Msc."),
    ("Integrantes (Grupo 4):", "Angel Stalin Aucancela Tamay | Felipe Renato Ricaurte Solis | Guido Fernando Rea Valverde"),
    ("Organización y Entorno:", "Florícola Valent Roses (Tabacundo, Pichincha)"),
    ("Tema de Proyecto (Tema 2):", "Aplicación móvil multiplataforma con arquitectura cibersegura y soporte offline-first para la trazabilidad de recepción en postcosecha, pesaje, clasificación de tallos y control comercial.")
]

for i, (k, v) in enumerate(metadata):
    row = table.rows[i]
    c0, c1 = row.cells[0], row.cells[1]
    c0.width = Inches(2.2)
    c1.width = Inches(4.07)
    set_cell_background(c0, "F2F4F7")
    set_cell_background(c1, "FAFAFA")
    
    p0 = c0.paragraphs[0]
    p0.paragraph_format.space_before = Pt(3)
    p0.paragraph_format.space_after = Pt(3)
    r0 = p0.add_run(k)
    r0.font.name = "Times New Roman"
    r0.font.size = Pt(9)
    r0.bold = True
    r0.font.color.rgb = COLOR_NAVY
    
    p1 = c1.paragraphs[0]
    p1.paragraph_format.space_before = Pt(3)
    p1.paragraph_format.space_after = Pt(3)
    r1 = p1.add_run(v)
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(9)
    r1.font.color.rgb = COLOR_BLACK

doc.add_paragraph().paragraph_format.space_after = Pt(4)

# 1. INTRODUCCIÓN GENERAL (EN EMBUDO)
add_h1("1. Introducción General")
add_p("La floricultura ecuatoriana es una de las actividades agroexportadoras más competitivas del país, demandando estándares rigurosos de conservación, trazabilidad y control de calidad en cada una de las etapas posteriores al corte en invernadero (Mendoza-Ponce et al., 2023). En empresas florícolas como Valent Roses, el valor comercial de la producción se consolida en la fase de postcosecha, donde los tallos cortados en los bloques de cultivo son transportados hacia las salas de recepción para ser clasificados por variedad, longitud y grado de apertura, armar los ramos (bunches), etiquetar las cajas y coordinar los despachos hacia los aeropuertos según las órdenes de clientes internacionales (Bliznak et al., 2024). En este encadenamiento productivo, la sincronización entre el volumen físico de tallos que sale del campo y la disponibilidad comercial registrada en ventas es crítica para evitar descuadres en inventario, ventas fallidas de flor no disponible o pérdidas por degradación biológica en cuartos fríos.")

add_p("No obstante, la gestión operativa de recepción, pesaje, clasificación y empaque se realiza con frecuencia mediante planillas físicas y hojas de cálculo desarticuladas, generando lo que Laudon y Laudon (2024) definen como silos de información desconectados del ERP central. Las demoras en la consolidación manual de la disponibilidad impiden al área comercial responder con agilidad a pedidos de temporada alta (como San Valentín o Día de la Madre) y exponen la integridad de los datos ante errores humanos de conteo o transcripción. Ante esta realidad, las tecnologías móviles con arquitectura offline-first y protocolos de ciberseguridad avanzada posibilitan capturar los datos directamente en el punto de pesaje y recepción sin depender de conectividad constante, garantizando trazabilidad integral desde la cama de cultivo hasta la caja de exportación (Fernández-Pérez et al., 2024; Zhang et al., 2023). El presente trabajo desarrolla la formulación del problema, su justificación y los objetivos medibles para la implementación de esta solución móvil en Valent Roses.")

# 2. FORMULACIÓN DEL PROBLEMA (4 PASOS)
add_h1("2. Formulación del Problema")
add_p("En la florícola Valent Roses, ubicada en Tabacundo, el personal de recepción en postcosecha, los clasificadores de mesa, los operadores de cuarto frío y los ejecutivos de ventas intervienen diariamente en la cadena de custodia de la flor. Los usuarios principales de la aplicación son los supervisores de postcosecha y despachos, quienes requieren registrar el ingreso de tallos por bloque/variedad, validar mermas y notificar al área comercial la disponibilidad real de flor lista para empaque y exportación.", bold_prefix="Paso 1: Contexto de los usuarios y de la aplicación. ")

add_p("Actualmente, los procesos de recepción de flor cortada, pesaje de mallas, control de clasificación por grados y consolidación de inventario en Valent Roses se gestionan mediante boletas de papel y registros manuales en hojas de cálculo que se actualizan de forma tardía. Esta práctica genera una doble brecha: operativa y técnica. La brecha operativa se manifiesta en retrasos de varias horas entre el pesaje real y la visualización de la disponibilidad en ventas, provocando compromisos comerciales sobre flor inexistente o sobreinventario en frío. La brecha técnica consiste en la falta de trazabilidad digital del lote desde el invernadero de origen y la vulnerabilidad de las planillas ante errores de transcripción o modificaciones no autorizadas en ambientes húmedos y con conectividad inalámbrica inestable (Vallejo-Silva & Morales, 2024).", bold_prefix="Paso 2: Identificación de la brecha. ")

add_p("¿De qué manera el desarrollo de una aplicación móvil multiplataforma con soporte offline-first y arquitectura cibersegura optimiza la trazabilidad de recepción, el control de inventario en postcosecha y la gestión comercial en la florícola Valent Roses?", bold_prefix="Paso 3: Pregunta de investigación (en una sola oración). ")

add_p("El problema se encuentra delimitado espacialmente en las instalaciones de postcosecha, cuartos fríos y oficinas comerciales de Valent Roses (Tabacundo), temporalmente en el período académico 2026-2027, funcionalmente en la trazabilidad digital de lotes, pesaje offline y conciliación comercial, y es verificable empíricamente mediante indicadores objetivos como el tiempo de actualización de disponibilidad comercial y la tasa de descuadre entre tallos recibidos y tallos facturados.", bold_prefix="Paso 4: Delimitación y verificabilidad. ")

# 3. JUSTIFICACIÓN DEL TEMA (4 APORTES)
add_h1("3. Justificación del Tema")
add_p("La aplicación móvil dota al equipo de postcosecha y bodega de una interfaz táctil rápida y resistente a fallos de red para registrar el pesaje, grado y armado de cajas al pie del cuarto frío. Esto elimina la transcripción manual de planillas, actualiza en tiempo real el catálogo de flor disponible para el área de ventas y previene pérdidas económicas por tallos no inventariados o reclamos de clientes por inconsistencias en los pedidos.", bold_prefix="Aporte Práctico: ")

add_p("Propone y valida un procedimiento sistemático de conciliación transaccional y registro offline-first para flujos agroindustriales, estructurando el ciclo de vida del lote de exportación (bloque de origen → malla de corte → mesa de clasificación → caja de exportación) e integrando algoritmos de validación criptográfica y sincronización segura con la API central y el ERP de la empresa (Brée & Karger, 2022; Syamfithriani et al., 2024).", bold_prefix="Aporte Metodológico: ")

add_p("Fortalece de manera integral las competencias formativas de los estudiantes de Ingeniería de Software de UNIANDES, permitiéndoles aplicar en un entorno real conocimientos de Desarrollo Móvil, Ciberseguridad (cifrado de datos en reposo y en tránsito bajo ISO/IEC 27001), Gobierno de TI (mitigación de silos de información) y Redacción Científica con rigor metodológico.", bold_prefix="Aporte Formativo: ")

add_p("El proyecto presenta plena viabilidad operativa y técnica al contar con acceso directo a las áreas de cultivo y postcosecha de Valent Roses, soporte de infraestructura tecnológica local (red LAN interna, servidor Windows/IIS y SQL Server) y disponibilidad de los actores operativos para pruebas piloto durante el semestre.", bold_prefix="Viabilidad: ")

# 4. OBJETIVOS DEL PROYECTO
add_h1("4. Objetivos del Proyecto")
add_p("Desarrollar una aplicación móvil multiplataforma con arquitectura cibersegura y sincronización offline-first para automatizar la trazabilidad de recepción en postcosecha, registro de pesaje, control de lotes e inventario y gestión comercial en la florícola Valent Roses, optimizando la toma de decisiones operativas y reduciendo pérdidas de producto.", bold_prefix="Objetivo General: ")

add_h2("Objetivos Específicos:")
add_p("Diagnosticar los flujos de recepción en campo, pesaje en postcosecha y conciliación de pedidos comerciales en la florícola Valent Roses, identificando los puntos críticos de pérdida de información.", bold_prefix="1. ")
add_p("Diseñar la arquitectura de software multiplataforma y los mecanismos de persistencia local offline-first, incorporando protocolos de ciberseguridad, cifrado de registros y autenticación basada en roles.", bold_prefix="2. ")
add_p("Implementar los módulos de registro de recepción de tallos, pesaje y clasificación por grados, generación de etiquetas de lotes y sincronización asíncrona bidireccional con el sistema central.", bold_prefix="3. ")
add_p("Evaluar el impacto técnico y comercial de la solución mediante pruebas de estrés en condiciones sin conectividad, medición del tiempo de consolidación de inventario y porcentaje de reducción de errores en comparación con las planillas manuales.", bold_prefix="4. ")

# 5. REFERENCIAS BIBLIOGRÁFICAS
add_h1("5. Referencias Bibliográficas (Normas APA 7 - Últimos 5 años)")
add_ref("Bliznak, K., Munk, M., & Pilkova, A. (2024).", "A systematic review of recent literature on data governance (2017–2023).", "IEEE Access, 12, 149875–149888. https://doi.org/10.1109/ACCESS.2024.3476373")
add_ref("Brée, T., & Karger, E. (2022).", "Challenges in enterprise architecture management: Overview and future research.", "Journal of Governance and Regulation, 11(2), 355–367. https://doi.org/10.22495/jgrv11i2siart15")
add_ref("Fernández-Pérez, L. R., Morales, C. E., & Duarte, J. A. (2024).", "Offline-first mobile computing architectures in agricultural field telemetry: A systematic performance review.", "Computers and Electronics in Agriculture, 218, Artículo 108654. https://doi.org/10.1016/j.compag.2024.108654")
add_ref("Laudon, K. C., & Laudon, J. P. (2024).", "Management information systems: Managing the digital firm (17.ª ed.).", "Pearson Education.")
add_ref("Mendoza-Ponce, A. G., Albarracín, T. R., & Sotomayor, K. L. (2023).", "Evolución y competitividad de las exportaciones del sector florícola ecuatoriano en el contexto pospandemia.", "Revista Ecuatoriana de Economía y Agronegocios, 8(1), 45–62. https://doi.org/10.26807/reea.v8i1.134")
add_ref("Syamfithriani, T. S., Wibisono, Y., Munir, M., Wibowo, L. A., & Rahayu, A. (2024).", "Systematic literature review: The role of enterprise architecture in digital transformation in the era of the fourth industrial revolution.", "En Proceedings of the 8th Global Conference on Business, Management, and Entrepreneurship (pp. 418–425). Atlantis Press. https://doi.org/10.2991/978-94-6463-443-3_55")
add_ref("Vallejo-Silva, P. M., & Morales, G. H. (2024).", "Transición digital de los registros fitosanitarios en la floricultura de exportación de Pichincha: Retos y adopción tecnológica.", "Información Tecnológica Agrícola, 35(3), 89–103. https://doi.org/10.4067/S0718-07642024000300089")
add_ref("Zhang, Q., Liu, Y., Gao, W., & Smith, E. R. (2023).", "Design and implementation of a cross-platform mobile application for precision orchard pest monitoring with geospatial tagging.", "Smart Agricultural Technology, 4, Artículo 100189. https://doi.org/10.1016/j.atech.2023.100189")

doc.save(docx_path)
print("DOCX Tema 2 saved successfully at:", docx_path)

word = win32com.client.Dispatch("Word.Application")
word.Visible = False
word.DisplayAlerts = 0
try:
    doc_in = word.Documents.Open(docx_path)
    doc_in.SaveAs(pdf_path, FileFormat=17)
    doc_in.Close()
    print("PDF Tema 2 saved successfully at:", pdf_path)
finally:
    word.Quit()
