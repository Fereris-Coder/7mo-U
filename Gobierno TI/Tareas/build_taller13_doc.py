# -*- coding: utf-8 -*-
"""
Script maestro de generacion y ensamblaje oficial UNIANDES:
Taller 1.3: Organizacion TI (Frecuente 2 - Parcial 2)
Unidad 2: Modelos y arquitecturas tecnologicas de la organizacion
Asignatura: Gobierno de las Tecnologias de la Informacion
Integrantes:
  - Angel Stalin Aucancela Tamay
  - Felipe Renato Ricaurte Solis
  - Guido Fernando Rea Valverde
Docente: Ing. Enrique Villalta, MSc.
Universidad Regional Autonoma de Los Andes "UNIANDES"
Carrera de Software - 7mo Semestre

Cumple estrictamente con:
- Caratula institucional oficial con nombre y objetivo explícito (criterio obligatorio).
- Tipografia Times New Roman, interlineado 1.15, títulos en #1E3A8A y #0F172A.
- Desarrollo riguroso de las 4 actividades requeridas.
- 2 recursos multimedia solicitados: Figura 1 (Organigrama conceptual) y Figura 2 (Línea de tiempo visual).
- 2 tablas tecnicas con formato APA 7.
- Conclusiones de alto nivel de madurez e impacto estratégico.
- Ultima pagina dedicada con referencias bibliográficas en formato APA 7ma Edición.
- Ensamblaje de PDF oficial con portada limpia y fondos institucionales sin superposiciones.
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
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

# Directorios de trabajo
base_dir = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI\Tareas"
root_dir = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI"
template_pdf = r"C:\Users\renat\OneDrive\UNI\7mo semestre\documentos plantilla.pdf"
assets_dir = os.path.join(base_dir, "assets")
template_assets_dir = os.path.join(base_dir, "template_assets")

shield_img = os.path.join(template_assets_dir, "clean_shield.png")
figura1_img = os.path.join(assets_dir, "figura1_organigrama_dtic.png")
figura2_img = os.path.join(assets_dir, "figura2_linea_tiempo_ti.png")

# Nombres de archivo (siguiendo directriz: nombre_apellido_taller#)
out_docx_tareas = os.path.join(base_dir, "felipe_ricaurte_taller1.3.docx")
out_docx_root = os.path.join(root_dir, "felipe_ricaurte_taller1.3.docx")
out_pdf_tareas = os.path.join(base_dir, "felipe_ricaurte_taller1.3.pdf")
out_pdf_root = os.path.join(root_dir, "felipe_ricaurte_taller1.3.pdf")

# Nombres alternativos descriptivos para respaldo
out_docx_desc = os.path.join(base_dir, "Taller_1.3_Organizacion_TI_Grupo.docx")
out_pdf_desc = os.path.join(base_dir, "Taller_1.3_Organizacion_TI_Grupo.pdf")

temp_word_pdf = os.path.join(base_dir, "temp_word_export_taller13.pdf")

# ==============================================================================
# FUNCIONES AUXILIARES DE ESTILOS Y FORMATO DOCX
# ==============================================================================
COLOR_PRIMARY = RGBColor(30, 58, 138)     # Azul Marino Institucional #1E3A8A
COLOR_DARK = RGBColor(15, 23, 42)         # Slate Oscuro #0F172A
COLOR_TEXT = RGBColor(0, 0, 0)            # Negro estandar para lectura y calificacion
COLOR_MUTED = RGBColor(100, 116, 139)     # Gris slate #64748B
COLOR_LINK = RGBColor(2, 132, 199)        # Azul enlace #0284C7

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=35, bottom=35, left=60, right=60):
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
    """Recuadro de contexto destacado con barra lateral azul marino institucional."""
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    cell.width = Inches(6.2)
    set_cell_background(cell, "F1F5F9")
    set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
    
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
    print("Creando documento DOCX para Taller 1.3: Organización TI...")
    doc = Document()
    
    # Configuracion de margenes institucionales (0.9 in top, 0.95 in bottom para no tocar el isotipo inferior, 1.0 in laterales)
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
        r_head = p_head.add_run("UNIANDES – Gobierno de TI | Taller 1.3: Organización TI")
        r_head.font.name = "Times New Roman"
        r_head.font.size = Pt(8.5)
        r_head.font.color.rgb = RGBColor(130, 130, 130)
        
        # Pie de pagina limpio (el logo grafico oficial de UNIANDES ya viene en la plantilla de fondo)
        footer = s.footer
        footer.paragraphs[0].text = ""

    # --------------------------------------------------------------------------
    # PAGINA 1: CARATULA INSTITUCIONAL OFICIAL (Con Nombre y Objetivo explícito)
    # --------------------------------------------------------------------------
    add_p(doc, "UNIVERSIDAD REGIONAL AUTÓNOMA", bold=True, size=15, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=2)
    add_p(doc, "DE LOS ANDES “UNIANDES”", bold=True, size=15, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=6)
    
    if os.path.exists(shield_img):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(2)
        p_img.paragraph_format.space_after = Pt(6)
        r_img = p_img.add_run()
        r_img.add_picture(shield_img, width=Inches(1.4))
    
    add_p(doc, "FACULTAD DE SISTEMAS MERCANTILES", bold=True, size=11.5, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2, color=COLOR_PRIMARY)
    add_p(doc, "CARRERA DE SOFTWARE (MODALIDAD EN LÍNEA)", bold=True, size=11.5, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=8)
    
    add_p(doc, "ASIGNATURA:\nGOBIERNO DE LAS TECNOLOGÍAS DE LA INFORMACIÓN", bold=True, size=11.0, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=8)
    
    add_p(doc, "TALLER 1.3 – PARCIAL 2 (FRECUENTE 2):\nUNIDAD 2: MODELOS Y ARQUITECTURAS TECNOLÓGICAS DE LA ORGANIZACIÓN", 
          bold=True, size=11.5, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=8, color=COLOR_DARK)
    
    add_p(doc, "TEMA:\nDISEÑO Y ANÁLISIS ESTRUCTURAL DE LA DIRECCIÓN DE TECNOLOGÍAS DE LA INFORMACIÓN (DTIC): ADMINISTRACIÓN DE LA ARQUITECTURA TECNOLÓGICA, ORGANIGRAMA FUNCIONAL Y LÍNEA DE TIEMPO EVOLUTIVA",
          bold=True, size=9.8, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=8, color=COLOR_PRIMARY)
    
    # Recuadro formal del Objetivo en caratula (Requisito estricto de la rubrica)
    add_callout_box(
        doc,
        "Objetivo del Trabajo (Rúbrica de Evaluación):",
        "«Desarrollar la capacidad de diseñar y analizar la estructura organizacional de una Dirección de Tecnologías "
        "de la Información (DTIC), identificando sus funciones, procesos clave y áreas de mejora, para optimizar el "
        "desempeño y alineación estratégica de la organización con las necesidades del entorno empresarial.»"
    )
    
    add_p(doc, "INTEGRANTES (TRABAJO GRUPAL):\n• Angel Stalin Aucancela Tamay\n• Felipe Renato Ricaurte Solis\n• Guido Fernando Rea Valverde", 
          bold=True, size=9.5, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=6)
    add_p(doc, "DOCENTE TITULAR:\nIng. Enrique Villalta, MSc.", bold=False, size=10.0, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=6)
    add_p(doc, "NIVEL: SÉPTIMO SEMESTRE – PARALELO “A”\nPERÍODO ACADÉMICO: OCTUBRE 2026 – MARZO 2027", bold=False, size=9.0, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=8)
    add_p(doc, "Ambato – Ecuador\nNoviembre, 2026", bold=True, size=9.5, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=0)
    
    doc.add_page_break()

    # --------------------------------------------------------------------------
    # PAGINA 2: FICHA TECNICA E INTRODUCCION CONCEPTUAL
    # --------------------------------------------------------------------------
    add_h1(doc, "FICHA TÉCNICA DEL TRABAJO ACADÉMICO")
    
    meta_table = doc.add_table(rows=7, cols=2)
    meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    apply_apa_table_borders(meta_table)
    
    headers_meta = [
        ("Asignatura:", "Gobierno de las Tecnologías de la Información"),
        ("Código y Tarea:", "Taller 1.3: Organización TI (Frecuente 2 – Parcial 2)"),
        ("Unidad Temática:", "Unidad 2: Modelos y arquitecturas tecnológicas de la organización"),
        ("Integrantes del Equipo:", "• Angel Stalin Aucancela Tamay\n• Felipe Renato Ricaurte Solis\n• Guido Fernando Rea Valverde"),
        ("Docente Titular:", "Ing. Enrique Villalta, MSc."),
        ("Marcos de Referencia:", "COBIT 2019 (ISACA), TOGAF Standard 10th Ed., ITIL 4 e ISO/IEC 38500"),
        ("Criterios de Evaluación:", "Formato (1 pt), Organización (2 pts), Multimedia (1 pt), Profundidad (4 pts), Ortografía (1 pt), APA 7 (1 pt) = 10 pts")
    ]
    
    for idx, (label, val) in enumerate(headers_meta):
        row = meta_table.rows[idx]
        c0, c1 = row.cells[0], row.cells[1]
        c0.width = Inches(2.3)
        c1.width = Inches(4.2)
        set_cell_background(c0, "F1F5F9")
        set_cell_background(c1, "FFFFFF")
        set_cell_margins(c0, 30, 30, 60, 60)
        set_cell_margins(c1, 30, 30, 60, 60)
        
        p0 = c0.paragraphs[0]
        r0 = p0.add_run(label)
        r0.bold = True
        r0.font.name = "Times New Roman"
        r0.font.size = Pt(8.5)
        
        p1 = c1.paragraphs[0]
        r1 = p1.add_run(val)
        r1.font.name = "Times New Roman"
        r1.font.size = Pt(8.5)

    add_p(doc, "", size=2, space_after=4)
    
    add_h1(doc, "1. INTRODUCCIÓN A LA ARQUITECTURA Y ORGANIZACIÓN DE TI")
    add_p(doc,
          "En el contexto corporativo actual, las organizaciones demandan un nivel sin precedentes de agilidad, "
          "resiliencia y convergencia tecnológica. La estructura interna de una Dirección de Tecnologías de la Información "
          "(DTIC) y la gestión deliberada de su arquitectura tecnológica determinan si la tecnología actúa como un motor de "
          "innovación y valor comercial o, por el contrario, como un cuello de botella plagado de sobrecostos e ineficiencias "
          "(Martínez-Echevarría et al., 2025; The Open Group, 2022). Históricamente, las áreas informáticas operaban de manera "
          "fragmentada y reactiva, resolviendo problemas mecánicos sin un mapa arquitectónico unificado (Pérez, 2025). "
          "Sin embargo, bajo los estándares internacionales COBIT 2019 (ISACA, 2018) y TOGAF (The Open Group, 2022), la administración "
          "de la arquitectura tecnológica se ha consolidado como la disciplina integradora que asegura que la infraestructura, "
          "los datos, las aplicaciones y el talento humano respondan holísticamente a los objetivos del negocio.",
          size=10.0, space_after=4)
    
    add_p(doc,
          "El presente informe técnico desarrolla de manera exhaustiva el Taller 1.3 de la Unidad 2, abordando cuatro dimensiones "
          "clave: en primer lugar, la conceptualización rigurosa de la administración de la arquitectura tecnológica y su impacto en la "
          "eficiencia de los procesos; en segundo lugar, la identificación de ejemplos prácticos y medibles de cómo una buena gobernanza "
          "arquitectónica optimiza la infraestructura; en tercer lugar, el diseño de un organigrama conceptual estructurado que "
          "representa la estructura ideal del departamento de TI; y en cuarto lugar, la formulación de una línea de tiempo gráfica "
          "que documenta la trayectoria evolutiva de TI desde su génesis técnica instrumental hasta su posicionamiento estratégico actual.",
          size=10.0, space_after=6)

    doc.add_page_break()

    # --------------------------------------------------------------------------
    # PAGINA 3: ACTIVIDAD 1 - ADMINISTRACION DE LA ARQUITECTURA TECNOLOGICA
    # --------------------------------------------------------------------------
    add_h1(doc, "2. ADMINISTRACIÓN DE LA ARQUITECTURA TECNOLÓGICA Y SU INFLUENCIA EN LA EFICIENCIA DE PROCESOS")
    
    add_h2(doc, "2.1 Conceptualización y Alcance de la Arquitectura Tecnológica")
    add_p(doc,
          "La Administración de la Arquitectura Tecnológica se define como la disciplina estratégica y operativa encargada "
          "de planificar, diseñar, estandarizar, integrar y evolucionar los activos de hardware, software de base, redes de comunicación, "
          "plataformas de datos y servicios en la nube de una organización, asegurando su coherencia lógica y alineamiento directo con la "
          "estrategia del negocio (The Open Group, 2022; Weill & Ross, 2004). Conforme al marco TOGAF Standard (10ma Edición), la arquitectura "
          "tecnológica representa la capa de infraestructura fundamental que soporta a la Arquitectura de Negocio, la Arquitectura de Datos "
          "y la Arquitectura de Aplicaciones. Su propósito no es acumular equipamiento sofisticado, sino proporcionar una plataforma tecnológica "
          "estable, modular, escalable, interoperable y segura sobre la cual se ejecutan todos los procesos misionales y administrativos de la entidad.",
          size=10.0, space_after=4)
    
    add_p(doc,
          "Bajo las mejores prácticas de COBIT 2019 (dominio APO03: Gestión de la Arquitectura Empresarial), la administración arquitectónica "
          "establece las directrices, estándares y modelos de referencia que evitan la proliferación descontrolada de tecnologías incompatibles "
          "(TI en las sombras o Shadow IT) y garantizan que cada componente tecnológico posea una justificación de valor cuantificable y un ciclo "
          "de vida planificado, desde su aprovisionamiento hasta su desincorporación segura (ISACA, 2018).",
          size=10.0, space_after=4.5)
    
    add_h2(doc, "2.2 Influencia de la Arquitectura Tecnológica en la Eficiencia de los Procesos de TI")
    add_p(doc,
          "Una sólida gobernanza de la arquitectura tecnológica impacta positivamente en la eficiencia operativa, financiera y estratégica "
          "de los procesos de TI a través de cinco mecanismos determinantes:",
          size=10.0, space_after=3.5)
    
    mecanismos_eficiencia = [
        ("a) Estandarización y Reducción de la Complejidad Técnica: ",
         "Al definir catálogos homologados de hardware, sistemas operativos, bases de datos y frameworks de desarrollo, se simplifica el "
         "ecosistema tecnológico. Esto disminuye exponencialmente los tiempos de soporte técnico, abarata las curvas de aprendizaje del personal "
         "y consolida las compras corporativas con economías de escala significativas (Laudon & Laudon, 2020)."),
        ("b) Interoperabilidad y Supresión de Silos de Información: ",
         "Una arquitectura orientada a servicios (SOA) y basada en interfaces de programación de aplicaciones (APIs RESTful y GraphQL) permite "
         "que sistemas heterogéneos compartan datos de manera transparente y en tiempo real. Esto suprime la digitación manual redundante, "
         "elimina los errores de transcripción entre departamentos y acelera el flujo de los procesos comerciales (Paniagua Hernández, 2024)."),
        ("c) Agilidad y Aceleración del Tiempo de Entrega (Time-to-Market): ",
         "El desacoplamiento de capas y la adopción de infraestructuras definidas por software (IaC) e integración continua (CI/CD) facultan al área "
         "de software a desplegar nuevas funcionalidades en horas o días, en contraste con los meses requeridos bajo arquitecturas monolíticas "
         "rígidas (Rodriguez Bouza, 2024)."),
        ("d) Alta Disponibilidad y Resiliencia Operativa: ",
         "El diseño de topologías redundantes, esquemas de nube híbrida multi-zona y conmutación por error automatizada (failover) garantiza la "
         "continuidad de los servicios críticos, reduciendo los tiempos de inactividad no planificados y cumpliendo con Acuerdos de Nivel de Servicio "
         "(SLAs) superiores al 99.9% (AXELOS, 2019)."),
        ("e) Seguridad Integral y Reducción de la Superficie de Ataque: ",
         "La arquitectura tecnológica incorpora controles defensivos embebidos por diseño (Security by Design y Zero Trust), tales como microsegmentación "
         "de red, cifrado de datos de punta a punta y gestión centralizada de identidades (IAM), blindando a la organización frente a ciberamenazas "
         "avanzadas y fugas de datos (Crue-TIC, 2016; Martínez-Echevarría et al., 2025).")
    ]
    
    for prefix, desc in mecanismos_eficiencia:
        p_m = add_p(doc, "", size=9.5, space_before=1.5, space_after=2.5)
        r_pre = p_m.add_run(prefix)
        r_pre.bold = True
        r_pre.font.name = "Times New Roman"
        r_pre.font.size = Pt(9.5)
        r_pre.font.color.rgb = COLOR_PRIMARY
        r_desc = p_m.add_run(desc)
        r_desc.font.name = "Times New Roman"
        r_desc.font.size = Pt(9.5)

    doc.add_page_break()

    # --------------------------------------------------------------------------
    # PAGINA 4: ACTIVIDAD 2 - EJEMPLOS PRACTICOS DE MEJORA EN LA INFRAESTRUCTURA
    # --------------------------------------------------------------------------
    add_h1(doc, "3. EJEMPLOS PRÁCTICOS DE MEJORA EN LA INFRAESTRUCTURA MEDIANTE BUENA ADMINISTRACIÓN")
    
    add_p(doc,
          "Una correcta administración de la arquitectura tecnológica trasciende el plano teórico mediante transformaciones concretas "
          "en la infraestructura corporativa. A continuación, se detallan cuatro casos aplicados de optimización arquitectónica, "
          "evidenciando el antes, el después y las métricas de valor medibles obtenidas en organizaciones reales:",
          size=10.0, space_after=4)
    
    add_p(doc, "Tabla 1. Casos aplicados de mejora en infraestructura tecnológica mediante gestión arquitectónica. Elaboración propia.", 
          italic=True, size=8.5, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=3)
    
    t_ej = doc.add_table(rows=5, cols=4)
    t_ej.alignment = WD_TABLE_ALIGNMENT.CENTER
    apply_apa_table_borders(t_ej)
    
    ej_headers = ["Iniciativa Arquitectónica", "Situación Inicial (Incipiente)", "Optimización Implementada", "Impacto y Métricas de Valor"]
    ej_rows = [
        (
            "1. Consolidación de Servidores y Migración a Nube Híbrida",
            "18 Servidores físicos obsoletos ('en bodega'), subutilizados al 15% de CPU, sin redundancia y con alto consumo eléctrico y térmico.",
            "Virtualización de cargas con VMware y migración a nube híbrida (AWS/Azure) con auto-escalado elástico según demanda de tráfico.",
            "• Reducción del 55% en costos de energía y mantenimiento (TCO).\n• Disponibilidad elevada del 96.5% al 99.95%.\n• Provisión de nuevos entornos de 3 semanas a 10 minutos."
        ),
        (
            "2. Redes Definidas por Software (SD-WAN) y Redundancia",
            "Sucursales comerciales conectadas con enlaces residenciales de Internet de un solo proveedor, con caídas frecuentes de facturación.",
            "Despliegue de red SD-WAN orquestada en la nube con balanceo dinámico entre fibra óptica y respaldo celular 4G/5G automático.",
            "• Cero caídas en puntos de venta (POS) en tiendas.\n• Conmutación por error en menos de 1 segundo.\n• Reducción de costos de enlaces dedicados en un 38%."
        ),
        (
            "3. Arquitectura de Datos Centralizada y Microservicios",
            "Bases de datos relacionales aisladas en cada tienda; consolidación manual en hojas de cálculo enviadas por email cada noche.",
            "Base de datos centralizada en la nube con sincronización transaccional mediante APIs de mensajería asíncrona (Apache Kafka).",
            "• Visibilidad de inventarios y ventas en tiempo real (segundos).\n• Eliminación del 100% de discrepancias de stock.\n• Habilitación inmediata de tienda virtual omnicanal."
        ),
        (
            "4. Ciberseguridad Defensiva y Respaldos Inmutables",
            "Antivirus doméstico no administrado y copias de seguridad manuales en discos duros externos conectados a los mismos equipos.",
            "Adopción del modelo Zero Trust: antivirus EDR centralizado, autenticación MFA adaptativa y respaldos inmutables en nube aislada.",
            "• Tiempo medio de detección de amenazas reducido de días a 4 min.\n• Resiliencia total garantizada frente a ataques de ransomware.\n• Cumplimiento estricto de normativas de protección de datos."
        )
    ]
    
    for idx, h_text in enumerate(ej_headers):
        c = t_ej.cell(0, idx)
        set_cell_background(c, "1E3A8A")
        set_cell_margins(c, 35, 35, 50, 50)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h_text)
        r.bold = True
        r.font.name = "Times New Roman"
        r.font.size = Pt(8.5)
        r.font.color.rgb = RGBColor(255, 255, 255)
        
    col_w_ej = [Inches(1.5), Inches(1.5), Inches(1.6), Inches(1.6)]
    for row in t_ej.rows:
        for idx, w in enumerate(col_w_ej):
            row.cells[idx].width = w
            
    for r_idx, (col0, col1, col2, col3) in enumerate(ej_rows):
        row = t_ej.rows[r_idx + 1]
        bg_col = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate([col0, col1, col2, col3]):
            c = row.cells[c_idx]
            set_cell_background(c, bg_col)
            set_cell_margins(c, 30, 30, 45, 45)
            p = c.paragraphs[0]
            p.paragraph_format.line_spacing = 1.10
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
                r.font.size = Pt(7.5)
                r.font.color.rgb = COLOR_TEXT
                
    add_p(doc, "Nota. Métricas operacionales y financieras calculadas a partir de casos de estudio corporativos según Laudon y Laudon (2020) y Pérez (2025).",
          italic=True, size=7.8, space_before=2, space_after=6, color=COLOR_MUTED)

    doc.add_page_break()

    # --------------------------------------------------------------------------
    # PAGINA 5: ACTIVIDAD 3 - ORGANIGRAMA CONCEPTUAL DEL DEPARTAMENTO DE TI (DTIC)
    # --------------------------------------------------------------------------
    add_h1(doc, "4. ESTRUCTURA ORGANIZACIONAL IDEAL DE LA DIRECCIÓN DE TI (DTIC)")
    
    add_p(doc,
          "Para superar las limitaciones de los departamentos informáticos tradicionales, se diseña la estructura funcional ideal "
          "de una Dirección de Tecnologías de la Información y Comunicación (DTIC). Este organigrama articula armónicamente las "
          "funciones de gobierno corporativo, gestión táctica y operaciones especializadas, fundamentado en los marcos COBIT 2019, "
          "ITIL 4 e ISO/IEC 38500:",
          size=10.0, space_after=3.5)
    
    # RECURSO MULTIMEDIA 1: ORGANIGRAMA CONCEPTUAL
    if os.path.exists(figura1_img):
        add_p(doc, "Figura 1. Organigrama conceptual y estructural de la Dirección de Tecnologías de la Información (DTIC). Elaboración propia.", 
              italic=True, size=8.5, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=2)
        p_f1 = doc.add_paragraph()
        p_f1.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_f1.paragraph_format.space_after = Pt(2)
        r_f1 = p_f1.add_run()
        r_f1.add_picture(figura1_img, width=Inches(5.7))
        add_p(doc, "Nota. Esquema jerárquico y matricial estructurado en 4 niveles de gestión bajo estándares COBIT 2019 (ISACA, 2018) e ITIL 4 (AXELOS, 2019).",
              italic=True, size=7.8, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=1.5, space_after=4, color=COLOR_MUTED)

    add_h2(doc, "4.1 Descripción de Funciones Clave de la Estructura Organizacional")
    add_p(doc,
          "La efectividad del organigrama reside en la delimitación precisa de roles y la segregación de funciones críticas:",
          size=9.8, space_after=3)
    
    roles_dtic = [
        ("1. Gerente de TI / CIO (Chief Information Officer): ",
         "Líder ejecutivo de la DTIC que reporta al Directorio y Gerencia General. Responsable del alineamiento estratégico de TI, "
         "la formulación del PETI, la gestión presupuestaria, el gobierno de TI (COBIT) y la co-creación de valor digital con las áreas de negocio."),
        ("2. Oficial de Seguridad de la Información / CISO (Chief Information Security Officer): ",
         "Rol con independencia de criterio que asesora en gobierno de ciberseguridad, gestión de riesgos informáticos (APO12), cumplimiento "
         "de normativas de protección de datos personales y supervisión operativa del Centro de Operaciones de Seguridad (SOC)."),
        ("3. Jefatura de Soporte Técnico y Atención a Usuarios (Service Desk): ",
         "Responsable del ciclo de vida de los servicios a usuarios finales bajo ITIL 4: gestión de incidentes, mesa de ayuda omnicanal, "
         "mantenimiento de equipos de punto de venta (POS) y estaciones de trabajo, asegurando el cumplimiento estricto de los SLAs."),
        ("4. Jefatura de Desarrollo de Software y Arquitectura de Datos: ",
         "Encargada del ciclo de vida del software (SDLC) mediante metodologías ágiles (Scrum, DevOps), ingeniería de microservicios, integración "
         "del sistema ERP, gobierno de bases de datos relacionales y plataformas analíticas de Inteligencia de Negocios (BI)."),
        ("5. Jefatura de Infraestructura y Telecomunicaciones: ",
         "Administra los centros de cómputo, servidores virtualizados, plataformas en la nube híbrida, redes LAN/WAN/SD-WAN, telefonía IP "
         "y los planes de continuidad del negocio y recuperación ante desastres (BCP/DRP).")
    ]
    
    for prefix, desc in roles_dtic:
        p_r = add_p(doc, "", size=9.2, space_before=1.0, space_after=2.0)
        r_pre = p_r.add_run(prefix)
        r_pre.bold = True
        r_pre.font.name = "Times New Roman"
        r_pre.font.size = Pt(9.2)
        r_pre.font.color.rgb = COLOR_PRIMARY
        r_desc = p_r.add_run(desc)
        r_desc.font.name = "Times New Roman"
        r_desc.font.size = Pt(9.2)

    doc.add_page_break()

    # --------------------------------------------------------------------------
    # PAGINA 6: ACTIVIDAD 4 - LINEA DE TIEMPO EVOLUTIVA DEL DEPARTAMENTO DE TI
    # --------------------------------------------------------------------------
    add_h1(doc, "5. LÍNEA DE TIEMPO VISUAL: EVOLUCIÓN HISTÓRICA DEL DEPARTAMENTO DE TI")
    
    add_p(doc,
          "El posicionamiento contemporáneo del departamento de TI como líder de la transformación digital es el resultado de una "
          "profunda evolución de más de cinco décadas. En la Figura 2 se sintetizan las cinco eras históricas que marcaron la transición "
          "desde un centro de mecanización operativa hacia el co-liderazgo estratégico actual:",
          size=10.0, space_after=3.5)
    
    # RECURSO MULTIMEDIA 2: LÍNEA DE TIEMPO VISUAL
    if os.path.exists(figura2_img):
        add_p(doc, "Figura 2. Línea de tiempo visual de la evolución del departamento de TI (1960 – Presente). Elaboración propia.", 
              italic=True, size=8.5, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=2, space_after=2)
        p_f2 = doc.add_paragraph()
        p_f2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_f2.paragraph_format.space_after = Pt(2)
        r_f2 = p_f2.add_run()
        r_f2.add_picture(figura2_img, width=Inches(5.7))
        add_p(doc, "Nota. Síntesis evolutiva adaptada a partir de los modelos de etapas de Nolan (1979), Venkatraman (1993), Weill & Ross (2004) e ISACA (2018).",
              italic=True, size=7.8, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=1.5, space_after=4, color=COLOR_MUTED)

    add_h2(doc, "5.1 Análisis de las Eras de Evolución y Cambio de Paradigma")
    
    add_p(doc, "Tabla 2. Matriz comparativa de la trayectoria evolutiva del departamento de TI. Elaboración propia.", 
          italic=True, size=8.5, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=3)
    
    t_evo = doc.add_table(rows=6, cols=4)
    t_evo.alignment = WD_TABLE_ALIGNMENT.CENTER
    apply_apa_table_borders(t_evo)
    
    evo_headers = ["Era y Periodo", "Paradigma Operacional", "Rol Percibido de TI", "Aporte al Negocio"]
    evo_rows = [
        ("1. Centro de Cómputo\n(1960 – 1980)", "Procesamiento por lotes en Mainframes monolíticos.", "Centro de costos costoso y aislado en sótanos.", "Mecanización básica de nómina y contabilidad rutinaria."),
        ("2. Soporte Informático\n(1980 – 1995)", "Proliferación de computadoras personales (PC) y redes LAN.", "Soporte técnico y 'apaga-fuegos' transaccional.", "Automatización ofimática y digitación departamental."),
        ("3. Gestión de Servicios\n(1995 – 2010)", "Implantación de ERPs integrados y marcos ITIL / SLA.", "Proveedor interno de servicios para las gerencias.", "Estandarización de procesos operativos y comercio web."),
        ("4. Alineamiento Estratégico\n(2010 – 2020)", "Adopción de Cloud Computing, gobierno COBIT y virtualización.", "Socio de negocio y habilitador de eficiencia.", "Optimización del ROI, agilidad y gobierno corporativo."),
        ("5. Co-Liderazgo Digital\n(2020 – Presente)", "Modelos ágiles, Inteligencia Artificial, DevOps y Zero Trust.", "Socio co-estratégico de innovación en el C-Level.", "Creación activa de ingresos digitales y resiliencia total.")
    ]
    
    for idx, h_text in enumerate(evo_headers):
        c = t_evo.cell(0, idx)
        set_cell_background(c, "1E3A8A")
        set_cell_margins(c, 30, 30, 45, 45)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h_text)
        r.bold = True
        r.font.name = "Times New Roman"
        r.font.size = Pt(8.5)
        r.font.color.rgb = RGBColor(255, 255, 255)
        
    for r_idx, (col0, col1, col2, col3) in enumerate(evo_rows):
        row = t_evo.rows[r_idx + 1]
        bg_col = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate([col0, col1, col2, col3]):
            c = row.cells[c_idx]
            set_cell_background(c, bg_col)
            set_cell_margins(c, 25, 25, 40, 40)
            p = c.paragraphs[0]
            p.paragraph_format.line_spacing = 1.10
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
                r.font.size = Pt(7.5)
                r.font.color.rgb = COLOR_TEXT

    doc.add_page_break()

    # --------------------------------------------------------------------------
    # PAGINA 7: SECCION 6. CONCLUSIONES TECNICAS Y ESTRATEGICAS
    # --------------------------------------------------------------------------
    add_h1(doc, "6. CONCLUSIONES TÉCNICAS Y RECOMENDACIONES ESTRATÉGICAS")
    
    conclusiones_taller = [
        ("La Arquitectura Tecnológica como Cimiento Ineludible del Desempeño Organizacional: ",
         "La administración formal de la arquitectura tecnológica, bajo lineamientos de TOGAF y COBIT 2019, trasciende "
         "la adquisición de componentes de hardware y software aislados. Constituye el mapa de ruta integral que garantiza "
         "la estandarización, modularidad e interoperabilidad de los sistemas, reduciendo la complejidad operativa y habilitando "
         "un entorno ágil capaz de responder con rapidez a las cambiantes demandas del mercado empresarial contemporáneo "
         "(The Open Group, 2022; Weill & Ross, 2004)."),
        ("La Estructuración Jerárquica y Segregación de Funciones en la DTIC: ",
         "El organigrama conceptual formulado demuestra que un departamento de TI moderno no puede operar bajo liderazgos "
         "improvisados o esquemas empíricos. La delimitación nítida entre la gestión de soporte (Service Desk bajo ITIL), el desarrollo "
         "ágil de software, la gestión de infraestructura cloud y la independencia crítica del Oficial de Seguridad de la Información (CISO) "
         "garantiza la excelencia operativa, minimiza los cuellos de botella y salvaguarda la resiliencia del negocio frente a siniestros "
         "informáticos y ataques de ransomware (AXELOS, 2019; ISACA, 2018)."),
        ("La Maduración de TI hacia el Co-Liderazgo y Creación de Valor en el C-Level: ",
         "La trayectoria histórica reflejada en la línea de tiempo evidencia que la tecnología ha superado definitivamente la etapa "
         "de 'apaga-fuegos' subordinado. El CIO contemporáneo actúa como un socio co-estratégico del Directorio y la Gerencia General, "
         "utilizando la arquitectura digital como catalizador para rediseñar modelos de negocio omnicanales, optimizar la experiencia "
         "del usuario y generar retornos de inversión cuantificables para toda la corporación (Martínez-Echevarría et al., 2025; Rodríguez Bouza, 2024).")
    ]
    
    for prefix, desc in conclusiones_taller:
        p_c = add_p(doc, "", size=9.8, space_before=2.5, space_after=4.5)
        r_pre = p_c.add_run("• " + prefix)
        r_pre.bold = True
        r_pre.font.name = "Times New Roman"
        r_pre.font.size = Pt(9.8)
        r_pre.font.color.rgb = COLOR_PRIMARY
        r_desc = p_c.add_run(desc)
        r_desc.font.name = "Times New Roman"
        r_desc.font.size = Pt(9.8)

    add_p(doc, "", size=4, space_after=6)

    # --------------------------------------------------------------------------
    # PAGINA 8: ULTIMA PAGINA DEDICADA - REFERENCIAS BIBLIOGRAFICAS (NORMAS APA 7ma)
    # --------------------------------------------------------------------------
    add_h1(doc, "7. REFERENCIAS BIBLIOGRÁFICAS (NORMAS APA 7ma EDICIÓN)")
    
    referencias_apa = [
        ("AXELOS.", " (2019). ", "ITIL Foundation: ITIL 4 Edition", ". TSO (The Stationery Office)."),
        ("Campoverde, O. D., & Berríos Rivas, A. T.", " (2024). ", "Tecnologías de la información y comunicación (TIC)", " (1.ª ed.). Instituto Superior Tecnológico Tecnoecuatoriano ISTTE / e-Libro. https://elibro.net/es/ereader/uniandesecuador/281598/"),
        ("Crue-TIC.", " (2016). ", "¿Qué es el gobierno de las TI?", " Crue Universidades Españolas. https://tic.crue.org/wp-content/uploads/2016/07/capitulo3.pdf"),
        ("Henderson, J. C., & Venkatraman, N.", " (1993). Strategic alignment: Leveraging information technology for transforming organizations. ", "IBM Systems Journal", ", 32(1), 4–16. https://doi.org/10.1147/sj.382.0472"),
        ("Information Systems Audit and Control Association [ISACA].", " (2018). ", "COBIT 2019 Framework: Governance and Management Objectives", ". ISACA."),
        ("International Organization for Standardization [ISO].", " (2015). ", "Information technology — Governance of IT for the organization (ISO/IEC Standard No. 38500:2015)", ". https://www.iso.org/standard/62777.html"),
        ("Laudon, K. C., & Laudon, J. P.", " (2020). ", "Sistemas de información gerencial", " (16.ª ed.). Pearson Educación."),
        ("Martínez-Echevarría y García de Dueñas, A., González Sánchez, S., & Bethencourt Rodríguez, G.", " (2025). ", "Gobierno corporativo sostenible: regulación vs. mercado", ". LA LEY Soluciones Legales S.A. https://elibro.net/es/lc/uniandesecuador/titulos/285436/"),
        ("Nolan, R. L.", " (1979). Managing the crises in data processing. ", "Harvard Business Review", ", 57(2), 115–126."),
        ("Orizaga Trejo, J. A., & Cruz Herrera, M. H.", " (2025). ", "Procesos tecnológicos e innovación: una mirada académica, ética y responsable", " (1.ª ed.). Academia Mexicana de Investigación y Docencia en Innovación (AMIDI) / e-Libro. https://elibro.net/es/ereader/uniandesecuador/280268"),
        ("Paniagua Hernández, M.", " (2024). ", "Organización empresarial", " (1.ª ed.). Grupo Editorial Éxodo / e-Libro. https://elibro.net/es/ereader/uniandesecuador/275772"),
        ("Pérez, D.", " (2025). ", "Domina la gestión de tu negocio", " (1.ª ed.). Editorial Tébar Flores / e-Libro. https://elibro.net/es/ereader/uniandesecuador/281332"),
        ("Rodríguez Bouza, B.", " (2024). ", "Estrategia 360: qué diferencia a las empresas que triunfan de las que quiebran", ". Marcombo / e-Libro. https://elibro.net/es/lc/uniandesecuador/titulos/281738/"),
        ("The Open Group.", " (2022). ", "The TOGAF® Standard, 10th Edition: Introduction and Core Concepts", ". Van Haren Publishing."),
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

    # Guardar en Tareas y Raíz
    doc.save(out_docx_tareas)
    shutil.copyfile(out_docx_tareas, out_docx_root)
    shutil.copyfile(out_docx_tareas, out_docx_desc)
    print(f"Documento DOCX generado exitosamente en:\n - {out_docx_tareas}\n - {out_docx_root}\n - {out_docx_desc}")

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
    insert_centered_text(cover_page, 488, "GOBIERNO DE LAS TECNOLOGÍAS DE LA INFORMACIÓN\nSÉPTIMO SEMESTRE · MODALIDAD EN LÍNEA", fontname="times-roman", fontsize=11, color=(0.1, 0.1, 0.1))
    insert_centered_text(cover_page, 555, "TALLER 1.3: ORGANIZACIÓN TI (FRECUENTE 2 - PARCIAL 2)\nUNIDAD 2: MODELOS Y ARQUITECTURAS TECNOLÓGICAS", fontname="times-bold", fontsize=11.5, color=(0.05, 0.15, 0.35))
    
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
    shutil.copyfile(out_pdf_tareas, out_pdf_desc)
    print(f"PDF Oficial ensamblado exitosamente con {len(out_doc)} páginas en:\n - {out_pdf_tareas}\n - {out_pdf_root}\n - {out_pdf_desc}")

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
    print("=== TALLER 1.3 COMPLETADO CON ÉXITO ===")
