# -*- coding: utf-8 -*-
"""
Generador del Documento Oficial UNIANDES para el Taller 1.1:
Gobierno de las Tecnologías de la Información
Universidad Regional Autónoma de Los Andes "UNIANDES"
Carrera de Software - 7mo Nivel
Estudiante: Renato Ricaurte Solís
Docente: Ing. Enrique Villalta, MSc.
"""

import os
import fitz
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls
from PIL import Image

def set_cell_margins(cell, top=120, bottom=120, left=150, right=150):
    """Establece márgenes internos (padding) en dxa (1 pt = 20 dxa)."""
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'  <w:top w:w="{top}" w:type="dxa"/>'
        f'  <w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'  <w:left w:w="{left}" w:type="dxa"/>'
        f'  <w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)

def set_cell_shading(cell, color_hex):
    """Aplica sombreado de fondo a una celda."""
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    tcPr.append(shd)

def apply_table_apa_borders(table, header_bg="1E3A8A", zebra_bg="F8FAFC"):
    """
    Aplica estilo formal de tablas APA 7ma Edición:
    - Borde horizontal superior en la tabla (1.5 pt, color azul institucional)
    - Borde horizontal inferior en el encabezado (1.5 pt)
    - Borde horizontal inferior al final de la tabla (1.5 pt)
    - Líneas internas horizontales muy sutiles (0.5 pt)
    - Sin bordes verticales divisorios
    """
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'  <w:top w:val="single" w:sz="12" w:space="0" w:color="1E3A8A"/>'
        f'  <w:bottom w:val="single" w:sz="12" w:space="0" w:color="1E3A8A"/>'
        f'  <w:insideH w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>'
        f'  <w:insideV w:val="none"/>'
        f'  <w:left w:val="none"/>'
        f'  <w:right w:val="none"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)
    
    for row_idx, row in enumerate(table.rows):
        trPr = row._tr.get_or_add_trPr()
        if row_idx == 0:
            trPr.append(parse_xml(f'<w:tblHeader {nsdecls("w")}/>'))
        trPr.append(parse_xml(f'<w:cantSplit {nsdecls("w")}/>'))
        
        for cell in row.cells:
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_margins(cell, top=130, bottom=130, left=160, right=160)
            if row_idx == 0:
                set_cell_shading(cell, header_bg)
            elif row_idx % 2 == 1:
                set_cell_shading(cell, "FFFFFF")
            else:
                set_cell_shading(cell, zebra_bg)

def add_page_number_to_run(run):
    """Inserta el campo dinámico de número de página de Word en un run."""
    fld = parse_xml(f'<w:fldSimple {nsdecls("w")} w:instr="PAGE"/>')
    run._r.append(fld)

def create_official_docx(docx_path):
    doc = docx.Document()
    
    # Tamaño A4 estándar UNIANDES: 210 x 297 mm
    PAGE_WIDTH = Inches(8.27)
    PAGE_HEIGHT = Inches(11.69)
    
    # SECCIÓN 1: PORTADA OFICIAL (Sin encabezado ni pie de página)
    sec_cover = doc.sections[0]
    sec_cover.page_width = PAGE_WIDTH
    sec_cover.page_height = PAGE_HEIGHT
    sec_cover.top_margin = Inches(0.9)
    sec_cover.bottom_margin = Inches(0.8)
    sec_cover.left_margin = Inches(1.3)    # Espacio para la franja azul izquierda de la plantilla
    sec_cover.right_margin = Inches(1.0)
    sec_cover.different_first_page_header_footer = True
    
    # Colores Institucionales
    COLOR_PRIMARY = RGBColor(30, 58, 138)     # Navy Blue #1E3A8A
    COLOR_SECONDARY = RGBColor(2, 132, 199)   # Sky Blue #0284C7
    COLOR_TEXT = RGBColor(30, 41, 59)         # Slate 800 #1E293B
    COLOR_MUTED = RGBColor(71, 85, 105)       # Slate 600 #475569

    # Configuración de fuente base
    style_normal = doc.styles['Normal']
    font_normal = style_normal.font
    font_normal.name = 'Calibri'
    font_normal.size = Pt(11)
    font_normal.color.rgb = COLOR_TEXT

    # =========================================================================
    # PÁGINA 1: PORTADA FORMAL SEGÚN PLANTILLA OFICIAL UNIANDES
    # =========================================================================
    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst.paragraph_format.space_before = Pt(40)
    p_inst.paragraph_format.space_after = Pt(2)
    p_inst.paragraph_format.line_spacing = 1.15
    r_inst = p_inst.add_run("UNIVERSIDAD REGIONAL AUTÓNOMA\nDE LOS ANDES “UNIANDES”")
    r_inst.bold = True
    r_inst.font.name = "Calibri"
    r_inst.font.size = Pt(14)
    r_inst.font.color.rgb = COLOR_PRIMARY

    # Escudo Oficial con fondo limpio
    shield_path = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI\Tareas\template_assets\clean_shield.png"
    if os.path.exists(shield_path):
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_before = Pt(6)
        p_logo.paragraph_format.space_after = Pt(10)
        run_logo = p_logo.add_run()
        run_logo.add_picture(shield_path, width=Inches(1.85))

    # Facultad y Carrera
    p_fac = doc.add_paragraph()
    p_fac.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_fac.paragraph_format.space_after = Pt(2)
    r_fac_lbl = p_fac.add_run("FACULTAD ")
    r_fac_lbl.bold = True
    r_fac_lbl.font.size = Pt(11)
    r_fac_lbl.font.color.rgb = COLOR_PRIMARY
    r_fac_val = p_fac.add_run("DE SISTEMAS MERCANTILES")
    r_fac_val.font.size = Pt(11)
    r_fac_val.font.color.rgb = COLOR_TEXT

    p_car = doc.add_paragraph()
    p_car.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_car.paragraph_format.space_after = Pt(10)
    r_car_lbl = p_car.add_run("CARRERA ")
    r_car_lbl.bold = True
    r_car_lbl.font.size = Pt(11)
    r_car_lbl.font.color.rgb = COLOR_PRIMARY
    r_car_val = p_car.add_run("DE SOFTWARE")
    r_car_val.font.size = Pt(11)
    r_car_val.font.color.rgb = COLOR_TEXT

    # Nivel y Asignatura
    p_niv = doc.add_paragraph()
    p_niv.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_niv.paragraph_format.space_after = Pt(10)
    r_niv = p_niv.add_run("TALLER 1.1 — SÉPTIMO NIVEL\nASIGNATURA: GOBIERNO DE LAS TECNOLOGÍAS DE LA INFORMACIÓN")
    r_niv.bold = True
    r_niv.font.size = Pt(11)
    r_niv.font.color.rgb = COLOR_SECONDARY

    # Tema del Trabajo
    p_tema = doc.add_paragraph()
    p_tema.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_tema.paragraph_format.space_after = Pt(8)
    p_tema.paragraph_format.line_spacing = 1.15
    r_tema_lbl = p_tema.add_run("TEMA: ")
    r_tema_lbl.bold = True
    r_tema_lbl.font.size = Pt(11)
    r_tema_lbl.font.color.rgb = COLOR_PRIMARY
    r_tema_val = p_tema.add_run(
        "ANÁLISIS DEL PAPEL ACTUAL DE LA GERENCIA DE TECNOLOGÍA DE INFORMACIÓN (TI) "
        "EN LAS ORGANIZACIONES, IDENTIFICANDO SUS FUNCIONES, MISIÓN, DESAFÍOS ESTRATÉGICOS "
        "Y EL ALINEAMIENTO CON LOS OBJETIVOS DEL NEGOCIO"
    )
    r_tema_val.bold = True
    r_tema_val.font.size = Pt(11)
    r_tema_val.font.color.rgb = COLOR_TEXT

    # Recuadro del Objetivo (Instrucción explícita de evaluación)
    tbl_obj = doc.add_table(rows=1, cols=1)
    tbl_obj.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell_obj = tbl_obj.cell(0, 0)
    cell_obj.width = Inches(5.9)
    set_cell_shading(cell_obj, "F0F9FF")
    set_cell_margins(cell_obj, top=90, bottom=90, left=140, right=140)
    
    tbl_obj_pr = tbl_obj._tbl.tblPr
    borders_obj = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'  <w:top w:val="single" w:sz="6" w:space="0" w:color="0284C7"/>'
        f'  <w:bottom w:val="single" w:sz="6" w:space="0" w:color="0284C7"/>'
        f'  <w:left w:val="single" w:sz="18" w:space="0" w:color="0284C7"/>'
        f'  <w:right w:val="single" w:sz="6" w:space="0" w:color="0284C7"/>'
        f'</w:tblBorders>'
    )
    tbl_obj_pr.append(borders_obj)
    
    p_box = cell_obj.paragraphs[0]
    p_box.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_box.paragraph_format.space_after = Pt(0)
    p_box.paragraph_format.line_spacing = 1.15
    r_box_title = p_box.add_run("Objetivo del Trabajo:\n")
    r_box_title.bold = True
    r_box_title.font.size = Pt(9.5)
    r_box_title.font.color.rgb = COLOR_PRIMARY
    
    r_box_text = p_box.add_run(
        "«Analizar el papel actual de la Gerencia de Tecnología de Información (TI) en las organizaciones, "
        "identificando sus funciones, misión, desafíos estratégicos y el alineamiento con los objetivos del negocio.»"
    )
    r_box_text.italic = True
    r_box_text.font.size = Pt(9)
    r_box_text.font.color.rgb = COLOR_TEXT

    # Autor y Tutor
    p_meta = doc.add_paragraph()
    p_meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_meta.paragraph_format.space_before = Pt(16)
    p_meta.paragraph_format.space_after = Pt(4)
    p_meta.paragraph_format.line_spacing = 1.25

    def add_meta_field(p, label, val):
        r1 = p.add_run(label)
        r1.bold = True
        r1.font.size = Pt(10.5)
        r1.font.color.rgb = COLOR_PRIMARY
        r2 = p.add_run(val + "\n")
        r2.font.size = Pt(10.5)
        r2.font.color.rgb = COLOR_TEXT

    add_meta_field(p_meta, "AUTOR: ", "Renato Ricaurte Solís")
    add_meta_field(p_meta, "TUTOR: ", "Ing. Enrique Villalta, MSc.")
    add_meta_field(p_meta, "MODALIDAD: ", "Semipresencial / En Línea")
    add_meta_field(p_meta, "PERÍODO ACADÉMICO: ", "Octubre 2026 – Febrero 2027")

    p_city = doc.add_paragraph()
    p_city.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_city.paragraph_format.space_before = Pt(12)
    r_city = p_city.add_run("AMBATO, ECUADOR\n2026")
    r_city.bold = True
    r_city.font.size = Pt(10)
    r_city.font.color.rgb = COLOR_MUTED

    # SALTO DE SECCIÓN PARA LAS PÁGINAS DE CONTENIDO
    doc.add_section()
    sec_body = doc.sections[1]
    sec_body.page_width = PAGE_WIDTH
    sec_body.page_height = PAGE_HEIGHT
    sec_body.top_margin = Inches(1.0)
    sec_body.bottom_margin = Inches(1.2)   # Margen inferior suficiente para no tapar el logo de pie de página de la plantilla
    sec_body.left_margin = Inches(1.2)     # Margen izquierdo para el fondo geométrico
    sec_body.right_margin = Inches(1.0)
    
    # Encabezado para páginas de contenido
    header_body = sec_body.header
    hp = header_body.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hrun_title = hp.add_run("GOBIERNO DE TI — TALLER 1.1: PRINCIPIOS DE GERENCIA DE TI   |   Pág. ")
    hrun_title.font.name = "Calibri"
    hrun_title.font.size = Pt(8.5)
    hrun_title.font.color.rgb = RGBColor(100, 116, 139)
    
    hrun_num = hp.add_run()
    hrun_num.font.name = "Calibri"
    hrun_num.font.size = Pt(8.5)
    hrun_num.font.bold = True
    hrun_num.font.color.rgb = COLOR_PRIMARY
    add_page_number_to_run(hrun_num)

    footer_body = sec_body.footer
    footer_body.paragraphs[0].text = ""

    # =========================================================================
    # SECCIÓN 1: INTRODUCCIÓN CONTEXTUAL Y TEÓRICA
    # =========================================================================
    h1_intro = doc.add_heading("1. Introducción al Gobierno y Gerencia de TI", level=1)
    h1_intro.paragraph_format.space_before = Pt(6)
    h1_intro.paragraph_format.space_after = Pt(8)
    h1_intro.runs[0].font.name = "Calibri"
    h1_intro.runs[0].font.size = Pt(13)
    h1_intro.runs[0].bold = True
    h1_intro.runs[0].font.color.rgb = COLOR_PRIMARY

    p_intro = doc.add_paragraph()
    p_intro.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_intro.paragraph_format.line_spacing = 1.25
    p_intro.paragraph_format.space_after = Pt(10)
    p_intro.add_run(
        "En el contexto de la economía digital y los nuevos paradigmas organizacionales, las Tecnologías de la Información (TI) "
        "han transitado de ser una herramienta subordinada de mecanización de oficina hacia un activo estratégico nuclear que "
        "determina la subsistencia, competitividad y escalabilidad de las empresas contemporáneas (Martínez-Echevarría et al., 2025; "
        "Rodríguez Bouza, 2024). Históricamente, las áreas de cómputo operaban bajo un enfoque técnico reactivo, aisladas en silos "
        "departamentales y consideradas por la alta gerencia como un centro de costos inevitable (Pérez, 2025). Sin embargo, la disrupción "
        "del mercado y la acelerada adopción de arquitecturas en la nube, inteligencia artificial y analítica masiva han redefinido la "
        "gobernanza corporativa, exigiendo una simbiosis perfecta entre la visión comercial del negocio y las decisiones tecnológicas (ISACA, 2018)."
    )

    p_intro2 = doc.add_paragraph()
    p_intro2.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_intro2.paragraph_format.line_spacing = 1.25
    p_intro2.paragraph_format.space_after = Pt(14)
    p_intro2.add_run(
        "Bajo el estándar internacional COBIT 2019 de ISACA (2018) y el marco ITIL 4 (AXELOS, 2019), se establece una distinción cardinal "
        "entre el Gobierno de TI —responsable de evaluar las necesidades estratégicas, dirigir mediante políticas y monitorear la conformidad— "
        "y la Gerencia de TI —encargada de planificar, construir, operar y controlar las soluciones tecnológicas que ejecutan dicha estrategia. "
        "El presente informe desarrolla el Taller 1.1 correspondiente a la Unidad 1 de la asignatura, abordando de manera exhaustiva "
        "la misión y funciones de la gerencia tecnológica, el análisis comparativo entre el rol tradicional y estratégico, y la resolución "
        "aplicada de un escenario de diagnóstico y transición hacia la digitalización cero papel en una organización moderna."
    )

    # =========================================================================
    # ACTIVIDAD 1: CUADRO CONCEPTUAL – MISIÓN Y FUNCIONES DE LA GERENCIA DE TI
    # =========================================================================
    h1_act1 = doc.add_heading("2. Actividad 1: Cuadro Conceptual – Misión y Funciones de la Gerencia de TI", level=1)
    h1_act1.paragraph_format.space_before = Pt(12)
    h1_act1.paragraph_format.space_after = Pt(8)
    h1_act1.runs[0].font.name = "Calibri"
    h1_act1.runs[0].font.size = Pt(13)
    h1_act1.runs[0].bold = True
    h1_act1.runs[0].font.color.rgb = COLOR_PRIMARY

    p_act1_inst = doc.add_paragraph()
    p_act1_inst.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_act1_inst.paragraph_format.line_spacing = 1.2
    p_act1_inst.paragraph_format.space_after = Pt(8)
    p_act1_inst.add_run(
        "A continuación, se completa la matriz conceptual solicitada, articulando definiciones propias fundamentadas en la "
        "investigación académica y acompañadas de casos prácticos de aplicación real en el sector corporativo actual:"
    )

    p_t1_num = doc.add_paragraph()
    p_t1_num.paragraph_format.space_before = Pt(6)
    p_t1_num.paragraph_format.space_after = Pt(1)
    r_t1_num = p_t1_num.add_run("Tabla 1")
    r_t1_num.bold = True
    r_t1_num.font.size = Pt(10)
    r_t1_num.font.color.rgb = COLOR_PRIMARY

    p_t1_title = doc.add_paragraph()
    p_t1_title.paragraph_format.space_after = Pt(6)
    r_t1_title = p_t1_title.add_run("Matriz conceptual de misión y funciones de la Gerencia de TI")
    r_t1_title.italic = True
    r_t1_title.font.size = Pt(10)
    r_t1_title.font.color.rgb = COLOR_TEXT

    t1_headers = ["Concepto", "Definición Propia (Fundamentada)", "Ejemplo Práctico en una Empresa"]
    t1_rows = [
        (
            "Misión de la Gerencia de TI",
            "Constituye la conducción y sincronización holística de los recursos, servicios e infraestructura de tecnología "
            "con los objetivos estratégicos corporativos, asegurando que cada inversión genere valor medible para el negocio, "
            "optimice la eficiencia operativa, mitigue riesgos normativos y tecnológicos, y actúe como motor proactivo de ventajas "
            "competitivas sostenibles en el mercado (ISACA, 2018; Martínez-Echevarría et al., 2025).",
            "En una institución bancaria o cooperativa financiera, la Gerencia de TI establece la misión de liderar la inclusión financiera digital: "
            "diseña e implementa una plataforma de banca móvil y originación de créditos en línea que reduce el tiempo de aprobación de tres días "
            "a diez minutos, disminuyendo los costos transaccionales en un 38% y captando más de 45,000 nuevos clientes en su primer año de operación."
        ),
        (
            "Función de Soporte Técnico",
            "Proceso estructurado de provisión de servicios orientado a garantizar la continuidad, disponibilidad y resolución inmediata "
            "de incidencias operativas experimentadas por los usuarios de sistemas. Bajo el marco ITIL 4 (AXELOS, 2019), evoluciona de una mera "
            "atención mecánica hacia una mesa de ayuda (Service Desk) con Acuerdos de Nivel de Servicio (SLA) rigurosos, análisis proactivo "
            "de problemas y acompañamiento continuo al usuario (Campoverde & Berríos Rivas, 2024).",
            "En una red de clínicas hospitalarias, el área de soporte opera una mesa de ayuda 24/7 con SLA prioritario de 15 minutos "
            "para estaciones de cuidados intensivos, quirófanos y el sistema de Historias Clínicas Electrónicas (EHR), garantizando que "
            "los médicos accedan sin interrupciones a los datos de pacientes y alcanzando un 96% de satisfacción en encuestas internas."
        ),
        (
            "Función de Gestión de Infraestructura",
            "Administración técnica y estratégica del ciclo de vida de los componentes físicos, virtualizados y lógicos (servidores, redes LAN/WAN/SD-WAN, "
            "centros de cómputo, plataformas en la nube pública/híbrida y almacenamiento masivo), garantizando alta disponibilidad, escalabilidad elástica, "
            "tolerancia a fallos y resiliencia ante contingencias operativas (Laudon & Laudon, 2020; Pérez, 2025).",
            "Una cadena de supermercados minorista despliega una infraestructura de nube híbrida multi-zona balanceada con Kubernetes; durante picos "
            "como el Black Friday, los servidores escalan automáticamente de 15 a 80 nodos de procesamiento, asegurando que 350 puntos de venta (POS) "
            "a nivel nacional facturen en tiempo real sin latencia ni caídas del sistema."
        ),
        (
            "Función de Seguridad Informática",
            "Conjunto integral de políticas organizacionales, arquitecturas defensivas, mecanismos de cifrado y controles técnicos diseñados "
            "para salvaguardar la confidencialidad, integridad y disponibilidad (tríada CID) de los activos de datos y sistemas, asegurando el "
            "cumplimiento legal en protección de datos personales y la resiliencia frente a amenazas cibernéticas avanzadas (Crue-TIC, 2016; ISACA, 2018).",
            "Una empresa de pasarelas de pago y comercio electrónico implementa la arquitectura Zero Trust (Confianza Cero), complementada con "
            "autenticación multifactor adaptativa (MFA), cifrado de datos bancarios AES-256 en reposo y TLS 1.3 en tránsito, monitoreo 24/7 mediante SOC "
            "con inteligencia artificial y un esquema de copias de seguridad inmutables fuera de línea para neutralizar ataques de ransomware."
        ),
        (
            "Función de Innovación Tecnológica",
            "Capacidad sistemática de prospección, experimentación e integración de tecnologías emergentes (inteligencia artificial, automatización "
            "robótica de procesos - RPA, Internet de las Cosas y analítica predictiva) para transformar modelos de negocio, suprimir fricciones "
            "operativas y crear productos o canales digitales diferenciadores (Orizaga Trejo & Cruz Herrera, 2025; Rodríguez Bouza, 2024).",
            "Una compañía aseguradora nacional desarrolla una aplicación con visión artificial y procesamiento de lenguaje natural (NLP) que permite "
            "a los asegurados fotografiar los daños de un choque vehicular menor; el algoritmo tasa el siniestro, cotiza repuestos y emite la orden "
            "de indemnización en menos de 15 minutos, recortando el costo administrativo de peritaje en un 62%."
        )
    ]

    tbl1 = doc.add_table(rows=len(t1_rows) + 1, cols=3)
    tbl1.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl1.autofit = False

    col_widths_t1 = [Inches(1.4), Inches(2.3), Inches(2.3)]
    for row in tbl1.rows:
        for idx, width in enumerate(col_widths_t1):
            row.cells[idx].width = width

    for idx, header_text in enumerate(t1_headers):
        cell = tbl1.cell(0, idx)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        run = p.add_run(header_text)
        run.bold = True
        run.font.name = "Calibri"
        run.font.size = Pt(9.5)
        run.font.color.rgb = RGBColor(255, 255, 255)

    for r_idx, (col0, col1, col2) in enumerate(t1_rows):
        row = tbl1.rows[r_idx + 1]
        
        p0 = row.cells[0].paragraphs[0]
        p0.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p0.paragraph_format.space_before = Pt(2)
        p0.paragraph_format.space_after = Pt(2)
        r0 = p0.add_run(col0)
        r0.bold = True
        r0.font.name = "Calibri"
        r0.font.size = Pt(9.5)
        r0.font.color.rgb = COLOR_PRIMARY
        
        p1 = row.cells[1].paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p1.paragraph_format.line_spacing = 1.15
        p1.paragraph_format.space_before = Pt(2)
        p1.paragraph_format.space_after = Pt(2)
        r1 = p1.add_run(col1)
        r1.font.name = "Calibri"
        r1.font.size = Pt(9)
        r1.font.color.rgb = COLOR_TEXT

        p2 = row.cells[2].paragraphs[0]
        p2.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p2.paragraph_format.line_spacing = 1.15
        p2.paragraph_format.space_before = Pt(2)
        p2.paragraph_format.space_after = Pt(2)
        r2 = p2.add_run(col2)
        r2.font.name = "Calibri"
        r2.font.size = Pt(9)
        r2.font.color.rgb = COLOR_TEXT

    apply_table_apa_borders(tbl1, header_bg="1E3A8A", zebra_bg="F8FAFC")

    p_t1_note = doc.add_paragraph()
    p_t1_note.paragraph_format.space_before = Pt(4)
    p_t1_note.paragraph_format.space_after = Pt(16)
    r_t1_note_lbl = p_t1_note.add_run("Nota. ")
    r_t1_note_lbl.italic = True
    r_t1_note_lbl.font.size = Pt(8.5)
    r_t1_note_lbl.font.color.rgb = COLOR_MUTED
    r_t1_note_txt = p_t1_note.add_run(
        "Elaboración propia a partir de las directrices de ISACA (2018), AXELOS (2019), "
        "Campoverde y Berríos Rivas (2024), y Martínez-Echevarría et al. (2025)."
    )
    r_t1_note_txt.font.size = Pt(8.5)
    r_t1_note_txt.font.color.rgb = COLOR_MUTED

    # =========================================================================
    # ACTIVIDAD 2: CUADRO COMPARATIVO – ROL TRADICIONAL VS. ROL ESTRATÉGICO
    # =========================================================================
    h1_act2 = doc.add_heading("3. Actividad 2: Cuadro Comparativo – Rol Tradicional vs. Rol Estratégico de TI", level=1)
    h1_act2.paragraph_format.space_before = Pt(12)
    h1_act2.paragraph_format.space_after = Pt(8)
    h1_act2.runs[0].font.name = "Calibri"
    h1_act2.runs[0].font.size = Pt(13)
    h1_act2.runs[0].bold = True
    h1_act2.runs[0].font.color.rgb = COLOR_PRIMARY

    p_act2_desc = doc.add_paragraph()
    p_act2_desc.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_act2_desc.paragraph_format.line_spacing = 1.2
    p_act2_desc.paragraph_format.space_after = Pt(8)
    p_act2_desc.add_run(
        "La evolución de la tecnología en las organizaciones representa una transición desde un modelo operativo instrumental "
        "hacia una postura de co-liderazgo estratégico. En la Tabla 2 se analizan las diferencias sustantivas entre ambos enfoques:"
    )

    p_t2_num = doc.add_paragraph()
    p_t2_num.paragraph_format.space_before = Pt(6)
    p_t2_num.paragraph_format.space_after = Pt(1)
    r_t2_num = p_t2_num.add_run("Tabla 2")
    r_t2_num.bold = True
    r_t2_num.font.size = Pt(10)
    r_t2_num.font.color.rgb = COLOR_PRIMARY

    p_t2_title = doc.add_paragraph()
    p_t2_title.paragraph_format.space_after = Pt(6)
    r_t2_title = p_t2_title.add_run("Cuadro comparativo entre el rol tradicional y el rol estratégico de TI")
    r_t2_title.italic = True
    r_t2_title.font.size = Pt(10)
    r_t2_title.font.color.rgb = COLOR_TEXT

    t2_headers = ["Aspecto", "Rol Tradicional de TI", "Rol Estratégico Actual de TI"]
    t2_rows = [
        (
            "Enfoque principal",
            "Mantenimiento puramente operativo, control reactivo de costos y soporte a equipos físicos. TI actúa como un departamento de "
            "«apaga-fuegos» o centro de costos enfocado en resolver fallas técnicas aisladas y mantener la continuidad básica de servidores y computadoras, "
            "sin vinculación con la visión de negocio (Pérez, 2025; Henderson & Venkatraman, 1993).",
            "Generación proactiva de valor de negocio, habilitación de diferenciación competitiva y transformación digital continua. "
            "TI actúa como un socio de negocio estratégico e inversionista interno que optimiza la rentabilidad corporativa, identifica nuevas fuentes "
            "de ingresos digitales y potencia la agilidad organizacional (Weill & Ross, 2004; Rodríguez Bouza, 2024)."
        ),
        (
            "Participación en decisiones",
            "Nula o tardía. La alta gerencia formulaba los planes de negocio de manera unilateral y convocaba al personal de TI al final del proceso, "
            "únicamente para consultar costos de licencias, solicitar cotizaciones de hardware o delegar la instalación técnica de paquetes de software "
            "previamente adquiridos sin criterio arquitectónico previo (Crue-TIC, 2016).",
            "Proactiva, protagónica y de nivel ejecutivo superior (C-Level / Junta Directiva). El Director de TI (CIO / CDO) participa "
            "formalmente en el diseño del plan estratégico institucional, anticipando cómo la tecnología puede abrir nuevos mercados, automatizar "
            "procesos críticos y mitigar riesgos normativos y comerciales (ISACA, 2018; Martínez-Echevarría et al., 2025)."
        ),
        (
            "Relación con otras áreas",
            "Transaccional, distante y fragmentada en silos departamentales («proveedor técnico interno»). Se caracterizaba por una brecha "
            "lingüística profunda: TI respondía con jergas técnicas incomprensibles para Finanzas, Ventas o Talento Humano, generando desconfianza, "
            "cuellos de botella y largos tiempos de espera ante cualquier solicitud de servicio (Paniagua Hernández, 2024).",
            "Colaboración transversal, consultoría interna y co-creación permanente de soluciones. TI conforma equipos multidisciplinarios ágiles "
            "(BizDevOps) con las áreas de negocio, maneja el lenguaje de rentabilidad financiera y retorno de inversión (ROI), y trabaja en sinergia "
            "centrada en la experiencia del cliente final (AXELOS, 2019; Rodríguez Bouza, 2024)."
        ),
        (
            "Impacto en la competitividad",
            "Marginal y circunscrito a la automatización administrativa de tareas rutinarias (mecanización de nómina o contabilidad en hojas de cálculo). "
            "La tecnología no generaba diferenciación frente a los competidores ni agregaba atributos distintivos a la propuesta de valor de la empresa "
            "en su sector económico (Laudon & Laudon, 2020).",
            "Determinante, disruptivo y sostenible. Las tecnologías digitales redefinen el modelo de negocio, permiten la toma de decisiones basada "
            "en datos en tiempo real (Big Data y Business Intelligence), reducen radicalmente los ciclos de comercialización (time-to-market) y erigen "
            "barreras de entrada defensivas ante la competencia (Campoverde & Berríos Rivas, 2024; Orizaga Trejo & Cruz Herrera, 2025)."
        )
    ]

    tbl2 = doc.add_table(rows=len(t2_rows) + 1, cols=3)
    tbl2.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl2.autofit = False

    col_widths_t2 = [Inches(1.4), Inches(2.3), Inches(2.3)]
    for row in tbl2.rows:
        for idx, width in enumerate(col_widths_t2):
            row.cells[idx].width = width

    for idx, header_text in enumerate(t2_headers):
        cell = tbl2.cell(0, idx)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        run = p.add_run(header_text)
        run.bold = True
        run.font.name = "Calibri"
        run.font.size = Pt(9.5)
        run.font.color.rgb = RGBColor(255, 255, 255)

    for r_idx, (col0, col1, col2) in enumerate(t2_rows):
        row = tbl2.rows[r_idx + 1]
        
        p0 = row.cells[0].paragraphs[0]
        p0.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p0.paragraph_format.space_before = Pt(2)
        p0.paragraph_format.space_after = Pt(2)
        r0 = p0.add_run(col0)
        r0.bold = True
        r0.font.name = "Calibri"
        r0.font.size = Pt(9.5)
        r0.font.color.rgb = COLOR_PRIMARY
        
        p1 = row.cells[1].paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p1.paragraph_format.line_spacing = 1.15
        p1.paragraph_format.space_before = Pt(2)
        p1.paragraph_format.space_after = Pt(2)
        r1 = p1.add_run(col1)
        r1.font.name = "Calibri"
        r1.font.size = Pt(9)
        r1.font.color.rgb = COLOR_TEXT

        p2 = row.cells[2].paragraphs[0]
        p2.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p2.paragraph_format.line_spacing = 1.15
        p2.paragraph_format.space_before = Pt(2)
        p2.paragraph_format.space_after = Pt(2)
        r2 = p2.add_run(col2)
        r2.font.name = "Calibri"
        r2.font.size = Pt(9)
        r2.font.color.rgb = COLOR_TEXT

    apply_table_apa_borders(tbl2, header_bg="1E3A8A", zebra_bg="F8FAFC")

    p_t2_note = doc.add_paragraph()
    p_t2_note.paragraph_format.space_before = Pt(4)
    p_t2_note.paragraph_format.space_after = Pt(14)
    r_t2_note_lbl = p_t2_note.add_run("Nota. ")
    r_t2_note_lbl.italic = True
    r_t2_note_lbl.font.size = Pt(8.5)
    r_t2_note_lbl.font.color.rgb = COLOR_MUTED
    r_t2_note_txt = p_t2_note.add_run(
        "Análisis comparativo adaptado a partir de los marcos teóricos de Henderson y Venkatraman (1993), "
        "Weill y Ross (2004), Crue-TIC (2016) y Rodríguez Bouza (2024)."
    )
    r_t2_note_txt.font.size = Pt(8.5)
    r_t2_note_txt.font.color.rgb = COLOR_MUTED

    doc.add_page_break()

    # INSERCIÓN DE RECURSO MULTIMEDIA: FIGURA 1
    p_f1_num = doc.add_paragraph()
    p_f1_num.paragraph_format.space_before = Pt(6)
    p_f1_num.paragraph_format.space_after = Pt(1)
    p_f1_num.paragraph_format.keep_with_next = True
    r_f1_num = p_f1_num.add_run("Figura 1")
    r_f1_num.bold = True
    r_f1_num.font.size = Pt(10)
    r_f1_num.font.color.rgb = COLOR_PRIMARY

    p_f1_title = doc.add_paragraph()
    p_f1_title.paragraph_format.space_after = Pt(6)
    p_f1_title.paragraph_format.keep_with_next = True
    r_f1_title = p_f1_title.add_run("Modelo Integrado de Alineamiento Estratégico y Gobierno de TI")
    r_f1_title.italic = True
    r_f1_title.font.size = Pt(10)
    r_f1_title.font.color.rgb = COLOR_TEXT

    p_img1 = doc.add_paragraph()
    p_img1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img1.paragraph_format.space_after = Pt(4)
    p_img1.paragraph_format.keep_with_next = True
    img1_path = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI\Tareas\assets\figura1_alineamiento.png"
    if os.path.exists(img1_path):
        run_img1 = p_img1.add_run()
        run_img1.add_picture(img1_path, width=Inches(6.0))

    p_f1_note = doc.add_paragraph()
    p_f1_note.paragraph_format.space_before = Pt(2)
    p_f1_note.paragraph_format.space_after = Pt(16)
    r_f1_note_lbl = p_f1_note.add_run("Nota. ")
    r_f1_note_lbl.italic = True
    r_f1_note_lbl.font.size = Pt(8.5)
    r_f1_note_lbl.font.color.rgb = COLOR_MUTED
    r_f1_note_txt = p_f1_note.add_run(
        "Esquema conceptual adaptado del Strategic Alignment Model (SAM) de Henderson y Venkatraman (1993) "
        "y los objetivos de gobierno y gestión del marco COBIT 2019 de ISACA (2018)."
    )
    r_f1_note_txt.font.size = Pt(8.5)
    r_f1_note_txt.font.color.rgb = COLOR_MUTED

    # =========================================================================
    # ACTIVIDAD 3: APLICACIÓN PRÁCTICA – DIAGNÓSTICO Y PROPUESTA
    # =========================================================================
    h1_act3 = doc.add_heading("4. Actividad 3: Aplicación Práctica – Diagnóstico y Propuesta en Escenario Empresarial", level=1)
    h1_act3.paragraph_format.space_before = Pt(12)
    h1_act3.paragraph_format.space_after = Pt(8)
    h1_act3.runs[0].font.name = "Calibri"
    h1_act3.runs[0].font.size = Pt(13)
    h1_act3.runs[0].bold = True
    h1_act3.runs[0].font.color.rgb = COLOR_PRIMARY

    tbl_esc = doc.add_table(rows=1, cols=1)
    tbl_esc.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell_esc = tbl_esc.cell(0, 0)
    cell_esc.width = Inches(6.0)
    set_cell_shading(cell_esc, "F1F5F9")
    set_cell_margins(cell_esc, top=120, bottom=120, left=180, right=180)
    
    tbl_esc_pr = tbl_esc._tbl.tblPr
    borders_esc = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'  <w:top w:val="none"/>'
        f'  <w:bottom w:val="none"/>'
        f'  <w:left w:val="single" w:sz="18" w:space="0" w:color="1E3A8A"/>'
        f'  <w:right w:val="none"/>'
        f'</w:tblBorders>'
    )
    tbl_esc_pr.append(borders_esc)

    p_esc = cell_esc.paragraphs[0]
    p_esc.paragraph_format.space_after = Pt(0)
    p_esc.paragraph_format.line_spacing = 1.15
    r_esc_title = p_esc.add_run("Escenario Práctico Asignado:\n")
    r_esc_title.bold = True
    r_esc_title.font.size = Pt(10)
    r_esc_title.font.color.rgb = COLOR_PRIMARY
    r_esc_txt = p_esc.add_run(
        "«Imagine que usted es el nuevo jefe de Tecnología en una empresa que aún usa papel para sus procesos administrativos.»\n"
        "A continuación, se desarrollan con rigor analítico y profundidad reflexiva las tres preguntas de aplicación formuladas, "
        "estructuradas en párrafos integrales y fundamentadas teóricamente conforme a la rúbrica de evaluación:"
    )
    r_esc_txt.font.size = Pt(9.5)
    r_esc_txt.font.color.rgb = COLOR_TEXT

    p_spacer = doc.add_paragraph()
    p_spacer.paragraph_format.space_before = Pt(6)
    p_spacer.paragraph_format.space_after = Pt(0)

    # PREGUNTA 1
    h2_p1 = doc.add_heading("• Aspectos a evaluar para realizar el diagnóstico inicial del área de TI", level=2)
    h2_p1.paragraph_format.space_before = Pt(8)
    h2_p1.paragraph_format.space_after = Pt(4)
    h2_p1.paragraph_format.keep_with_next = True
    h2_p1.runs[0].font.name = "Calibri"
    h2_p1.runs[0].font.size = Pt(11)
    h2_p1.runs[0].bold = True
    h2_p1.runs[0].font.color.rgb = COLOR_PRIMARY

    p_resp1 = doc.add_paragraph()
    p_resp1.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_resp1.paragraph_format.line_spacing = 1.25
    p_resp1.paragraph_format.space_after = Pt(12)
    p_resp1.add_run(
        "Al asumir la jefatura de Tecnología en una organización cuya operación administrativa reposa en soporte de papel físico, "
        "el diagnóstico inicial debe abordarse bajo un enfoque sistémico e integrador fundamentado en el marco COBIT 2019 (ISACA, 2018), "
        "articulando cuatro dimensiones críticas de evaluación. En primer lugar, es indispensable realizar un relevamiento exhaustivo de los "
        "procesos de negocio y flujos documentales analógicos (compras, facturación, contratación, aprobaciones de pago y correspondencia interna), "
        "mapeando los tiempos de ciclo, puntos de estrangulamiento operativo, duplicidad de esfuerzos y los costos ocultos vinculados al almacenamiento "
        "físico, insumos de impresión y manipulación manual (Pérez, 2025). En segundo lugar, se debe auditar el estado real de la infraestructura tecnológica "
        "existente (antigüedad del hardware, topología y ancho de banda de la red LAN/WAN, estabilidad de la conexión a Internet, seguridad perimetral "
        "y capacidad de procesamiento de servidores o estaciones de trabajo), determinando su aptitud técnica para migrar hacia plataformas digitales "
        "en la nube sin generar cuellos de botella de conectividad (Laudon & Laudon, 2020). En tercer lugar, resulta mandatorio evaluar el perfil de "
        "competencias digitales, el índice de alfabetización tecnológica y el grado de receptividad cultural al cambio por parte de los colaboradores "
        "y líderes de área, identificando focos de resistencia que puedan comprometer la adopción de nuevas herramientas (Paniagua Hernández, 2024). "
        "Finalmente, se debe ejecutar un análisis riguroso de riesgos de seguridad de la información y cumplimiento normativo, diagnosticando la "
        "vulnerabilidad del archivo en papel ante siniestros físicos (incendios, humedad, robo), extravío de expedientes, falta de pistas de auditoría "
        "y violaciones a la privacidad de datos personales de clientes y empleados (Martínez-Echevarría et al., 2025). La consolidación de estos hallazgos "
        "en una matriz FODA tecnológica permitirá dimensionar la brecha digital existente y formular un plan de modernización con retorno de inversión comprobable."
    )

    # PREGUNTA 2
    h2_p2 = doc.add_heading("• Justificación ante la gerencia sobre la necesidad de alinear las TI con los objetivos empresariales", level=2)
    h2_p2.paragraph_format.space_before = Pt(8)
    h2_p2.paragraph_format.space_after = Pt(4)
    h2_p2.paragraph_format.keep_with_next = True
    h2_p2.runs[0].font.name = "Calibri"
    h2_p2.runs[0].font.size = Pt(11)
    h2_p2.runs[0].bold = True
    h2_p2.runs[0].font.color.rgb = COLOR_PRIMARY

    p_resp2 = doc.add_paragraph()
    p_resp2.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_resp2.paragraph_format.line_spacing = 1.25
    p_resp2.paragraph_format.space_after = Pt(12)
    p_resp2.add_run(
        "Para convencer y movilizar a la alta gerencia sobre la necesidad inaplazable de alinear las Tecnologías de la Información con las metas "
        "del negocio, es indispensable abandonar la jerga exclusivamente técnica y estructurar la comunicación mediante un caso de negocio "
        "fundamentado en métricas de rentabilidad financiera, eficiencia operativa y mitigación del riesgo corporativo (Henderson & Venkatraman, 1993; "
        "Rodríguez Bouza, 2024). Se debe demostrar cuantitativamente que la permanencia de procesos basados en papel no es una simple costumbre "
        "administrativa inocua, sino una fuga permanente de liquidez que ralentiza el servicio al cliente, encarece la gestión documental "
        "en más de un 40% respecto a estándares digitales y expone a la empresa a contingencias legales catastróficas por pérdida de registros o incumplimiento "
        "tributario y laboral (Pérez, 2025). Al adoptar un marco de Gobierno de TI conforme a COBIT 2019 (ISACA, 2018), se evidencia que la tecnología deja "
        "de ser un gasto improductivo para constituirse en un multiplicador del Retorno de la Inversión (ROI) y en la palanca habilitadora que materializará "
        "las prioridades de la junta directiva: reducción de costos operativos, aceleración del ciclo de ventas mediante facturación electrónica instantánea "
        "y acceso en tiempo real a tableros de control directivo para la toma de decisiones informadas (Crue-TIC, 2016; Weill & Ross, 2004). En consecuencia, "
        "alinear TI con la estrategia global garantiza que cada dólar destinado a tecnología impulse la ventaja competitiva, fortalezca la reputación corporativa "
        "y garantice la viabilidad económica sostenible de la organización en su sector (Martínez-Echevarría et al., 2025)."
    )

    # PREGUNTA 3
    h2_p3 = doc.add_heading("• Propuesta de tres acciones tecnológicas para el crecimiento estratégico empresarial", level=2)
    h2_p3.paragraph_format.space_before = Pt(8)
    h2_p3.paragraph_format.space_after = Pt(4)
    h2_p3.paragraph_format.keep_with_next = True
    h2_p3.runs[0].font.name = "Calibri"
    h2_p3.runs[0].font.size = Pt(11)
    h2_p3.runs[0].bold = True
    h2_p3.runs[0].font.color.rgb = COLOR_PRIMARY

    p_resp3 = doc.add_paragraph()
    p_resp3.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_resp3.paragraph_format.line_spacing = 1.25
    p_resp3.paragraph_format.space_after = Pt(14)
    p_resp3.add_run(
        "Con el propósito de dinamizar el crecimiento estratégico, erradicar la ineficiencia del papel e insertar a la organización en una dinámica "
        "competitiva digital, se proponen tres acciones tecnológicas jerarquizadas, escalables y de alto impacto operacional: en primer término, "
        "la implementación de un Sistema de Gestión Documental Electrónico (EDMS) articulado con un motor de Gestión de Procesos de Negocio (BPM) "
        "en entorno Cloud y dotado de firma electrónica certificada (Orizaga Trejo & Cruz Herrera, 2025), lo cual desmaterializará los trámites administrativos, "
        "otorgará validez jurídica a los archivos digitales, estandarizará los flujos de autorización y reducirá los tiempos de aprobación documental de días "
        "a escasos minutos; en segundo término, el despliegue de un Sistema de Planificación de Recursos Empresariales (ERP) modular basado en Software as a Service (SaaS), "
        "que centralice e integre en tiempo real los módulos de compras, inventarios, finanzas, facturación electrónica y recursos humanos, complementado "
        "con módulos de Inteligencia de Negocios (Business Intelligence) para la generación de analítica de datos visual que suprima definitivamente los silos "
        "de información y guíe las decisiones de la dirección comercial (Campoverde & Berríos Rivas, 2024; Laudon & Laudon, 2020); y en tercer término, "
        "el establecimiento de una Política Integral de Ciberseguridad, Gobierno de Datos y Continuidad Operativa (BCP/DRP) bajo estándares de ISO/IEC 27001 "
        "e ITIL 4 (AXELOS, 2019), incorporando almacenamiento redundante y copias de seguridad inmutables en la nube, autenticación de doble factor "
        "y un programa continuo de capacitación y concientización en ciberhigiene para todo el personal, asegurando la salvaguarda de la propiedad intelectual, "
        "la resiliencia ante contingencias y la confianza plena de clientes y socios comerciales (Martínez-Echevarría et al., 2025; Rodríguez Bouza, 2024)."
    )

    # FIGURA 2 (ROADMAP)
    p_f2_num = doc.add_paragraph()
    p_f2_num.paragraph_format.space_before = Pt(8)
    p_f2_num.paragraph_format.space_after = Pt(1)
    p_f2_num.paragraph_format.keep_with_next = True
    r_f2_num = p_f2_num.add_run("Figura 2")
    r_f2_num.bold = True
    r_f2_num.font.size = Pt(10)
    r_f2_num.font.color.rgb = COLOR_PRIMARY

    p_f2_title = doc.add_paragraph()
    p_f2_title.paragraph_format.space_after = Pt(6)
    p_f2_title.paragraph_format.keep_with_next = True
    r_f2_title = p_f2_title.add_run("Hoja de Ruta Tecnológica: De Procesos en Papel a la Transformación Digital")
    r_f2_title.italic = True
    r_f2_title.font.size = Pt(10)
    r_f2_title.font.color.rgb = COLOR_TEXT

    p_img2 = doc.add_paragraph()
    p_img2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img2.paragraph_format.space_after = Pt(4)
    p_img2.paragraph_format.keep_with_next = True
    img2_path = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI\Tareas\assets\figura2_roadmap.png"
    if os.path.exists(img2_path):
        run_img2 = p_img2.add_run()
        run_img2.add_picture(img2_path, width=Inches(6.0))

    p_f2_note = doc.add_paragraph()
    p_f2_note.paragraph_format.space_before = Pt(2)
    p_f2_note.paragraph_format.space_after = Pt(16)
    r_f2_note_lbl = p_f2_note.add_run("Nota. ")
    r_f2_note_lbl.italic = True
    r_f2_note_lbl.font.size = Pt(8.5)
    r_f2_note_lbl.font.color.rgb = COLOR_MUTED
    r_f2_note_txt = p_f2_note.add_run(
        "Plan secuencial de modernización por fases propuesto para la transición hacia una empresa digital sostenible, "
        "integrando marcos de ITIL 4 (AXELOS, 2019) y gestión de cambio organizacional (Rodríguez Bouza, 2024)."
    )
    r_f2_note_txt.font.size = Pt(8.5)
    r_f2_note_txt.font.color.rgb = COLOR_MUTED

    # =========================================================================
    # SECCIÓN: CONCLUSIONES Y REFLEXIONES ESTRATÉGICAS
    # =========================================================================
    h1_conc = doc.add_heading("5. Conclusiones", level=1)
    h1_conc.paragraph_format.space_before = Pt(10)
    h1_conc.paragraph_format.space_after = Pt(8)
    h1_conc.paragraph_format.keep_with_next = True
    h1_conc.runs[0].font.name = "Calibri"
    h1_conc.runs[0].font.size = Pt(13)
    h1_conc.runs[0].bold = True
    h1_conc.runs[0].font.color.rgb = COLOR_PRIMARY

    def add_conclusion_bullet(text_bold, text_rest):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.2
        p.paragraph_format.space_after = Pt(8)
        r_bullet = p.add_run("• ")
        r_bullet.bold = True
        r_bullet.font.color.rgb = COLOR_PRIMARY
        r_b = p.add_run(text_bold + " ")
        r_b.bold = True
        r_b.font.color.rgb = COLOR_PRIMARY
        r_r = p.add_run(text_rest)
        r_r.font.color.rgb = COLOR_TEXT

    add_conclusion_bullet(
        "Reconfiguración del liderazgo tecnológico:",
        "La Gerencia de TI moderna ha dejado de ser un área de soporte operativo y mantenimiento correctivo para transformarse "
        "en un socio co-estratégico del negocio. Su efectividad se mide por la capacidad de habilitar nuevos modelos de ingresos, "
        "optimizar la experiencia del usuario y mitigar riesgos normativos y de seguridad corporativa (ISACA, 2018; Weill & Ross, 2004)."
    )
    add_conclusion_bullet(
        "Alineamiento estratégico como generador de valor:",
        "La sincronización formal entre los objetivos empresariales y los planes tecnológicos (modelo SAM de Henderson & Venkatraman) "
        "evita la desarticulación presupuestaria y convierte las inversiones en TI en palancas cuantificables de rentabilidad (ROI), "
        "productividad y agilidad ante los cambios del mercado (Pérez, 2025; Rodríguez Bouza, 2024)."
    )
    add_conclusion_bullet(
        "Superación del paradigma del papel hacia la gobernanza digital:",
        "La sustitución de los procesos analógicos por plataformas digitales integradas (EDMS, BPM, ERP Cloud) no es una mera actualización "
        "técnica, sino una transformación cultural profunda que dota a la empresa de trazabilidad, seguridad probatoria y analítica de datos en tiempo real, "
        "fundamentando ventajas competitivas sostenibles e inmutables (Campoverde & Berríos Rivas, 2024; Martínez-Echevarría et al., 2025)."
    )

    doc.add_page_break()

    # =========================================================================
    # SECCIÓN: REFERENCIAS BIBLIOGRÁFICAS (Normas APA 7ma Edición)
    # =========================================================================
    p_ref_title = doc.add_paragraph()
    p_ref_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_ref_title.paragraph_format.space_before = Pt(12)
    p_ref_title.paragraph_format.space_after = Pt(16)
    r_ref_title = p_ref_title.add_run("Referencias")
    r_ref_title.bold = True
    r_ref_title.font.name = "Calibri"
    r_ref_title.font.size = Pt(14)
    r_ref_title.font.color.rgb = COLOR_PRIMARY

    references = [
        (
            "AXELOS.",
            " (2019). ",
            "ITIL Foundation: ITIL 4 Edition",
            ". TSO (The Stationery Office)."
        ),
        (
            "Campoverde, O. D., & Berríos Rivas, A. T.",
            " (2024). ",
            "Tecnologías de la información y comunicación (TIC)",
            " (1.ª ed.). Instituto Superior Tecnológico Tecnoecuatoriano ISTTE / e-Libro. https://elibro.net/es/ereader/uniandesecuador/281598/"
        ),
        (
            "Crue-TIC.",
            " (2016). ",
            "¿Qué es el gobierno de las TI?",
            " Crue Universidades Españolas. https://tic.crue.org/wp-content/uploads/2016/07/capitulo3.pdf"
        ),
        (
            "Henderson, J. C., & Venkatraman, N.",
            " (1993). Strategic alignment: Leveraging information technology for transforming organizations. ",
            "IBM Systems Journal",
            ", 32(1), 4–16. https://doi.org/10.1147/sj.382.0472"
        ),
        (
            "ISACA.",
            " (2018). ",
            "COBIT 2019 Framework: Governance and Management Objectives",
            ". Information Systems Audit and Control Association."
        ),
        (
            "Laudon, K. C., & Laudon, J. P.",
            " (2020). ",
            "Sistemas de información gerencial",
            " (16.ª ed.). Pearson Educación."
        ),
        (
            "Martínez-Echevarría y García de Dueñas, A., González Sánchez, S., & Bethencourt Rodríguez, G.",
            " (2025). ",
            "Gobierno corporativo sostenible: regulación vs. mercado",
            ". LA LEY Soluciones Legales S.A. https://elibro.net/es/lc/uniandesecuador/titulos/285436/"
        ),
        (
            "NUC University - División Online.",
            " (2021, 15 de septiembre). ",
            "Gerencia de proyectos de tecnologías de la información",
            " [Video]. YouTube. https://www.youtube.com/watch?v=TFcu5lknu6Q"
        ),
        (
            "Orizaga Trejo, J. A., & Cruz Herrera, M. H.",
            " (2025). ",
            "Procesos tecnológicos e innovación: una mirada académica, ética y responsable",
            " (1.ª ed.). Academia Mexicana de Investigación y Docencia en Innovación (AMIDI) / e-Libro. https://elibro.net/es/ereader/uniandesecuador/280268"
        ),
        (
            "Paniagua Hernández, M.",
            " (2024). ",
            "Organización empresarial",
            " (1.ª ed.). Grupo Editorial Éxodo / e-Libro. https://elibro.net/es/ereader/uniandesecuador/275772"
        ),
        (
            "Pérez, D.",
            " (2025). ",
            "Domina la gestión de tu negocio",
            " (1.ª ed.). Editorial Tébar Flores / e-Libro. https://elibro.net/es/ereader/uniandesecuador/281332"
        ),
        (
            "Rodríguez Bouza, B.",
            " (2024). ",
            "Estrategia 360: qué diferencia a las empresas que triunfan de las que quiebran",
            ". Marcombo / e-Libro. https://elibro.net/es/lc/uniandesecuador/titulos/281738/"
        ),
        (
            "Weill, P., & Ross, J. W.",
            " (2004). ",
            "IT Governance: How Top Performers Manage IT Decision Rights for Superior Results",
            ". Harvard Business Review Press."
        )
    ]

    for authors, year_text, title, publication in references:
        p_ref = doc.add_paragraph()
        p_ref.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_ref.paragraph_format.line_spacing = 1.2
        p_ref.paragraph_format.space_after = Pt(8)
        
        p_ref.paragraph_format.left_indent = Inches(0.5)
        p_ref.paragraph_format.first_line_indent = Inches(-0.5)
        
        r_auth = p_ref.add_run(authors)
        r_auth.font.name = "Calibri"
        r_auth.font.size = Pt(10)
        r_auth.font.color.rgb = COLOR_TEXT
        
        r_year = p_ref.add_run(year_text)
        r_year.font.name = "Calibri"
        r_year.font.size = Pt(10)
        r_year.font.color.rgb = COLOR_TEXT
        
        r_title = p_ref.add_run(title)
        r_title.italic = True
        r_title.font.name = "Calibri"
        r_title.font.size = Pt(10)
        r_title.font.color.rgb = COLOR_TEXT
        
        r_pub = p_ref.add_run(publication)
        r_pub.font.name = "Calibri"
        r_pub.font.size = Pt(10)
        r_pub.font.color.rgb = COLOR_TEXT

    doc.save(docx_path)
    print(f"Documento DOCX base guardado en: {docx_path}")

def post_process_pdf_with_official_template(pdf_raw_path, pdf_final_path):
    """
    Aplica el fondo gráfico exacto de la plantilla oficial de UNIANDES:
    - Página 1: Fondo oficial de portada (águila andina + franja azul + logo top-left)
    - Páginas 2 a fin: Fondo institucional de cuerpo (marca de agua poligonal geométrica + logo inferior)
    """
    doc = fitz.open(pdf_raw_path)
    
    composite_cover_path = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI\Tareas\template_assets\cover_composite_clean.png"
    bg_body = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI\Tareas\template_assets\page_2_img_0.jpeg"
    
    for i, page in enumerate(doc):
        if i == 0:
            page.insert_image(page.rect, filename=composite_cover_path, overlay=False)
        else:
            page.insert_image(page.rect, filename=bg_body, overlay=False)
            
    doc.save(pdf_final_path)
    print(f"PDF Oficial UNIANDES generado con éxito en: {pdf_final_path}")

if __name__ == "__main__":
    import win32com.client
    
    base_dir = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI\Tareas"
    docx_file = os.path.join(base_dir, "Taller_1.1_Gobierno_TI_Renato_Ricaurte.docx")
    temp_pdf = os.path.join(base_dir, "temp_raw.pdf")
    final_pdf = os.path.join(base_dir, "Taller_1.1_Gobierno_TI_Renato_Ricaurte.pdf")
    
    print("1. Creando documento DOCX con plantilla oficial...")
    create_official_docx(docx_file)
    
    print("2. Convirtiendo a PDF mediante Word COM...")
    word = win32com.client.Dispatch("Word.Application")
    word.Visible = False
    try:
        doc_w = word.Documents.Open(os.path.abspath(docx_file))
        doc_w.SaveAs(os.path.abspath(temp_pdf), FileFormat=17)
        doc_w.Close()
    finally:
        word.Quit()
        
    print("3. Aplicando diseño gráfico oficial de UNIANDES al PDF...")
    post_process_pdf_with_official_template(temp_pdf, final_pdf)
    
    if os.path.exists(temp_pdf):
        os.remove(temp_pdf)
    print("Proceso completado al 100%.")
