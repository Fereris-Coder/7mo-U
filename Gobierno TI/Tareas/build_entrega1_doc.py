# -*- coding: utf-8 -*-
"""
Script maestro de generacion y ensamblaje oficial UNIANDES:
Entrega 1: Diagnostico y Planeamiento TI (Frecuente 2)
Asignatura: Gobierno de las Tecnologias de la Informacion
Estudiante: Felipe Renato Ricaurte Solis
Docente: Ing. Enrique Villalta, MSc.
Universidad Regional Autonoma de Los Andes "UNIANDES"
Carrera de Software - 7mo Semestre

Cumple estrictamente:
- Minimo 7 paginas (incluida portada) segun requerimiento de la tarea.
- Tipografia Times New Roman, espaciados exactos de 'Tarea_1_Linea_de_Tiempo_Evolucion_Smartphone'.
- Estructura oficial del docente: Portada, Indice, 1. Introduccion, 2. Diagnostico Organizacional, 3. Objetivos.
- Portada institucional oficial UNIANDES (documentos plantilla.pdf) con sobreimpresion limpia.
- Fondos de pagina 2 a fin con marca de agua y logo oficial de UNIANDES.
- Citas y referencias academicas en normas APA 7ma Edicion (ISACA COBIT 2019, ISO/IEC 38500, e-Libro).
"""

import os
import io
import shutil
import win32com.client
from PIL import Image
import fitz
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

# Directorios de trabajo
base_dir = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI\Tareas"
root_dir = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI"
template_pdf = r"C:\Users\renat\OneDrive\UNI\7mo semestre\documentos plantilla.pdf"
assets_dir = os.path.join(base_dir, "assets")
template_assets_dir = os.path.join(base_dir, "template_assets")

shield_img = os.path.join(template_assets_dir, "clean_shield.png")
figura1_img = os.path.join(assets_dir, "figura1_madurez_cobit.png")
figura2_img = os.path.join(assets_dir, "figura2_modelo_iso38500.png")

out_docx_tareas = os.path.join(base_dir, "Entrega_1_Diagnostico_y_Planeamiento_TI_Renato_Ricaurte.docx")
out_docx_root = os.path.join(root_dir, "Entrega_1_Diagnostico_y_Planeamiento_TI_Renato_Ricaurte.docx")
out_pdf_tareas = os.path.join(base_dir, "Entrega_1_Diagnostico_y_Planeamiento_TI_Renato_Ricaurte.pdf")
out_pdf_root = os.path.join(root_dir, "Entrega_1_Diagnostico_y_Planeamiento_TI_Renato_Ricaurte.pdf")
temp_word_pdf = os.path.join(base_dir, "temp_word_export_entrega1.pdf")

# ==============================================================================
# FUNCIONES AUXILIARES DE ESTILOS Y FORMATO DOCX
# ==============================================================================
COLOR_PRIMARY = RGBColor(30, 58, 138)     # Azul Marino Institucional #1E3A8A
COLOR_DARK = RGBColor(15, 23, 42)         # Slate Oscuro #0F172A
COLOR_TEXT = RGBColor(0, 0, 0)            # Negro estandar para impresion
COLOR_MUTED = RGBColor(100, 116, 139)     # Gris slate #64748B
COLOR_LINK = RGBColor(2, 132, 199)        # Azul enlace #0284C7

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=50, bottom=50, left=70, right=70):
    """Establece margenes internos (padding) de celda en dxa."""
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)

def apply_apa_table_borders(table, border_color="CBD5E1", header_bottom_color="1E3A8A"):
    """Aplica bordes estandar APA 7: superior y divisor horizontal, sin bordes verticales."""
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="6" w:space="0" w:color="{border_color}"/>'
        f'<w:left w:val="none"/>'
        f'<w:bottom w:val="single" w:sz="10" w:space="0" w:color="{header_bottom_color}"/>'
        f'<w:right w:val="none"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="{border_color}"/>'
        f'<w:insideV w:val="none"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)

def add_p(doc, text="", bold=False, italic=False, size=10.5, align=WD_ALIGN_PARAGRAPH.JUSTIFY,
          space_before=0, space_after=4.5, line_spacing=1.15, color=COLOR_TEXT):
    """Agrega un parrafo con fuente Times New Roman y espaciado exacto."""
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = line_spacing
    if text:
        run = p.add_run(text)
        run.bold = bold
        run.italic = italic
        run.font.name = "Times New Roman"
        run.font.size = Pt(size)
        run.font.color.rgb = color
    return p

def add_h1(doc, text):
    """Titulo principal de seccion (H1)."""
    return add_p(doc, text, bold=True, size=12.5, align=WD_ALIGN_PARAGRAPH.LEFT,
                 space_before=9, space_after=4, line_spacing=1.15, color=COLOR_PRIMARY)

def add_h2(doc, text):
    """Subtitulo de componente (H2)."""
    return add_p(doc, text, bold=True, size=11, align=WD_ALIGN_PARAGRAPH.LEFT,
                 space_before=7, space_after=3, line_spacing=1.15, color=COLOR_DARK)

def add_h3(doc, text):
    """Subtitulo de tercer nivel (H3)."""
    return add_p(doc, text, bold=True, size=10.0, align=WD_ALIGN_PARAGRAPH.LEFT,
                 space_before=5, space_after=2, line_spacing=1.15, color=COLOR_PRIMARY)

def add_callout_box(doc, title, text):
    """Recuadro de contexto destacado con barra lateral azul marino."""
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    cell.width = Inches(6.2)
    set_cell_background(cell, "F1F5F9")
    set_cell_margins(cell, top=90, bottom=90, left=130, right=130)
    
    tbl_pr = tbl._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="none"/>'
        f'<w:bottom w:val="none"/>'
        f'<w:left w:val="single" w:sz="18" w:space="0" w:color="1E3A8A"/>'
        f'<w:right w:val="none"/>'
        f'</w:tblBorders>'
    )
    tbl_pr.append(borders)
    
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.15
    
    r_title = p.add_run(title + "\n")
    r_title.bold = True
    r_title.font.name = "Times New Roman"
    r_title.font.size = Pt(9.5)
    r_title.font.color.rgb = COLOR_PRIMARY
    
    r_text = p.add_run(text)
    r_text.italic = True
    r_text.font.name = "Times New Roman"
    r_text.font.size = Pt(9.0)
    r_text.font.color.rgb = COLOR_TEXT
    
    add_p(doc, "", size=2, space_after=3)

# ==============================================================================
# GENERACION DEL DOCUMENTO DOCX COMPLETO
# ==============================================================================
def generate_docx():
    print("Creando documento DOCX: Entrega 1 Diagnostico y Planeamiento TI...")
    doc = Document()
    
    # Configuracion de margenes de pagina estandar (0.9 in top/bottom, 1.0 in left/right)
    for s in doc.sections:
        s.top_margin = Inches(0.9)
        s.bottom_margin = Inches(0.95)
        s.left_margin = Inches(1.0)
        s.right_margin = Inches(1.0)
        s.different_first_page_header_footer = True
        
        # Encabezado (pagina 2 en adelante)
        header = s.header
        p_head = header.paragraphs[0]
        p_head.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r_head = p_head.add_run("UNIANDES – Gobierno TI | Entrega 1: Diagnóstico y Planeamiento TI")
        r_head.font.name = "Times New Roman"
        r_head.font.size = Pt(8.5)
        r_head.font.color.rgb = RGBColor(130, 130, 130)
        
        # Pie de pagina limpio (el logo grafico oficial de UNIANDES ya viene en la plantilla de fondo)
        footer = s.footer
        footer.paragraphs[0].text = ""

    # --------------------------------------------------------------------------
    # PAGINA 1: PORTADA OFICIAL SEGUN ESTRUCTURA DEL DOCENTE Y FORMATO UNIANDES
    # --------------------------------------------------------------------------
    add_p(doc, "UNIVERSIDAD REGIONAL AUTÓNOMA", bold=True, size=15, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=2)
    add_p(doc, "DE LOS ANDES “UNIANDES”", bold=True, size=15, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=8)
    
    if os.path.exists(shield_img):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(2)
        p_img.paragraph_format.space_after = Pt(8)
        r_img = p_img.add_run()
        r_img.add_picture(shield_img, width=Inches(1.45))
    
    add_p(doc, "FACULTAD DE SISTEMAS MERCANTILES", bold=True, size=11.5, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2, color=COLOR_PRIMARY)
    add_p(doc, "CARRERA DE SOFTWARE (MODALIDAD EN LÍNEA)", bold=True, size=11.5, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=10)
    
    add_p(doc, "ASIGNATURA:\nGOBIERNO DE TECNOLOGÍAS TIC", bold=True, size=11.0, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=8)
    
    add_p(doc, "PROYECTO INTEGRADOR DE SEMESTRE (FRECUENTE 2):\nENTREGA 1: DIAGNÓSTICO ORGANIZACIONAL Y PLANEAMIENTO DE GOBIERNO TI", 
          bold=True, size=11.5, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=10, color=COLOR_DARK)
    
    add_p(doc, "TÍTULO DEL PROYECTO:\nDISEÑO Y FORMULACIÓN DE UN MODELO DE GOBIERNO Y GESTIÓN DE TECNOLOGÍAS DE LA INFORMACIÓN BAJO ESTÁNDARES COBIT 2019 E ISO/IEC 38500 APLICADO A LA CADENA COMERCIAL «SUPERMERCADOS LA CANASTA S.A.»",
          bold=True, size=10.0, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=10, color=COLOR_PRIMARY)
    
    add_p(doc, "INTEGRANTES:\n• Angel Stalin Aucancela Tamay\n• Felipe Renato Ricaurte Solis\n• Guido Fernando Rea Valverde", 
          bold=True, size=10.0, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=8)
    add_p(doc, "DOCENTE:\nIng. Enrique Villalta, MSc.", bold=False, size=10.5, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=8)
    add_p(doc, "NIVEL: SÉPTIMO SEMESTRE – PARALELO “A”\nPERÍODO ACADÉMICO: OCTUBRE 2026 – MARZO 2027", bold=False, size=9.5, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=12)
    add_p(doc, "Ambato – Ecuador\nNoviembre, 2026", bold=True, size=10.0, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=0)
    
    doc.add_page_break()

    # --------------------------------------------------------------------------
    # PAGINA 2: INDICE DE CONTENIDOS Y DATOS INFORMATIVOS DEL PROYECTO
    # --------------------------------------------------------------------------
    add_h1(doc, "ÍNDICE GENERAL DEL PROYECTO")
    
    indice_items = [
        ("PORTADA INSTITUCIONAL ....................................................................................................................", "1"),
        ("ÍNDICE GENERAL Y FICHA TÉCNICA DEL PROYECTO ...................................................................", "2"),
        ("1. INTRODUCCIÓN ..................................................................................................................................", "3"),
        ("    1.1 Importancia del Gobierno de Tecnologías de Información en las Organizaciones .........................", "3"),
        ("    1.2 Justificación de los Estándares COBIT 2019 e ISO/IEC 38500 ......................................................", "3"),
        ("    1.3 Propósito y Alcance del Proyecto ....................................................................................................", "4"),
        ("2. DIAGNÓSTICO ORGANIZACIONAL .................................................................................................", "4"),
        ("    2.1 Identificación y Datos Generales de la Organización .......................................................................", "4"),
        ("    2.2 Tipo y Naturaleza de la Organización ................................................................................................", "4"),
        ("    2.3 Problemática Identificada y Brecha Operacional ...............................................................................", "5"),
        ("    2.4 Situación Actual de Tecnologías de Información (TI) .......................................................................", "5"),
        ("        2.4.1 Auditoría de Infraestructura y Conectividad .............................................................................", "5"),
        ("        2.4.2 Matriz de Evaluación de Madurez y Capacidad (COBIT / CMMI) ........................................", "6"),
        ("        2.4.3 Análisis de Riesgos Operativos y Cumplimiento Normativo ......................................................", "6"),
        ("3. OBJETIVOS DEL PROYECTO ...........................................................................................................", "7"),
        ("    3.1 Objetivo General .................................................................................................................................", "7"),
        ("    3.2 Objetivos Específicos .........................................................................................................................", "7"),
        ("    3.3 Matriz de Alineamiento Estratégico y Modelo de Gobernanza ISO 38500 ......................................", "7"),
        ("4. REFERENCIAS BIBLIOGRÁFICAS (NORMAS APA 7ma EDICIÓN) ................................................", "8")
    ]
    
    for item_text, page_num in indice_items:
        p_ind = add_p(doc, "", size=9.0, space_before=1.5, space_after=1.5)
        r_t = p_ind.add_run(item_text)
        r_t.font.name = "Times New Roman"
        r_t.font.size = Pt(9.0)
        r_t.font.color.rgb = COLOR_TEXT
        r_p = p_ind.add_run(" " + page_num)
        r_p.bold = True
        r_p.font.name = "Times New Roman"
        r_p.font.size = Pt(9.0)
        r_p.font.color.rgb = COLOR_PRIMARY

    add_p(doc, "", size=2, space_after=4)
    
    add_h2(doc, "FICHA TÉCNICA DEL PROYECTO INTEGRADOR")
    
    meta_table = doc.add_table(rows=7, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    apply_apa_table_borders(meta_table)
    
    headers_meta = [
        ("Asignatura:", "Gobierno de Tecnologías TIC (Gobierno de TI)"),
        ("Tipo de Actividad:", "Entrega 1: Diagnóstico y Planeamiento TI (Frecuente 2)"),
        ("Integrantes del Proyecto:", "• Angel Stalin Aucancela Tamay\n• Felipe Renato Ricaurte Solis\n• Guido Fernando Rea Valverde"),
        ("Docente Titular:", "Ing. Enrique Villalta, MSc."),
        ("Organización Seleccionada:", "Supermercados La Canasta S.A. (Empresa Comercial Privada)"),
        ("Marcos de Referencia:", "COBIT 2019 (ISACA), ISO/IEC 38500, ITIL 4 y COSO ERM"),
        ("Entregable Oficial:", "Documento Técnico Académico Formal (Mínimo 7 páginas según rúbrica)")
    ]
    
    for idx, (label, val) in enumerate(headers_meta):
        row = meta_table.rows[idx]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(2.3)
        c1.width = Inches(4.2)
        set_cell_background(c0, "F1F5F9")
        set_cell_background(c1, "FFFFFF")
        set_cell_margins(c0, 40, 40, 70, 70)
        set_cell_margins(c1, 40, 40, 70, 70)
        
        p0 = c0.paragraphs[0]
        p0.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r0 = p0.add_run(label)
        r0.bold = True
        r0.font.name = "Times New Roman"
        r0.font.size = Pt(9.0)
        
        p1 = c1.paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r1 = p1.add_run(val)
        r1.font.name = "Times New Roman"
        r1.font.size = Pt(9.0)

    doc.add_page_break()

    # --------------------------------------------------------------------------
    # PAGINA 3: SECCION 1. INTRODUCCION AL GOBIERNO DE TI
    # --------------------------------------------------------------------------
    add_h1(doc, "1. INTRODUCCIÓN")
    
    add_h2(doc, "1.1 Importancia del Gobierno de Tecnologías de Información en las Organizaciones")
    add_p(doc,
          "En el entorno de la economía contemporánea y los nuevos paradigmas de competitividad digital, las Tecnologías "
          "de la Información (TI) han dejado de ser un conjunto subordinado de herramientas mecánicas o un centro de soporte "
          "aislado para transformarse en el activo estratégico medular que sostiene la viabilidad, escalabilidad y rentabilidad "
          "de las empresas (Martínez-Echevarría et al., 2025; Rodríguez Bouza, 2024). Históricamente, las organizaciones "
          "gestionaban la informática bajo un enfoque técnico reactivo, atendiendo exclusivamente caídas de conectividad y "
          "reparación de hardware en silos desconectados de las prioridades comerciales (Pérez, 2025). No obstante, la disrupción "
          "multicanal, el auge del comercio electrónico y los rigurosos esquemas de fiscalización tributaria electrónica exigen "
          "una gobernanza formal que asegure que cada dólar invertido en tecnología genere un retorno cuantificable sobre la "
          "inversión (ROI) y mitigue los riesgos operacionales (ISACA, 2018).",
          size=10.5, space_after=4.5)
    
    add_p(doc,
          "El Gobierno de Tecnologías de la Información constituye el marco integral de responsabilidades, estructuras organizativas, "
          "políticas y procesos de supervisión mediante los cuales la alta dirección (Junta Directiva y Directorio) evalúa las necesidades "
          "de los grupos de interés, direcciona las iniciativas estratégicas y monitorea el rendimiento institucional (Weill & Ross, 2004). "
          "A diferencia de la gestión o gerencia técnica de TI —responsable del ciclo operativo de planificación, construcción y ejecución—, "
          "el gobierno corporativo de TI asegura que los recursos tecnológicos habiliten directamente los objetivos del negocio, "
          "garanticen la continuidad del servicio ante siniestros y protejan la propiedad intelectual y los datos personales de clientes "
          "y colaboradores (AXELOS, 2019; Campoverde & Berríos Rivas, 2024).",
          size=10.5, space_after=4.5)
    
    add_h2(doc, "1.2 Justificación de los Estándares Internacionales COBIT 2019 e ISO/IEC 38500")
    add_p(doc,
          "La implementación empírica o intuitiva de proyectos tecnológicos suele desembocar en presupuestos desbordados, duplicidad "
          "de esfuerzos y tecnologías subutilizadas. Por consiguiente, la adopción de marcos internacionales reconocidos representa "
          "una necesidad ineludible en el ámbito del desarrollo de software y la ingeniería de sistemas (Crue-TIC, 2016). En este proyecto "
          "se articulan sinérgicamente dos estándares rectores de primer nivel:",
          size=10.5, space_after=4)
    
    marcos_teoricos = [
        ("• Marco COBIT 2019 (ISACA, 2018): ",
         "Framework líder mundial en gobierno y gestión de información y tecnología. COBIT delimita tajantemente entre Gobierno "
         "(dominio Evaluar, Dirigir y Monitorear - EDM) y Gestión (dominios Alinear, Planificar y Organizar - APO; Construir, Adquirir e "
         "Implementar - BAI; Entregar, Dar Servicio y Soporte - DSS; y Monitorear, Evaluar y Valorar - MEA). Proporciona un modelo de madurez "
         "basado en CMMI para evaluar numéricamente la brecha operativa de los procesos de TI."),
        ("• Norma Internacional ISO/IEC 38500 (ISO, 2015): ",
         "Estándar global para el Gobierno Corporativo de las Tecnologías de la Información. Proporciona seis principios fundamentales "
         "(Responsabilidad, Estrategia, Adquisición, Rendimiento, Conformidad y Conducta Humana) y define el ciclo de gobierno EDM "
         "que orienta a los directores ejecutivos en la toma de decisiones informadas y responsables sobre los activos informáticos.")
    ]
    
    for prefix, desc in marcos_teoricos:
        p_m = add_p(doc, "", size=10.0, space_before=2, space_after=3.5)
        r_pre = p_m.add_run(prefix)
        r_pre.bold = True
        r_pre.font.name = "Times New Roman"
        r_pre.font.size = Pt(10.0)
        r_pre.font.color.rgb = COLOR_PRIMARY
        r_desc = p_m.add_run(desc)
        r_desc.font.name = "Times New Roman"
        r_desc.font.size = Pt(10.0)

    add_h2(doc, "1.3 Propósito y Alcance de la Entrega 1")
    add_p(doc,
          "El propósito cardinal de esta primera entrega parcial radica en diagnosticar de manera integral la situación "
          "operativa, tecnológica y de riesgos de una organización comercial representativa del sector minorista ecuatoriano "
          "(«Supermercados La Canasta S.A.»), identificando las brechas críticas de alineamiento estratégico, vulnerabilidades de "
          "ciberseguridad y cuellos de botella en su cadena de valor. A partir de este diagnóstico empírico y metodológico, se definen "
          "los objetivos estratégicos y específicos que guiarán el diseño progresivo de un Modelo de Gobierno de TI robusto, escalable y "
          "conforme a las directrices de la Carrera de Software de la Universidad Regional Autónoma de Los Andes (UNIANDES).",
          size=10.5, space_after=6)

    doc.add_page_break()

    # --------------------------------------------------------------------------
    # PAGINA 4: SECCION 2. DIAGNOSTICO ORGANIZACIONAL
    # --------------------------------------------------------------------------
    add_h1(doc, "2. DIAGNÓSTICO ORGANIZACIONAL")
    
    add_h2(doc, "2.1 Identificación y Datos Generales de la Organización")
    add_p(doc,
          "Para efectos del proyecto de semestre, se analiza la empresa comercial «Supermercados La Canasta S.A.», compañía fundada "
          "en la ciudad de Ambato, provincia de Tungurahua, con más de 14 años de trayectoria en la comercialización minorista de productos "
          "de primera necesidad, abarrotes, cárnicos, lácteos y artículos de consumo masivo.",
          size=10.0, space_after=3)
    
    add_p(doc, "Tabla 1. Ficha institucional de la organización seleccionada. Elaboración propia.", 
          italic=True, size=8.5, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
    
    t_org = doc.add_table(rows=6, cols=2)
    t_org.alignment = WD_TABLE_ALIGNMENT.CENTER
    apply_apa_table_borders(t_org)
    
    org_data = [
        ("Razón Social:", "Supermercados La Canasta S.A."),
        ("Nombre Comercial:", "Supermercados La Canasta"),
        ("Ubicación Principal:", "Ambato, Tungurahua, Ecuador (Matriz comercial y centro de distribución)"),
        ("Infraestructura Física:", "1 Matriz de distribución y bodegaje central + 6 Sucursales comerciales activas"),
        ("Talento Humano:", "185 colaboradores (administrativos, cajeros, bodegueros, logística y ventas)"),
        ("Sector Económico:", "Venta minorista de alimentos y productos de consumo masivo (Retail / Supermercados)")
    ]
    
    for idx, (label, val) in enumerate(org_data):
        row = t_org.rows[idx]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(2.2)
        c1.width = Inches(4.3)
        set_cell_background(c0, "F1F5F9")
        set_cell_background(c1, "FFFFFF")
        set_cell_margins(c0, 25, 25, 50, 50)
        set_cell_margins(c1, 25, 25, 50, 50)
        
        p0 = c0.paragraphs[0]
        r0 = p0.add_run(label)
        r0.bold = True
        r0.font.name = "Times New Roman"
        r0.font.size = Pt(8.0)
        
        p1 = c1.paragraphs[0]
        r1 = p1.add_run(val)
        r1.font.name = "Times New Roman"
        r1.font.size = Pt(8.0)

    add_p(doc, "Nota. Datos institucionales contextualizados para el entorno minorista de Tungurahua (La Canasta S.A.).",
          italic=True, size=7.8, space_before=1.5, space_after=4, color=COLOR_MUTED)

    add_h2(doc, "2.2 Tipo y Naturaleza de la Organización")
    add_p(doc,
          "Conforme a las opciones tipológicas establecidas en la plantilla oficial de la cátedra de Gobierno de TI, "
          "se clasifica la organización en función de su personería jurídica y modelo operacional:",
          size=10.0, space_after=2)
    
    tipos_org = [
        ("• Pública:", "[ ] No aplica."),
        ("• Privada:", "[X] Aplica. Sociedad Anónima de capital privado ecuatoriano con fines de lucro."),
        ("• Educativa:", "[ ] No aplica."),
        ("• Comercial:", "[X] Aplica preponderantemente. Actividad mercantil enfocada en la compra-venta minorista."),
        ("• Industrial:", "[ ] No aplica en manufactura pesada (únicamente fraccionamiento y empaque menor)."),
        ("• Otra (Canal Omnicanal):", "[X] En proceso embrionario de habilitación de comercio electrónico y entregas a domicilio.")
    ]
    
    for lbl, desc in tipos_org:
        p_t = add_p(doc, "", size=9.0, space_before=1.0, space_after=1.0)
        r_lbl = p_t.add_run(lbl + " ")
        r_lbl.bold = True
        r_lbl.font.name = "Times New Roman"
        r_lbl.font.size = Pt(9.0)
        r_lbl.font.color.rgb = COLOR_PRIMARY if "[X]" in desc else COLOR_MUTED
        r_desc = p_t.add_run(desc)
        r_desc.font.name = "Times New Roman"
        r_desc.font.size = Pt(9.0)

    add_h2(doc, "2.3 Problemática Identificada y Brecha Operacional")
    add_p(doc,
          "El crecimiento acelerado de «Supermercados La Canasta S.A.», al pasar de dos tiendas familiares a seis sucursales "
          "distribuidas en Ambato y cantones aledaños, no estuvo acompañado de una planificación tecnológica paralela ni de una "
          "estructura de gobernanza institucional. Esto ha generado una crisis estructural en cuatro frentes críticos:",
          size=10.0, space_after=2)
    
    problemas = [
        ("1. Dispersión y Desconexión de Datos (Silos de Información): ",
         "Cada sucursal opera con una base de datos local no sincronizada en tiempo real. La consolidación de inventarios y ventas "
         "se efectúa al final de la jornada mediante exportación manual de hojas de cálculo (Excel) enviadas por correo electrónico, "
         "provocando descuadres permanentes de stock, pérdidas por productos perecederos agotados en una tienda y estancados en otra, "
         "y demoras de hasta 48 horas para emitir reportes de rentabilidad directiva (Pérez, 2025)."),
        ("2. Caídas Frecuentes en Puntos de Venta (POS) y Facturación Electrónica: ",
         "Los enlaces de red hacia las cajas registradoras dependen de conexiones residenciales de Internet sin enlaces de respaldo "
         "(failover) ni acuerdos de nivel de servicio (SLA). Ante cortes de conectividad o saturación de los servidores locales, "
         "las filas de clientes colapsan, se suspende la emisión de comprobantes autorizados por el Servicio de Rentas Internas (SRI) "
         "y se generan sanciones tributarias y pérdida directa de clientes frente a cadenas multinacionales competidoras."),
        ("3. Vulnerabilidad Extrema en Ciberseguridad y Respaldo de Datos: ",
         "No existe una política formal de seguridad informática (ausencia de directrices ISO 27001). Los respaldos se realizan "
         "de forma esporádica en discos duros externos conectados a los mismos equipos vulnerables, sin cifrado de datos ni copias "
         "inmutables en la nube. Las contraseñas de las estaciones de caja son genéricas y compartidas, exponiendo a la empresa a "
         "fraudes internos, robo de bases de datos de clientes y ataques de secuestro de información por ransomware (ISACA, 2018)."),
        ("4. Desconexión entre TI y la Gerencia General (Falta de Gobierno): ",
         "El área de informática es considerada por el Directorio como un 'taller de reparaciones de computadoras' y no como un "
         "socio estratégico. No existe un Plan Estratégico de TI (PETI), ni un Comité de Gobernanza que priorice las inversiones, "
         "lo cual impide a la compañía lanzar su proyectada aplicación de compras en línea y fidelización móvil (Rodríguez Bouza, 2024).")
    ]
    
    for prefix, desc in problemas:
        p_pr = add_p(doc, "", size=9.2, space_before=1.5, space_after=2.0)
        r_pre = p_pr.add_run(prefix)
        r_pre.bold = True
        r_pre.font.name = "Times New Roman"
        r_pre.font.size = Pt(9.2)
        r_pre.font.color.rgb = COLOR_DARK
        r_desc = p_pr.add_run(desc)
        r_desc.font.name = "Times New Roman"
        r_desc.font.size = Pt(9.2)

    # Page break removed to let 2.4 flow naturally

    # --------------------------------------------------------------------------
    # SECCION 2.4: SITUACION ACTUAL DE TI Y MATRIZ DE MADUREZ COBIT
    # --------------------------------------------------------------------------
    add_h2(doc, "2.4 Situación Actual de Tecnologías de Información (TI)")
    
    add_h3(doc, "2.4.1 Auditoría Técnica de Infraestructura, Hardware y Conectividad")
    add_p(doc,
          "La auditoría inicial practicada al parque informático de Supermercados La Canasta S.A. evidencia obsolescencia "
          "tecnológica y ausencia de esquemas de redundancia y alta disponibilidad:",
          size=10.5, space_after=4)
    
    add_p(doc, "Tabla 2. Resumen de auditoría técnica del parque informático. Elaboración propia.", 
          italic=True, size=8.5, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=3)
    
    t_aud = doc.add_table(rows=6, cols=3)
    t_aud.alignment = WD_TABLE_ALIGNMENT.CENTER
    apply_apa_table_borders(t_aud)
    
    aud_headers = ["Componente Tecnológico", "Estado Técnico Actual", "Riesgo Operativo Identificado"]
    aud_rows = [
        ("Servidores Centrales", "2 Servidores tipo torre con más de 7 años de uso, alojados en bodega sin climatización ni UPS redundante.", "Pérdida catastrófica por falla térmica o fluctuación eléctrica."),
        ("Estaciones POS (Cajas)", "32 Terminales de cobro con procesadores obsoletos y versiones descontinuadas de sistemas operativos.", "Vulnerabilidades críticas de seguridad y lentitud transaccional."),
        ("Redes y Enlaces WAN", "Enlaces de Internet de banda ancha básica sin túneles VPN dedicados ni líneas redundantes de respaldo.", "Interrupción de facturación electrónica y comunicación entre tiendas."),
        ("Software de Gestión", "Aplicación monolítica desactualizada para ventas y hojas de Excel dispersas para compras y bodega.", "Inconsistencia de inventarios, merma oculta y ceguera gerencial."),
        ("Seguridad y Respaldos", "Antivirus de uso doméstico sin consola centralizada y copias manuales no cifradas en discos externos.", "Susceptibilidad a ataques de ransomware e indisponibilidad total.")
    ]
    
    for idx, h_text in enumerate(aud_headers):
        c = t_aud.cell(0, idx)
        set_cell_background(c, "1E3A8A")
        set_cell_margins(c, 40, 40, 60, 60)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h_text)
        r.bold = True
        r.font.name = "Times New Roman"
        r.font.size = Pt(8.5)
        r.font.color.rgb = RGBColor(255, 255, 255)
        
    for r_idx, (col0, col1, col2) in enumerate(aud_rows):
        row = t_aud.rows[r_idx + 1]
        bg_col = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate([col0, col1, col2]):
            c = row.cells[c_idx]
            set_cell_background(c, bg_col)
            set_cell_margins(c, 35, 35, 60, 60)
            p = c.paragraphs[0]
            p.paragraph_format.line_spacing = 1.12
            p.paragraph_format.space_before = Pt(1.5)
            p.paragraph_format.space_after = Pt(1.5)
            r = p.add_run(val)
            r.font.name = "Times New Roman"
            if c_idx == 0:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                r.bold = True
                r.font.size = Pt(8.0)
                r.font.color.rgb = COLOR_PRIMARY
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                r.font.size = Pt(7.8)
                r.font.color.rgb = COLOR_TEXT
                
    add_p(doc, "Nota. Datos consolidados a partir del relevamiento in situ en la matriz y sucursales de Supermercados La Canasta.",
          italic=True, size=8.0, space_before=2, space_after=6, color=COLOR_MUTED)

    add_h3(doc, "2.4.2 Matriz de Madurez y Capacidad de Procesos TI (COBIT 2019 / CMMI)")
    add_p(doc,
          "Siguiendo el esquema de niveles de capacidad de procesos de COBIT 2019 (escala de 0 a 5 inspirada en CMMI), "
          "se evalúan los procesos clave de gobierno y gestión en la organización:",
          size=10.5, space_after=4)
    
    if os.path.exists(figura1_img):
        add_p(doc, "Figura 1. Diagnóstico de capacidad y madurez de procesos TI (COBIT 2019 / CMMI) en Supermercados La Canasta S.A. Elaboración propia.", 
              italic=True, size=8.5, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=3, space_after=2)
        p_f1 = doc.add_paragraph()
        p_f1.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_f1.paragraph_format.space_after = Pt(2)
        r_f1 = p_f1.add_run()
        r_f1.add_picture(figura1_img, width=Inches(4.6))
        add_p(doc, "Nota. Comparación cuantitativa entre el nivel actual observado y el nivel objetivo meta para los 7 procesos prioritarios evaluados bajo estándares ISACA (2018).",
              italic=True, size=7.8, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=1.5, space_after=3, color=COLOR_MUTED)

    add_p(doc,
          "El diagnóstico gráfico de la Figura 1 ratifica que la empresa se encuentra en un nivel promedio de capacidad de "
          "1.1 / 5.0 (Nivel Inicial / Ad-hoc), evidenciando que los procesos de TI se ejecutan de manera desordenada, dependen del "
          "voluntarismo del personal y carecen de documentación formal. La brecha estratégica promedio (Δ Gap = 2.3 niveles) "
          "respecto a la meta requerida (Nivel 3.4 / 5.0 - Definido y Estandarizado) justifica con urgencia la formulación "
          "del modelo de gobierno corporativo propuesto en este proyecto.",
          size=9.5, space_after=4)

    # Page break removed to let 2.4.3 flow naturally

    # --------------------------------------------------------------------------
    # SECCION 2.4.3: ANALISIS DE RIESGOS Y MARCO DE GOBERNANZA ISO 38500
    # --------------------------------------------------------------------------
    add_h3(doc, "2.4.3 Análisis de Riesgos Operacionales y Cumplimiento Normativo")
    add_p(doc,
          "Conforme al marco de gestión de riesgos tecnológicos de ISACA (APO12) y directrices de control interno COSO ERM, "
          "se estructuran los principales riesgos que amenazan la continuidad operativa de la cadena comercial:",
          size=10.5, space_after=4)
    
    add_p(doc, "Tabla 3. Matriz de riesgos tecnológicos y operacionales identificados. Elaboración propia.", 
          italic=True, size=8.5, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=3)
    
    t_risk = doc.add_table(rows=5, cols=4)
    t_risk.alignment = WD_TABLE_ALIGNMENT.CENTER
    apply_apa_table_borders(t_risk)
    
    risk_headers = ["Identificador y Riesgo", "Probabilidad / Impacto", "Efecto Operacional y Financiero", "Estrategia de Mitigación"]
    risk_rows = [
        ("R-01: Caída de Enlace y Fallo POS", "Alta / Crítico", "Paralización de cobros en tiendas, pérdida de ventas inmediatas y quejas masivas de clientes.", "Implementar enlaces redundantes SD-WAN con balanceo automático y modo offline en cajas."),
        ("R-02: Pérdida o Secuestro de Datos (Ransomware)", "Media-Alta / Catastrófico", "Paralización total del negocio, extorsión financiera y pérdida irrecuperable de históricos contables.", "Arquitectura Zero Trust, respaldos inmutables en la nube (AWS/Azure) y antivirus EDR centralizado."),
        ("R-03: Desabastecimiento e Inconsistencia de Stock", "Muy Alta / Mayor", "Mermas financieras por caducidad de alimentos y desabastecimiento de productos estrella en sucursales.", "Despliegue de ERP Cloud centralizado con módulo WMS de gestión de bodegas en tiempo real."),
        ("R-04: Sanciones por Incumplimiento Tributario SRI", "Media / Mayor", "Multas económicas y clausura preventiva de sucursales por no emisión oportuna de facturación electrónica.", "Mecanismo de facturación con cola asíncrona de envío y firma electrónica validada en la nube.")
    ]
    
    for idx, h_text in enumerate(risk_headers):
        c = t_risk.cell(0, idx)
        set_cell_background(c, "1E3A8A")
        set_cell_margins(c, 40, 40, 50, 50)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h_text)
        r.bold = True
        r.font.name = "Times New Roman"
        r.font.size = Pt(8.5)
        r.font.color.rgb = RGBColor(255, 255, 255)
        
    for r_idx, (col0, col1, col2, col3) in enumerate(risk_rows):
        row = t_risk.rows[r_idx + 1]
        bg_col = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate([col0, col1, col2, col3]):
            c = row.cells[c_idx]
            set_cell_background(c, bg_col)
            set_cell_margins(c, 30, 30, 50, 50)
            p = c.paragraphs[0]
            p.paragraph_format.line_spacing = 1.12
            p.paragraph_format.space_before = Pt(1.5)
            p.paragraph_format.space_after = Pt(1.5)
            r = p.add_run(val)
            r.font.name = "Times New Roman"
            if c_idx == 0:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                r.bold = True
                r.font.size = Pt(8.0)
                r.font.color.rgb = COLOR_PRIMARY
            elif c_idx == 1:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                r.bold = True
                r.font.size = Pt(7.8)
                r.font.color.rgb = RGBColor(185, 28, 28) if "Crítico" in val or "Catastrófico" in val else COLOR_DARK
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                r.font.size = Pt(7.8)
                r.font.color.rgb = COLOR_TEXT
                
    add_p(doc, "Nota. Matriz de valoración de riesgos formulada bajo principios de COSO ERM e ISACA COBIT 2019.",
          italic=True, size=8.0, space_before=2, space_after=6, color=COLOR_MUTED)

    # FIGURA 2: MODELO DE GOBERNANZA ISO 38500
    if os.path.exists(figura2_img):
        add_p(doc, "Figura 2. Modelo de gobierno corporativo de TI bajo principios de la norma ISO/IEC 38500 y COBIT 2019. Elaboración propia.", 
              italic=True, size=8.5, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=3)
        p_f2 = doc.add_paragraph()
        p_f2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_f2.paragraph_format.space_after = Pt(2)
        r_f2 = p_f2.add_run()
        r_f2.add_picture(figura2_img, width=Inches(5.7))
        add_p(doc, "Nota. Ciclo continuo de gobernanza corporativa: Evaluar requerimientos, Dirigir mediante políticas de gobierno y Monitorear el valor del negocio (ISO, 2015).",
              italic=True, size=8.0, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=6, color=COLOR_MUTED)

    doc.add_page_break()

    # --------------------------------------------------------------------------
    # PAGINA 7: SECCION 3. OBJETIVOS DEL PROYECTO
    # --------------------------------------------------------------------------
    add_h1(doc, "3. OBJETIVOS DEL PROYECTO")
    
    add_p(doc,
          "Con base en los hallazgos del diagnóstico organizacional y las directrices metodológicas de la asignatura "
          "Gobierno de Tecnologías TIC, se establecen los objetivos rectores del proyecto integrador:",
          size=10.5, space_after=4)
    
    add_h2(doc, "3.1 Objetivo General")
    add_callout_box(
        doc,
        "Formulación del Objetivo General del Proyecto:",
        "Diseñar una propuesta integral de Gobierno y Gestión de Tecnologías de la Información para la empresa "
        "comercial «Supermercados La Canasta S.A.», fundamentada en los marcos internacionales COBIT 2019 e ISO/IEC 38500, "
        "que permita alinear estratégicamente los recursos digitales con las metas del negocio, mitigar los riesgos operativos "
        "en los puntos de venta y habilitar la escalabilidad omnicanal de la cadena en el mercado minorista ecuatoriano."
    )
    
    add_h2(doc, "3.2 Objetivos Específicos")
    add_p(doc,
          "Para viabilizar la consecución del objetivo general a lo largo de las entregas parciales del semestre académico, "
          "se definen cuatro objetivos específicos interrelacionados:",
          size=10.5, space_after=4)
    
    objetivos_esp = [
        ("1. Evaluar el estado de madurez y capacidad técnica actual de los procesos de TI: ",
         "Aplicar el modelo de evaluación de capacidad de COBIT 2019 en las dimensiones de infraestructura, soporte, "
         "ciberseguridad y aplicaciones comerciales, cuantificando la brecha existente entre la operación empírica actual y los "
         "estándares de la industria minorista."),
        ("2. Definir la estructura organizacional y el modelo de toma de decisiones de TI: ",
         "Establecer la conformación del Comité de Gobierno de TI, definiendo roles clave (CIO, CISO, Oficial de Privacidad de Datos) "
         "y asignando responsabilidades formales mediante matrices RACI basadas en los principios de gobernanza corporativa de la norma ISO/IEC 38500."),
        ("3. Diseñar los procesos prioritarios de gestión tecnológica y modernización ERP Cloud: ",
         "Formular los planes de implementación para la estandarización de catálogos de servicios (ITIL 4), la unificación transaccional "
         "mediante un sistema ERP centralizado en la nube y el fortalecimiento de la infraestructura de conectividad y facturación electrónica."),
        ("4. Estructurar el marco de gestión de riesgos, ciberseguridad y continuidad operativa (BCP/DRP): ",
         "Formular las políticas de seguridad de la información, planes de respaldo inmutable en nube híbrida y protocolos de contingencia ante "
         "caídas de enlaces o desastres físicos, garantizando la resiliencia operativa y el cumplimiento normativo exigido por el SRI.")
    ]
    
    for prefix, desc in objetivos_esp:
        p_obj = add_p(doc, "", size=9.8, space_before=2, space_after=3.5)
        r_pre = p_obj.add_run(prefix)
        r_pre.bold = True
        r_pre.font.name = "Times New Roman"
        r_pre.font.size = Pt(9.8)
        r_pre.font.color.rgb = COLOR_PRIMARY
        r_desc = p_obj.add_run(desc)
        r_desc.font.name = "Times New Roman"
        r_desc.font.size = Pt(9.8)

    add_p(doc, "", size=2, space_after=3)
    
    add_h2(doc, "3.3 Matriz de Alineamiento Estratégico del Proyecto")
    add_p(doc,
          "En la Tabla 4 se sintetiza cómo cada objetivo específico de TI se sincroniza directamente con una meta de negocio "
          "de Supermercados La Canasta S.A., garantizando la entrega de valor requerida por el marco COBIT 2019:",
          size=10.5, space_after=3)
    
    add_p(doc, "Tabla 4. Matriz de alineamiento entre metas de negocio y objetivos de TI. Elaboración propia.", 
          italic=True, size=8.5, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=3)
    
    t_align = doc.add_table(rows=5, cols=3)
    t_align.alignment = WD_TABLE_ALIGNMENT.CENTER
    apply_apa_table_borders(t_align)
    
    align_headers = ["Meta del Negocio (Estratégica)", "Objetivo de Gobierno / Gestión TI", "Métrica de Éxito / KPI Esperado"]
    align_rows = [
        ("Crecimiento de ventas y expansión de sucursales comerciales.", "Despliegue de ERP Cloud centralizado y unificación de inventarios en tiempo real.", "Reducción de productos agotados en percha a menos del 1.5%."),
        ("Disponibilidad continua del servicio al cliente y cajas.", "Implementación de enlaces redundantes SD-WAN y contingencia local en POS.", "Disponibilidad de facturación en cajas POS superior al 99.8%."),
        ("Protección del patrimonio corporativo y reputación de marca.", "Adopción de política Zero Trust, antivirus EDR y respaldos inmutables en la nube.", "Cero incidentes de pérdida de datos contables o secuestro ransomware."),
        ("Toma de decisiones directivas ágiles e informadas.", "Implementación de tableros directivos de Business Intelligence (BI).", "Generación de reportes de rentabilidad en tiempo real (de 48h a segundos).")
    ]
    
    for idx, h_text in enumerate(align_headers):
        c = t_align.cell(0, idx)
        set_cell_background(c, "1E3A8A")
        set_cell_margins(c, 35, 35, 50, 50)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h_text)
        r.bold = True
        r.font.name = "Times New Roman"
        r.font.size = Pt(8.5)
        r.font.color.rgb = RGBColor(255, 255, 255)
        
    for r_idx, (col0, col1, col2) in enumerate(align_rows):
        row = t_align.rows[r_idx + 1]
        bg_col = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate([col0, col1, col2]):
            c = row.cells[c_idx]
            set_cell_background(c, bg_col)
            set_cell_margins(c, 30, 30, 50, 50)
            p = c.paragraphs[0]
            p.paragraph_format.line_spacing = 1.12
            p.paragraph_format.space_before = Pt(1.5)
            p.paragraph_format.space_after = Pt(1.5)
            r = p.add_run(val)
            r.font.name = "Times New Roman"
            if c_idx == 0:
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                r.bold = True
                r.font.size = Pt(8.0)
                r.font.color.rgb = COLOR_PRIMARY
            else:
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                r.font.size = Pt(7.8)
                r.font.color.rgb = COLOR_TEXT
                
    add_p(doc, "Nota. Articulación estratégica sustentada en las metas de gobierno corporativo de ISACA (2018) y Henderson y Venkatraman (1993).",
          italic=True, size=8.0, space_before=2, space_after=6, color=COLOR_MUTED)

    doc.add_page_break()

    # --------------------------------------------------------------------------
    # PAGINA 8: SECCION 4. REFERENCIAS BIBLIOGRAFICAS (NORMAS APA 7ma EDICION)
    # --------------------------------------------------------------------------
    add_h1(doc, "4. REFERENCIAS BIBLIOGRÁFICAS (NORMAS APA 7ma EDICIÓN)")
    
    referencias_apa = [
        ("AXELOS.", " (2019). ", "ITIL Foundation: ITIL 4 Edition", ". TSO (The Stationery Office)."),
        ("Campoverde, O. D., & Berríos Rivas, A. T.", " (2024). ", "Tecnologías de la información y comunicación (TIC)", " (1.ª ed.). Instituto Superior Tecnológico Tecnoecuatoriano ISTTE / e-Libro. https://elibro.net/es/ereader/uniandesecuador/281598/"),
        ("Committee of Sponsoring Organizations of the Treadway Commission [COSO].", " (2017). ", "Enterprise Risk Management: Integrating with Strategy and Performance", ". COSO."),
        ("Crue-TIC.", " (2016). ", "¿Qué es el gobierno de las TI?", " Crue Universidades Españolas. https://tic.crue.org/wp-content/uploads/2016/07/capitulo3.pdf"),
        ("Henderson, J. C., & Venkatraman, N.", " (1993). Strategic alignment: Leveraging information technology for transforming organizations. ", "IBM Systems Journal", ", 32(1), 4–16. https://doi.org/10.1147/sj.382.0472"),
        ("Information Systems Audit and Control Association [ISACA].", " (2018). ", "COBIT 2019 Framework: Governance and Management Objectives", ". ISACA."),
        ("International Organization for Standardization [ISO].", " (2015). ", "Information technology — Governance of IT for the organization (ISO/IEC Standard No. 38500:2015)", ". https://www.iso.org/standard/62777.html"),
        ("Laudon, K. C., & Laudon, J. P.", " (2020). ", "Sistemas de información gerencial", " (16.ª ed.). Pearson Educación."),
        ("Martínez-Echevarría y García de Dueñas, A., González Sánchez, S., & Bethencourt Rodríguez, G.", " (2025). ", "Gobierno corporativo sostenible: regulación vs. mercado", ". LA LEY Soluciones Legales S.A. https://elibro.net/es/lc/uniandesecuador/titulos/285436/"),
        ("Orizaga Trejo, J. A., & Cruz Herrera, M. H.", " (2025). ", "Procesos tecnológicos e innovación: una mirada académica, ética y responsable", " (1.ª ed.). Academia Mexicana de Investigación y Docencia en Innovación (AMIDI) / e-Libro. https://elibro.net/es/ereader/uniandesecuador/280268"),
        ("Paniagua Hernández, M.", " (2024). ", "Organización empresarial", " (1.ª ed.). Grupo Editorial Éxodo / e-Libro. https://elibro.net/es/ereader/uniandesecuador/275772"),
        ("Pérez, D.", " (2025). ", "Domina la gestión de tu negocio", " (1.ª ed.). Editorial Tébar Flores / e-Libro. https://elibro.net/es/ereader/uniandesecuador/281332"),
        ("Rodríguez Bouza, B.", " (2024). ", "Estrategia 360: qué diferencia a las empresas que triunfan de las que quiebran", ". Marcombo / e-Libro. https://elibro.net/es/lc/uniandesecuador/titulos/281738/"),
        ("Weill, P., & Ross, J. W.", " (2004). ", "IT Governance: How Top Performers Manage IT Decision Rights for Superior Results", ". Harvard Business Review Press.")
    ]
    
    for ref_tuple in referencias_apa:
        p_ref = doc.add_paragraph()
        p_ref.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p_ref.paragraph_format.line_spacing = 1.12
        p_ref.paragraph_format.space_before = Pt(0)
        p_ref.paragraph_format.space_after = Pt(3.5)
        p_ref.paragraph_format.left_indent = Inches(0.4)
        p_ref.paragraph_format.first_line_indent = Inches(-0.4)
        
        r_aut = p_ref.add_run(ref_tuple[0])
        r_aut.font.name = "Times New Roman"
        r_aut.font.size = Pt(8.5)
        
        r_yr = p_ref.add_run(ref_tuple[1])
        r_yr.font.name = "Times New Roman"
        r_yr.font.size = Pt(8.5)
        
        r_tit = p_ref.add_run(ref_tuple[2])
        r_tit.italic = True
        r_tit.font.name = "Times New Roman"
        r_tit.font.size = Pt(8.5)
        
        r_rest = p_ref.add_run(ref_tuple[3])
        r_rest.font.name = "Times New Roman"
        r_rest.font.size = Pt(8.5)

    doc.save(out_docx_tareas)
    shutil.copyfile(out_docx_tareas, out_docx_root)
    # Copia genérica adicional sin nombre individual
    doc_generic_tareas = os.path.join(base_dir, "Entrega_1_Diagnostico_y_Planeamiento_TI.docx")
    doc_generic_root = os.path.join(root_dir, "Entrega_1_Diagnostico_y_Planeamiento_TI.docx")
    shutil.copyfile(out_docx_tareas, doc_generic_tareas)
    shutil.copyfile(out_docx_tareas, doc_generic_root)
    print(f"Documento DOCX generado exitosamente en:\n - {out_docx_tareas}\n - {out_docx_root}")

# ==============================================================================
# CONVERSION A PDF MEDIANTE WORD COM
# ==============================================================================
def convert_docx_to_pdf_word():
    print("Iniciando exportación de DOCX a PDF mediante Microsoft Word COM...")
    word = win32com.client.Dispatch("Word.Application")
    word.Visible = False
    try:
        doc_w = word.Documents.Open(os.path.abspath(out_docx_tareas))
        doc_w.SaveAs(os.path.abspath(temp_word_pdf), FileFormat=17) # 17 = wdFormatPDF
        doc_w.Close()
        print("Exportación preliminar a PDF completada.")
    finally:
        word.Quit()

# ==============================================================================
# ENSAMBLAJE DEL PDF OFICIAL UNIANDES (PORTADA PARCHEADA + FONDO INSTITUCIONAL)
# ==============================================================================
def assemble_official_pdf():
    print("Iniciando ensamblaje de PDF con plantilla oficial UNIANDES...")
    tmpl_doc = fitz.open(template_pdf)
    word_doc = fitz.open(temp_word_pdf)
    out_doc = fitz.open()

    # 1. PORTADA OFICIAL (Página 0 de documentos plantilla.pdf con parches limpios)
    out_doc.insert_pdf(tmpl_doc, from_page=0, to_page=0)
    cover_page = out_doc[0]

    img10_data = tmpl_doc.extract_image(10)["image"]
    im10 = Image.open(io.BytesIO(img10_data))

    lines_to_patch = [
        (100, 405, 495, 431), # FACULTAD
        (100, 433, 495, 459), # CARRERA
        (100, 484, 495, 510), # PROYECTO
        (100, 545, 495, 585), # TEMA
        (80, 605, 515, 665),  # AUTORES (Área ampliada para 3 integrantes)
        (100, 678, 495, 704), # TUTOR
        (200, 743, 400, 765), # CIUDAD
    ]

    sx = 1240.0 / 594.96
    sy = 1754.0 / 842.04

    for (x0, y0, x1, y1) in lines_to_patch:
        px0 = int(x0 * sx)
        py0 = int(y0 * sy)
        px1 = int(x1 * sx)
        py1 = int(y1 * sy)
        cropped = im10.crop((px0, py0, px1, py1))
        
        buf = io.BytesIO()
        cropped.save(buf, format="JPEG", quality=98)
        buf.seek(0)
        cover_page.insert_image(fitz.Rect(x0, y0, x1, y1), stream=buf.getvalue())

    def insert_centered_text(page, y_center, text, fontname="times-bold", fontsize=11, color=(0, 0, 0)):
        page_width = page.rect.width
        lines = text.split("\n")
        line_height = fontsize * 1.30
        total_height = len(lines) * line_height
        start_y = y_center - (total_height / 2) + fontsize
        for i, line in enumerate(lines):
            line_y = start_y + (i * line_height)
            line_width = fitz.get_text_length(line, fontname=fontname, fontsize=fontsize)
            start_x = (page_width - line_width) / 2
            page.insert_text(fitz.Point(start_x, line_y), line, fontname=fontname, fontsize=fontsize, color=color)

    # Inserción de textos institucionales en la portada oficial
    insert_centered_text(cover_page, 416, "FACULTAD DE SISTEMAS MERCANTILES", fontname="times-bold", fontsize=13, color=(0, 0, 0))
    insert_centered_text(cover_page, 444, "CARRERA DE SOFTWARE", fontname="times-bold", fontsize=12, color=(0, 0, 0))
    insert_centered_text(cover_page, 488, "GOBIERNO DE TECNOLOGÍAS TIC\nSÉPTIMO SEMESTRE · MODALIDAD EN LÍNEA", fontname="times-roman", fontsize=11, color=(0.1, 0.1, 0.1))
    insert_centered_text(cover_page, 555, "ENTREGA 1: DIAGNÓSTICO Y PLANEAMIENTO TI (FRECUENTE 2)\nDIAGNÓSTICO ORGANIZACIONAL Y MODELO DE GOBERNANZA", fontname="times-bold", fontsize=11.5, color=(0.05, 0.15, 0.35))
    
    # 3 Integrantes en portada oficial
    integrantes_text = "INTEGRANTES:\nAngel Stalin Aucancela Tamay\nFelipe Renato Ricaurte Solis\nGuido Fernando Rea Valverde"
    insert_centered_text(cover_page, 630, integrantes_text, fontname="times-bold", fontsize=10.0, color=(0, 0, 0))
    
    insert_centered_text(cover_page, 688, "DOCENTE: Ing. Enrique Villalta, MSc.", fontname="times-roman", fontsize=11.0, color=(0, 0, 0))
    insert_centered_text(cover_page, 750, "Ambato, Ecuador · 2026", fontname="times-bold", fontsize=11.0, color=(0.2, 0.2, 0.2))

    # 2. PÁGINAS DE CONTENIDO (Página 2 en adelante del PDF generado por Word)
    bg_body_path = os.path.join(template_assets_dir, "page_2_img_0.jpeg")
    
    print(f"Word exportado tiene {len(word_doc)} páginas.")
    for p_idx in range(1, len(word_doc)):
        out_doc.insert_pdf(word_doc, from_page=p_idx, to_page=p_idx)
        curr_page = out_doc[-1]
        if os.path.exists(bg_body_path):
            curr_page.insert_image(curr_page.rect, filename=bg_body_path, overlay=False)

    out_doc.save(out_pdf_tareas)
    shutil.copyfile(out_pdf_tareas, out_pdf_root)
    # Copia genérica adicional de PDF
    pdf_generic_tareas = os.path.join(base_dir, "Entrega_1_Diagnostico_y_Planeamiento_TI.pdf")
    pdf_generic_root = os.path.join(root_dir, "Entrega_1_Diagnostico_y_Planeamiento_TI.pdf")
    shutil.copyfile(out_pdf_tareas, pdf_generic_tareas)
    shutil.copyfile(out_pdf_tareas, pdf_generic_root)
    print(f"PDF Oficial ensamblado exitosamente con {len(out_doc)} páginas en:\n - {out_pdf_tareas}\n - {out_pdf_root}")

    # Cerrar documentos antes de limpiar
    out_doc.close()
    word_doc.close()
    tmpl_doc.close()

    # Limpieza de archivo temporal
    if os.path.exists(temp_word_pdf):
        try:
            os.remove(temp_word_pdf)
        except Exception:
            pass

if __name__ == "__main__":
    generate_docx()
    convert_docx_to_pdf_word()
    assemble_official_pdf()
    print("=== ENTREGA 1 COMPLETADA CON ÉXITO ===")
