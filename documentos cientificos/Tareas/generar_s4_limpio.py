import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls
import win32com.client
import os

docx_path = r"C:\Users\renat\OneDrive\UNI\7mo semestre\documentos cientificos\Tareas\Actividad_04_Semana4_Introduccion_ProyectoIntegrador_Clean.docx"
pdf_path = r"C:\Users\renat\OneDrive\UNI\7mo semestre\documentos cientificos\Tareas\Actividad_04_Semana4_Introduccion_Problema_Justificacion_Objetivos_Limpio.pdf"

doc = Document()

# Configuración de página estándar A4 con márgenes limpios de 2.54 cm (1 pulgada, formato APA 7)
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
p_act.paragraph_format.space_before = Pt(30)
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
r_tema = p_tema.add_run("Proyecto Integrador de Saberes:\nSistema de Monitoreo Fitosanitario, Geolocalización de Focos y Control de Plagas para la Florícola Valent Roses")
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
r_lugar = p_lugar.add_run("AMBATO – ECUADOR\n2026")
r_lugar.font.name = "Times New Roman"
r_lugar.font.size = Pt(10)
r_lugar.bold = True

doc.add_page_break()

# ==========================================
# CUERPO DEL TRABAJO CON TABLA RECREADA
# ==========================================
add_title("ACTIVIDAD 03: PRÁCTICA APLICADA")
add_subtitle("Redacción de la Introducción, Problema, Justificación y Objetivos del Proyecto Integrador\nCaso de Estudio: Florícola Valent Roses (Grupo 4)")

# Tabla limpia recreada
table = doc.add_table(rows=5, cols=2)
table.alignment = WD_TABLE_ALIGNMENT.CENTER
table.autofit = False

metadata = [
    ("Asignatura y Nivel:", "Construcción de Documentos Científicos — Séptimo Semestre Software"),
    ("Docente Tutora:", "Ph.D. Susana Alexandra Arias Tapia, Msc."),
    ("Integrantes (Grupo 4):", "Angel Stalin Aucancela Tamay | Felipe Renato Ricaurte Solis | Guido Fernando Rea Valverde"),
    ("Organización Vinculada:", "Florícola Valent Roses (Tabacundo, Pichincha)"),
    ("Arquitectura del Sistema:", "App Android nativa offline-first, API REST en .NET con Dapper, base central Microsoft SQL Server y portal web Angular/PrimeNG.")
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

# 1. INTRODUCCIÓN GENERAL
add_h1("1. Introducción General")
add_p("En el sector florícola ecuatoriano, orientado a mercados internacionales de alta exigencia, la calidad del producto final y la obtención de certificados fitosanitarios avalados por Agrocalidad dependen directamente de la sanidad vegetal en el cultivo (Mendoza-Ponce et al., 2023). En empresas exportadoras de rosas como Valent Roses, la operación agrícola demanda una supervisión rigurosa en invernaderos organizados bajo una estructura jerárquica estricta de bloques, naves, camas y cuadros. En este contexto, un foco de plaga o enfermedad no detectado oportunamente en una cama específica acarrea una merma biológica severa y puede culminar en el rechazo de cajas completas en los destinos de exportación en Europa o Norteamérica, convirtiendo la gestión del dato fitosanitario en un factor determinante de la rentabilidad empresarial (Bliznak et al., 2024).")

add_p("Pese a esta criticidad, la captura de información en campo ha dependido tradicionalmente de formularios físicos de papel y transcripciones manuales en hojas de cálculo aisladas, lo que Laudon y Laudon (2024) tipifican como silos de información que generan incoherencias operativas, duplicidad de catálogos y retrasos en la toma de decisiones. Frente a estas limitaciones, la arquitectura empresarial y el desarrollo de software moderno aportan soluciones determinantes al articular aplicaciones móviles nativas Android con persistencia local y soporte offline-first, conectadas a través de una interfaz de programación de aplicaciones (API REST en .NET) y un motor relacional centralizado en Microsoft SQL Server (The Open Group, 2022; Zhang et al., 2023). El presente documento formula la introducción, el problema estructurado, la justificación multidimensional y los objetivos medibles del sistema de monitoreo implementado en Valent Roses.")

# 2. FORMULACIÓN DEL PROBLEMA
add_h1("2. Formulación del Problema")
add_p("En la florícola Valent Roses, los monitoreadores y agrónomos de campo recorren diariamente los bloques e invernaderos para registrar qué plaga o patógeno se detectó, en qué cuadro específico y con qué grado de incidencia. Los usuarios principales son los técnicos fitosanitarios y la jefatura de producción, quienes requieren transformar las observaciones del cultivo en decisiones inmediatas de manejo agronómico y aplicaciones fitosanitarias localizadas.", bold_prefix="Paso 1: Contexto de los usuarios y de la aplicación. ")

add_p("El monitoreo mediante hojas de campo y planillas en papel genera una brecha operativa de 24 a 48 horas entre la detección del foco y su consolidación digital en bodega y oficina, dilatando la aplicación de correctivos y facilitando la propagación de plagas. A nivel técnico, existe una brecha crítica derivada de la infraestructura de invernaderos: las cubiertas y estructuras metálicas producen sombra electromagnética y señal celular inestable, lo que provoca pérdida de integridad y errores de transcripción si no se dispone de una cola de sincronización offline segura y validación mediante catálogos únicos en servidor (Fernández-Pérez et al., 2024; Vallejo-Silva & Morales, 2024).", bold_prefix="Paso 2: Identificación de la brecha. ")

add_p("¿De qué manera una arquitectura de software integrada por una aplicación Android offline-first, una API REST en .NET y una base central en SQL Server optimiza la detección oportuna de focos y la trazabilidad fitosanitaria en la florícola Valent Roses?", bold_prefix="Paso 3: Pregunta de investigación (en una sola oración). ")

add_p("El problema se delimita espacialmente en los invernaderos y bloques de Valent Roses (Tabacundo), temporalmente en el período lectivo 2026-2027, funcionalmente en el monitoreo fitosanitario offline y sincronización asíncrona por cama y cuadro, y es verificable empíricamente midiendo la reducción del tiempo de respuesta agronómica y la tasa de error frente al registro manual.", bold_prefix="Paso 4: Delimitación y verificabilidad. ")

# 3. JUSTIFICACIÓN DEL TEMA
add_h1("3. Justificación del Tema")
add_p("Brinda a los monitoreadores una app Android de campo que almacena incidencias sin depender de conectividad y sincroniza automáticamente al detectar red Wi-Fi o 4G. La gerencia y jefatura técnica acceden en el portal web (Angular/PrimeNG) a reportes y mapas de incidencia en tiempo real, erradicando planillas de papel, focalizando las fumigaciones y asegurando el cumplimiento de normas de exportación y Agrocalidad.", bold_prefix="Aporte Práctico: ")

add_p("Formaliza y valida un procedimiento de captura desacoplada y sincronización transaccional offline-first sustentado en el modelo de datos de la finca (bloque, nave, cama, cuadro) como columna vertebral única, intermediado por una API REST en .NET con micro-ORM Dapper que audita roles y evita silos de información (Syamfithriani et al., 2024).", bold_prefix="Aporte Metodológico: ")

add_p("Permite a los estudiantes de la Carrera de Software de UNIANDES articular de forma práctica las asignaturas del séptimo semestre: Aplicaciones Móviles (Android/Kotlin), Gobierno de TI (alineación estratégica y arquitectura empresarial TOGAF), Seguridad Informática (DMZ con firewall y políticas ISO/IEC 27001), Gestión de Configuración y Documentación Científica.", bold_prefix="Aporte Formativo: ")

add_p("El proyecto es técnica y operativamente viable debido al acceso directo a las instalaciones de Valent Roses, el uso de dispositivos móviles de prueba, infraestructura de servidores existente (Windows Server IIS y SQL Server protegido) y un horizonte semestral delimitado.", bold_prefix="Viabilidad: ")

# 4. OBJETIVOS DEL PROYECTO
add_h1("4. Objetivos del Proyecto")
add_p("Desarrollar e implementar un sistema de monitoreo fitosanitario multiplataforma con arquitectura por capas, compuesto por una aplicación móvil Android con soporte offline-first, una API REST en .NET y una base central en SQL Server, para automatizar el registro de plagas y la geolocalización de focos en la florícola Valent Roses.", bold_prefix="Objetivo General: ")

add_h2("Objetivos Específicos:")
add_p("Diagnosticar los flujos de recolección de datos fitosanitarios y los requerimientos funcionales de los monitoreadores de campo en Valent Roses.", bold_prefix="1. ")
add_p("Diseñar la arquitectura de la información y tecnológica del sistema, estructurando el catálogo maestro de finca (bloque, nave, cama, cuadro) y las políticas de seguridad en red interna y DMZ.", bold_prefix="2. ")
add_p("Implementar la aplicación móvil Android con almacenamiento local SQLite y sincronización asíncrona, articulada a la API REST en .NET (Dapper) y base de datos SQL Server.", bold_prefix="3. ")
add_p("Evaluar el desempeño operativo del sistema mediante métricas de usabilidad en campo, tiempo transcurrido entre detección y aplicación fitosanitaria, y disminución de errores frente al método manual.", bold_prefix="4. ")

# 5. REFERENCIAS BIBLIOGRÁFICAS
add_h1("5. Referencias Bibliográficas (Normas APA 7 - Últimos 5 años)")
add_ref("Bliznak, K., Munk, M., & Pilkova, A. (2024).", "A systematic review of recent literature on data governance (2017–2023).", "IEEE Access, 12, 149875–149888. https://doi.org/10.1109/ACCESS.2024.3476373")
add_ref("Fernández-Pérez, L. R., Morales, C. E., & Duarte, J. A. (2024).", "Offline-first mobile computing architectures in agricultural field telemetry: A systematic performance review.", "Computers and Electronics in Agriculture, 218, Artículo 108654. https://doi.org/10.1016/j.compag.2024.108654")
add_ref("Laudon, K. C., & Laudon, J. P. (2024).", "Management information systems: Managing the digital firm (17.ª ed.).", "Pearson Education.")
add_ref("Mendoza-Ponce, A. G., Albarracín, T. R., & Sotomayor, K. L. (2023).", "Evolución y competitividad de las exportaciones del sector florícola ecuatoriano en el contexto pospandemia.", "Revista Ecuatoriana de Economía y Agronegocios, 8(1), 45–62. https://doi.org/10.26807/reea.v8i1.134")
add_ref("Syamfithriani, T. S., Wibisono, Y., Munir, M., Wibowo, L. A., & Rahayu, A. (2024).", "Systematic literature review: The role of enterprise architecture in digital transformation in the era of the fourth industrial revolution.", "En Proceedings of the 8th Global Conference on Business, Management, and Entrepreneurship (pp. 418–425). Atlantis Press. https://doi.org/10.2991/978-94-6463-443-3_55")
add_ref("The Open Group. (2022).", "The TOGAF standard (10.ª ed.).", "The Open Group.")
add_ref("Vallejo-Silva, P. M., & Morales, G. H. (2024).", "Transición digital de los registros fitosanitarios en la floricultura de exportación de Pichincha: Retos y adopción tecnológica.", "Información Tecnológica Agrícola, 35(3), 89–103. https://doi.org/10.4067/S0718-07642024000300089")
add_ref("Zhang, Q., Liu, Y., Gao, W., & Smith, E. R. (2023).", "Design and implementation of a cross-platform mobile application for precision orchard pest monitoring with geospatial tagging.", "Smart Agricultural Technology, 4, Artículo 100189. https://doi.org/10.1016/j.atech.2023.100189")

doc.save(docx_path)
print("DOCX clean saved successfully.")

word = win32com.client.Dispatch("Word.Application")
word.Visible = False
word.DisplayAlerts = 0
try:
    doc_in = word.Documents.Open(docx_path)
    doc_in.SaveAs(pdf_path, FileFormat=17)
    doc_in.Close()
    print("PDF clean saved successfully.")
finally:
    word.Quit()
