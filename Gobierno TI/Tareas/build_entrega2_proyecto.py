# -*- coding: utf-8 -*-
import os, shutil
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfgen import canvas
import fitz

BASE_DIR = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI\Tareas"
ROOT_DIR = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI"
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
TEMPLATE_PDF = r"C:\Users\renat\OneDrive\UNI\7mo semestre\documentos plantilla.pdf"

FIG1 = os.path.join(ASSETS_DIR, "figura1_organigrama_lacanasta.png")
FIG2 = os.path.join(ASSETS_DIR, "figura2_evolucion_arquitectura_lacanasta.png")

DOCX_OUT = os.path.join(BASE_DIR, "GRUPO 4_Entrega2_Proyecto_GobiernoTI.docx")
PDF_OUT = os.path.join(BASE_DIR, "GRUPO 4_Entrega2_Proyecto_GobiernoTI.pdf")
TEMP_RAW_PDF = os.path.join(BASE_DIR, "temp_entrega2_raw.pdf")

# ==================== 1. CONTENIDO ESTRUCTURADO ====================

PROJECT_TITLE = (
    "DISEÑO DE UN MODELO DE GOBIERNO Y GESTIÓN DE TECNOLOGÍAS DE LA INFORMACIÓN "
    "PARA SUPERMERCADOS LA CANASTA S.A."
)
SUBTITLE_E2 = "ENTREGA 2: MODELO ORGANIZACIONAL DEL DEPARTAMENTO TI Y ADMINISTRACIÓN DE LA ARQUITECTURA TECNOLÓGICA"

ROLES_TABLE = [
    ("Unidad / Rol TI", "Función Principal (Cátedra)", "Responsabilidades Clave en Supermercados La Canasta S.A.", "Alineación COBIT / ITIL"),
    ("Gerencia de TI (CIO) y Comité TI", "Dirección y Gobierno Estratégico",
     "Lidera el Plan Estratégico de TI (PETI), gestiona el presupuesto e inversiones tecnológicas, reporta ROI al Directorio y preside el Comité de Gobierno de TI.",
     "ISO/IEC 38500 (EDM) · COBIT APO01 / APO02"),
    ("Oficial de Seguridad (CISO - Staff)", "Gobierno de Riesgos y Cumplimiento",
     "Define políticas de seguridad de la información (ISO 27001), supervisa el cumplimiento de la LOPDP (Ecuador), audita controles de acceso y lidera la respuesta ante incidentes.",
     "COBIT APO12 / APO13 · ISO/IEC 27001"),
    ("1. Centro de Atención al Usuario (Service Desk)", "Soporte Operativo y Punto Único (SPOC)",
     "Atiende incidencias y requerimientos de los 185 colaboradores en la matriz y las 6 sucursales. Gestiona soporte Nivel 1 y 2 para las 32 cajas POS bajo acuerdos de nivel de servicio (SLA).",
     "ITIL 4 Service Desk · COBIT DSS02"),
    ("2. Gestión Técnica e Infraestructura", "Diseño, Construcción y Pruebas",
     "Diseña, construye, prueba y mantiene la infraestructura física y cloud: servidores, enlaces SD-WAN, bases de datos, almacenamiento, Directorio Activo y endpoints de sucursales.",
     "COBIT BAI03 / DSS01 · TOGAF Fase D"),
    ("3. Gestión de Aplicaciones y Datos", "Ciclo de Vida del Software y Analítica",
     "Administra el ERP Cloud (inventarios, compras, contabilidad), la integración de facturación electrónica con el SRI, el futuro portal e-commerce y los tableros gerenciales de BI.",
     "COBIT BAI02 / BAI07 · TOGAF Fase C"),
    ("4. Gestión de Operaciones de TI", "Monitoreo 24/7/365 y Continuidad",
     "Supervisa diariamente la disponibilidad de servicios, ejecuta respaldos inmutables (regla 3-2-1), aplica parches controlados y opera los planes de contingencia (BCP/DRP).",
     "COBIT DSS01 / DSS04 · MEA01")
]

COMPONENTS_TABLE = [
    ("COMPONENTE", "DESCRIPCIÓN TÉCNICA EN EL PROYECTO (SUPERMERCADOS LA CANASTA S.A.)"),
    ("Hardware",
     "Reemplazo progresivo de los 2 servidores torre obsoletos (sin climatización ni UPS) por un clúster hiperconvergente de 2 nodos en rack (servidores empresariales con fuentes redundantes, almacenamiento SSD NVMe y UPS online de doble conversión) en la Matriz Ambato. Renovación escalonada de las 32 estaciones POS en las 6 sucursales con terminales industriales all-in-one, lectores omnidireccionales de códigos de barras, impresoras térmicas y micro-servidores Edge locales por tienda para garantizar continuidad operativa offline."),
    ("Software",
     "Migración desde la aplicación monolítica de ventas y las hojas de cálculo aisladas en Excel hacia un sistema ERP Cloud modular (Odoo Enterprise / SAP Business One) que unifica ventas POS, compras, contabilidad, nómina y módulo WMS de bodegas en tiempo real. Incorporación de un módulo de facturación electrónica con cola asíncrona validada ante el SRI, plataforma de mesa de ayuda (ITSM) para el Service Desk, suite colaborativa corporativa (Microsoft 365) y tableros gerenciales en Power BI."),
    ("Redes",
     "Sustitución de los enlaces residenciales sin respaldo por una arquitectura SD-WAN corporativa que interconecta la Matriz Ambato con las 6 sucursales mediante enlaces dedicados de fibra óptica primaria y respaldo automático (failover) 4G/5G LTE. Implementación de túneles VPN IPsec cifrados punto-a-multipunto, switches gestionables con segmentación estricta por VLANs (VLAN Cajas POS, VLAN Administración, VLAN Videovigilancia/IoT y VLAN Invitados) y cobertura Wi-Fi empresarial para terminales portátiles de inventario."),
    ("Base de datos",
     "Eliminación definitiva de los silos de bases de datos locales no sincronizadas mediante una base de datos relacional centralizada en la nube (PostgreSQL / SQL Server en alta disponibilidad Multi-AZ) con replicación síncrona y cifrado en reposo (AES-256) y en tránsito (TLS 1.3). Cada sucursal mantiene una réplica local ligera en el servidor Edge para facturación offline con sincronización automática hacia la base maestra, integrando además un Data Warehouse analítico para reportes de rentabilidad en segundos (eliminando la demora de 48 horas)."),
    ("Seguridad",
     "Adopción de un modelo de defensa en profundidad basado en ISO/IEC 27001 y arquitectura Zero Trust: firewalls de próxima generación (NGFW) en alta disponibilidad en Matriz y sucursales, protección de endpoints con antivirus EDR gestionado desde consola central, eliminación de contraseñas genéricas en cajas mediante autenticación individual y control de acceso basado en roles (RBAC + MFA para administradores), gestión de parches, política de respaldos inmutables 3-2-1 en nube híbrida y cumplimiento formal de la Ley Orgánica de Protección de Datos Personales (LOPDP).")
]

REFERENCES = [
    "AXELOS. (2019). ITIL Foundation: ITIL 4 Edition. TSO (The Stationery Office).",
    "Falagán, M. (2020). Arquitectura empresarial y alineación estratégica de TI. Editorial Universitaria.",
    "Henderson, J. C., & Venkatraman, N. (1993). Strategic alignment: Leveraging information technology for transforming organizations. IBM Systems Journal, 32(1), 472-484. https://doi.org/10.1147/sj.382.0472",
    "ISACA. (2018). COBIT 2019 framework: Governance and management objectives. Information Systems Audit and Control Association.",
    "ISO/IEC. (2015). Information technology — Governance of IT for the organization (ISO/IEC Standard No. 38500:2015). International Organization for Standardization.",
    "ISO/IEC. (2022). Information security, cybersecurity and privacy protection — Information security management systems — Requirements (ISO/IEC Standard No. 27001:2022). International Organization for Standardization.",
    "Limia, M., & López, X. (2024). Arquitectura de la información. Universidade de Santiago de Compostela. https://elibro.net/es/lc/uniandesecuador/",
    "Martínez-Echevarría y García de Dueñas, A., González Sánchez, S., & Bethencourt Rodríguez, G. (2025). Gobierno corporativo sostenible: regulación y mercado. LA LEY Soluciones Legales S.A. https://elibro.net/es/lc/uniandesecuador/titulos/285430/",
    "Rodríguez Bouza, B. (2024). Estrategia 360: qué diferencia a las empresas que triunfan de las que fracasan. Marcombo. https://elibro.net/es/lc/uniandesecuador/titulos/283736/",
    "The Open Group. (2022). The TOGAF® standard, 10th edition: Architecture development method (ADM). Van Haren Publishing."
]

# ==================== 2. GENERAR DOCX EDITABLE ====================

def set_cell_margins(cell, top=80, bottom=80, left=120, right=120):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_cell_shading(cell, color_hex):
    cell._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>'))

def set_table_borders(table, color="CBD5E1", sz="4"):
    borders_xml = f'''
    <w:tblBorders {nsdecls("w")}>
        <w:top w:val="single" w:sz="{sz}" w:space="0" w:color="1E3A8A"/>
        <w:bottom w:val="single" w:sz="8" w:space="0" w:color="1E3A8A"/>
        <w:insideH w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>
        <w:insideV w:val="none"/><w:left w:val="none"/><w:right w:val="none"/>
    </w:tblBorders>'''
    table._tbl.tblPr.append(parse_xml(borders_xml))

def build_docx():
    doc = docx.Document()
    for section in doc.sections:
        section.top_margin = Inches(0.85)
        section.bottom_margin = Inches(0.95)
        section.left_margin = Inches(0.95)
        section.right_margin = Inches(0.95)
        section.different_first_page_header_footer = True
        hp = section.header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hr = hp.add_run("UNIANDES – Gobierno de Tecnologías TIC | Entrega 2: Modelo Organizacional y Arquitectura TI")
        hr.font.name = "Times New Roman"
        hr.font.size = Pt(8.5)
        hr.font.color.rgb = RGBColor(100, 116, 139)
        section.footer.paragraphs[0].text = ""

    def add_center(text, size=11, bold=False, color=(15, 23, 42), space_after=6):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(space_after)
        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(size)
        r.font.bold = bold
        r.font.color.rgb = RGBColor(*color)
        return p

    def add_h1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)
        r.font.bold = True
        r.font.color.rgb = RGBColor(30, 58, 138)
        return p

    def add_h2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(7)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(10.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(15, 23, 42)
        return p

    def add_body(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.line_spacing = 1.15
        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(10)
        return p

    # PORTADA
    add_center("UNIVERSIDAD REGIONAL AUTÓNOMA DE LOS ANDES “UNIANDES”", 13, True, (30, 58, 138), 10)
    add_center("FACULTAD DE SISTEMAS MERCANTILES\nCARRERA DE SOFTWARE (MODALIDAD EN LÍNEA)", 11, True, (15, 23, 42), 14)
    add_center("GOBIERNO DE TECNOLOGÍAS TIC", 11, True, (30, 58, 138), 10)
    add_center("TÍTULO DEL PROYECTO:\n" + PROJECT_TITLE, 11.5, True, (30, 58, 138), 6)
    add_center(SUBTITLE_E2, 10, True, (51, 65, 85), 16)
    add_center("INTEGRANTES (GRUPO 4):\n• Angel Stalin Aucancela Tamay\n• Felipe Renato Ricaurte Solis\n• Guido Fernando Rea Valverde", 10.5, True, (15, 23, 42), 12)
    add_center("DOCENTE:\nIng. Enrique Villalta, MSc.", 10.5, True, (15, 23, 42), 10)
    add_center("ASIGNATURA: Gobierno de Tecnologías TIC\nCARRERA: Software – Séptimo Semestre (Paralelo “A”)", 10, False, (51, 65, 85), 14)
    add_center("Ambato – Ecuador\nNoviembre, 2026", 10, False, (51, 65, 85), 0)
    doc.add_page_break()

    # ÍNDICE + SECCIÓN 8
    add_h1("ÍNDICE")
    add_body("8. Modelo organizacional del departamento TI ................................................................................... 2")
    add_body("   8.1 Estructura organizacional (Organigrama y Explicación) ......................................................... 2")
    add_body("9. Administración de la Arquitectura Tecnológica ............................................................................. 4")
    add_body("   9.1 Evolución tecnológica .............................................................................................................. 4")
    add_body("   9.2 Componentes tecnológicos ...................................................................................................... 5")
    add_body("Referencias Bibliográficas (APA 7ma Edición) ................................................................................. 6")

    add_h1("8. MODELO ORGANIZACIONAL DEL DEPARTAMENTO TI")
    add_h2("8.1 Estructura organizacional")
    add_body(
        "A partir del diagnóstico organizacional desarrollado en la Entrega 1 para «Supermercados La Canasta S.A.» "
        "(1 matriz de distribución en Ambato, 6 sucursales comerciales, 32 cajas POS y 185 colaboradores), se determinó "
        "que la compañía opera actualmente sin una estructura formal de TI, percibiendo la informática como un área técnica "
        "reactiva desconectada de la Gerencia General. Para revertir esta brecha (nivel actual COBIT 1.1/5.0 hacia la meta "
        "3.4/5.0), se propone un Modelo Organizacional Híbrido de TI."
    )
    if os.path.exists(FIG1):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.add_run().add_picture(FIG1, width=Inches(6.4))
        add_center("Figura 1. Organigrama del Departamento de TI de Supermercados La Canasta S.A. Fuente: Elaboración propia.", 8.5, False, (71, 85, 105), 6)

    add_h2("Explicación")
    add_body(
        "Conforme señala Rodríguez Bouza (2024), el modelo de organización híbrida es el esquema más efectivo para "
        "organizaciones en expansión multisucursal, ya que combina la especialización técnica por dominio con unidades "
        "enfocadas en actividades transversales y procesos de negocio. En la estructura diseñada para Supermercados La "
        "Canasta S.A., se separa estrictamente el nivel de Gobierno (Directorio y Comité de Gobierno de TI, bajo los principios "
        "Evaluar-Dirigir-Monitorear de la norma ISO/IEC 38500) del nivel de Gestión ejecutiva (Gerencia de TI o CIO), "
        "incorporando además un Oficial de Seguridad de la Información (CISO) en posición de staff independiente para evitar "
        "conflictos de interés en auditorías y controles de ciberseguridad (ISACA, 2018)."
    )
    add_body(
        "En el nivel operativo, el departamento se articula alrededor de las cuatro funciones medulares establecidas por "
        "Martínez-Echevarría et al. (2025): (1) Centro de Atención al Usuario (Service Desk), como punto único de contacto "
        "para incidentes en cajas POS y usuarios; (2) Gestión Técnica, responsable del diseño, construcción y pruebas de "
        "servidores, redes y bases de datos; (3) Gestión de Aplicaciones, encargada del ERP Cloud, facturación electrónica SRI "
        "y analítica BI; y (4) Gestión de Operaciones de TI, enfocada en la monitorización continua 24/7/365 y recuperación "
        "ante desastres. La Tabla 1 detalla la asignación de roles y su vinculación normativa."
    )

    t1 = doc.add_table(rows=len(ROLES_TABLE), cols=4)
    t1.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t1)
    for r_idx, row_vals in enumerate(ROLES_TABLE):
        for c_idx, val in enumerate(row_vals):
            cell = t1.rows[r_idx].cells[c_idx]
            cell.text = val
            set_cell_margins(cell, 55, 55, 80, 80)
            run = cell.paragraphs[0].runs[0]
            run.font.name = "Times New Roman"
            run.font.size = Pt(8.5)
            if r_idx == 0:
                set_cell_shading(cell, "1E3A8A")
                run.font.bold = True
                run.font.color.rgb = RGBColor(255, 255, 255)
            else:
                set_cell_shading(cell, "F8FAFC" if r_idx % 2 == 1 else "FFFFFF")
                if c_idx == 0:
                    run.font.bold = True
    add_center("Tabla 1. Distribución funcional y gobernanza de roles en el Departamento de TI. Fuente: Elaboración propia.", 8.5, False, (71, 85, 105), 6)

    doc.add_page_break()

    # SECCIÓN 9
    add_h1("9. ADMINISTRACIÓN DE LA ARQUITECTURA TECNOLÓGICA")
    add_h2("9.1 Evolución tecnológica")
    add_body(
        "La administración de la arquitectura tecnológica en Supermercados La Canasta S.A. se concibe como un proceso "
        "evolutivo estructurado que permite transitar desde una operación informática artesanal hacia una plataforma híbrida "
        "gobernada, escalable y alineada con la visión empresarial (Falagán, 2020; The Open Group, 2022). Siguiendo los "
        "principios de negocio de Rodríguez Bouza (2024) —acatar leyes y regulaciones tributarias (SRI/LOPDP), maximizar "
        "beneficios, concebir el manejo de la información como responsabilidad transversal, garantizar operatividad 24/7/365 "
        "y englobar aplicaciones comunes para erradicar el re-trabajo—, la evolución tecnológica del proyecto se organiza en "
        "cuatro fases progresivas:"
    )
    add_body(
        "• Fase 1 – Soporte Técnico Empírico Inicial (2012–2018): Durante sus primeros años con dos locales en Ambato, "
        "la empresa carecía de un área de TI. La facturación se ejecutaba en computadores aislados, el inventario se controlaba "
        "en registros manuales y el mantenimiento era puramente correctivo mediante técnicos externos (madurez COBIT 0.5/5.0)."
    )
    add_body(
        "• Fase 2 – Crecimiento Fragmentado / Estado Actual (2019–2025): La expansión a 6 sucursales y 185 empleados "
        "generó una severa brecha operacional documentada en la Entrega 1: bases de datos aisladas por tienda, consolidación "
        "manual en Excel con retrasos de hasta 48 horas, dos servidores torre obsoletos sin climatización ni UPS, enlaces "
        "residenciales sin respaldo y exposición crítica a ransomware y multas del SRI (madurez COBIT 1.1/5.0)."
    )
    add_body(
        "• Fase 3 – Estandarización e Infraestructura Híbrida (2026–2027, Propuesta del Proyecto): Consolidación del "
        "modelo organizacional híbrido, despliegue de un ERP Cloud centralizado con módulo WMS, modernización de la red "
        "corporativa hacia SD-WAN redundante con VPN IPsec, adopción de arquitectura de seguridad Zero Trust y respaldos "
        "inmutables 3-2-1, y formalización de Acuerdos de Nivel de Servicio (SLA) bajo ITIL 4 (madurez meta COBIT 3.4/5.0)."
    )
    add_body(
        "• Fase 4 – Transformación Digital y Omnicanalidad (2028 en adelante): Habilitación del canal e-commerce y aplicación "
        "móvil de fidelización, integración de analítica predictiva (BI/IA) para reducir quiebres de stock por debajo del 1.5% "
        "y operación continua 24/7/365 con disponibilidad POS superior al 99.8% (madurez objetivo COBIT 4.2/5.0)."
    )

    if os.path.exists(FIG2):
        p_img2 = doc.add_paragraph()
        p_img2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img2.add_run().add_picture(FIG2, width=Inches(6.4))
        add_center("Figura 2. Evolución tecnológica y hoja de ruta arquitectónica de Supermercados La Canasta S.A. Fuente: Elaboración propia.", 8.5, False, (71, 85, 105), 6)

    doc.add_page_break()

    add_h2("9.2 Componentes tecnológicos")
    add_body(
        "Como establecen Limia y López (2024), una infraestructura de TI moderna integra componentes de hardware, "
        "software, redes, bases de datos y seguridad bajo un esquema local, en la nube o plataforma híbrida que asegure "
        "interoperabilidad y continuidad del servicio. En correspondencia directa con las brechas detectadas en la Entrega 1 "
        "para Supermercados La Canasta S.A., la Tabla 2 especifica los cinco componentes tecnológicos fundamentales de la "
        "arquitectura propuesta:"
    )

    t2 = doc.add_table(rows=len(COMPONENTS_TABLE), cols=2)
    t2.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t2)
    col_widths = [Inches(1.3), Inches(5.3)]
    for r_idx, (comp, desc) in enumerate(COMPONENTS_TABLE):
        row = t2.rows[r_idx]
        row.cells[0].width = col_widths[0]
        row.cells[1].width = col_widths[1]
        row.cells[0].text = comp
        row.cells[1].text = desc
        set_cell_margins(row.cells[0], 65, 65, 90, 90)
        set_cell_margins(row.cells[1], 65, 65, 90, 90)
        for c_idx in range(2):
            p = row.cells[c_idx].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY if c_idx == 1 and r_idx > 0 else WD_ALIGN_PARAGRAPH.LEFT
            run = p.runs[0]
            run.font.name = "Times New Roman"
            run.font.size = Pt(9)
            if r_idx == 0:
                set_cell_shading(row.cells[c_idx], "1E3A8A")
                run.font.bold = True
                run.font.color.rgb = RGBColor(255, 255, 255)
            else:
                set_cell_shading(row.cells[c_idx], "F8FAFC" if r_idx % 2 == 1 else "FFFFFF")
                if c_idx == 0:
                    run.font.bold = True
                    run.font.color.rgb = RGBColor(30, 58, 138)
    add_center("Tabla 2. Componentes tecnológicos clave de la arquitectura híbrida propuesta. Fuente: Elaboración propia basada en Limia y López (2024) y TOGAF.", 8.5, False, (71, 85, 105), 8)

    add_body(
        "La integración gobernada de estos cinco componentes se respalda mediante Acuerdos de Nivel de Servicio (SLA) "
        "formales (disponibilidad mínima del 99.8% en cajas POS, tiempo máximo de recuperación RTO <= 2 horas y punto "
        "objetivo de recuperación RPO <= 15 minutos) y un modelo de asignación de costos basado en actividades (ABC) "
        "por sucursal, garantizando transparencia financiera y sostenibilidad operativa (Limia & López, 2024; AXELOS, 2019)."
    )

    doc.add_page_break()

    # REFERENCIAS
    add_h1("REFERENCIAS BIBLIOGRÁFICAS (NORMAS APA 7MA EDICIÓN)")
    for ref in REFERENCES:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.left_indent = Inches(0.45)
        p.paragraph_format.first_line_indent = Inches(-0.45)
        p.paragraph_format.space_after = Pt(5)
        p.paragraph_format.line_spacing = 1.15
        r = p.add_run(ref)
        r.font.name = "Times New Roman"
        r.font.size = Pt(9.5)

    doc.save(DOCX_OUT)
    print("DOCX guardado en:", DOCX_OUT)

# ==================== 3. GENERAR PDF OFICIAL CON REPORTLAB + PLANTILLA UNIANDES ====================

class HeaderCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._states = []

    def showPage(self):
        self._states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        for st in self._states:
            self.__dict__.update(st)
            self.draw_header()
            super().showPage()
        super().save()

    def draw_header(self):
        self.saveState()
        self.setFont("Times-Roman", 8)
        self.setFillColor(colors.HexColor("#64748B"))
        self.drawRightString(A4[0] - 54, A4[1] - 38, "UNIANDES – Gobierno de Tecnologías TIC | Entrega 2: Modelo Organizacional y Arquitectura TI")
        self.setStrokeColor(colors.HexColor("#CBD5E1"))
        self.setLineWidth(0.5)
        self.line(54, A4[1] - 44, A4[0] - 54, A4[1] - 44)
        self.restoreState()

def build_pdf():
    doc = SimpleDocTemplate(
        TEMP_RAW_PDF,
        pagesize=A4,
        leftMargin=54, rightMargin=54,
        topMargin=54, bottomMargin=62
    )
    styles = getSampleStyleSheet()

    h1 = ParagraphStyle('H1', parent=styles['Normal'], fontName='Times-Bold', fontSize=11.5, leading=14,
                        textColor=colors.HexColor('#1E3A8A'), spaceBefore=8, spaceAfter=4, keepWithNext=True)
    h2 = ParagraphStyle('H2', parent=styles['Normal'], fontName='Times-Bold', fontSize=10, leading=13,
                        textColor=colors.HexColor('#0F172A'), spaceBefore=6, spaceAfter=3, keepWithNext=True)
    body = ParagraphStyle('Body', parent=styles['Normal'], fontName='Times-Roman', fontSize=9.2, leading=12.6,
                          alignment=4, textColor=colors.HexColor('#1E293B'), spaceAfter=4.5)
    idx_s = ParagraphStyle('Idx', parent=styles['Normal'], fontName='Times-Roman', fontSize=9.5, leading=13.5,
                           textColor=colors.HexColor('#1E293B'), spaceAfter=2)
    cap = ParagraphStyle('Cap', parent=styles['Normal'], fontName='Times-Bold', fontSize=8, leading=10,
                         alignment=1, textColor=colors.HexColor('#1E293B'), spaceBefore=2, spaceAfter=1)
    src = ParagraphStyle('Src', parent=styles['Normal'], fontName='Times-Italic', fontSize=7.5, leading=9.5,
                         alignment=1, textColor=colors.HexColor('#64748B'), spaceAfter=5)
    th = ParagraphStyle('TH', parent=styles['Normal'], fontName='Times-Bold', fontSize=8.2, leading=10,
                        textColor=colors.white)
    td = ParagraphStyle('TD', parent=styles['Normal'], fontName='Times-Roman', fontSize=8, leading=10.5,
                        alignment=4, textColor=colors.HexColor('#1E293B'))
    tdb = ParagraphStyle('TDB', parent=styles['Normal'], fontName='Times-Bold', fontSize=8.2, leading=10.5,
                         textColor=colors.HexColor('#1E3A8A'))
    ref_s = ParagraphStyle('Ref', parent=styles['Normal'], fontName='Times-Roman', fontSize=8.8, leading=12,
                           alignment=4, leftIndent=22, firstLineIndent=-22, textColor=colors.HexColor('#1E293B'), spaceAfter=5)

    story = []

    # ---- PÁGINA 2 (ÍNDICE + 8.1 ORGANIGRAMA) ----
    story.append(Paragraph("ÍNDICE", h1))
    story.append(Paragraph("<b>8. Modelo organizacional del departamento TI</b> ............................................................................. 2", idx_s))
    story.append(Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;8.1 Estructura organizacional (Organigrama y Explicación) ........................................................... 2", idx_s))
    story.append(Paragraph("<b>9. Administración de la Arquitectura Tecnológica</b> ........................................................................... 4", idx_s))
    story.append(Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;9.1 Evolución tecnológica ................................................................................................................ 4", idx_s))
    story.append(Paragraph("&nbsp;&nbsp;&nbsp;&nbsp;9.2 Componentes tecnológicos ........................................................................................................ 5", idx_s))
    story.append(Paragraph("<b>Referencias Bibliográficas (Normas APA 7ma Edición)</b> ............................................................... 6", idx_s))
    story.append(Spacer(1, 6))

    story.append(Paragraph("8. MODELO ORGANIZACIONAL DEL DEPARTAMENTO TI", h1))
    story.append(Paragraph("8.1 Estructura organizacional", h2))
    story.append(Paragraph(
        "A partir del diagnóstico organizacional desarrollado en la Entrega 1 para «Supermercados La Canasta S.A.» "
        "(1 matriz de distribución en Ambato, 6 sucursales comerciales, 32 cajas POS y 185 colaboradores), se determinó "
        "que la compañía opera actualmente sin una estructura formal de TI, percibiendo la informática como un área técnica "
        "reactiva desconectada de la Gerencia General. Para revertir esta brecha (nivel actual COBIT 1.1/5.0 hacia la meta "
        "3.4/5.0), se propone un <b>Modelo Organizacional Híbrido de TI</b> representado en la Figura 1.", body
    ))
    if os.path.exists(FIG1):
        story.append(Spacer(1, 3))
        story.append(Image(FIG1, width=6.7*inch, height=3.65*inch))
        story.append(Paragraph("Figura 1. Organigrama del Departamento de TI — Supermercados La Canasta S.A.", cap))
        story.append(Paragraph("Fuente: Elaboración propia basada en Martínez-Echevarría et al. (2025), Rodríguez Bouza (2024) y COBIT 2019.", src))

    story.append(PageBreak())

    # ---- PÁGINA 3 (EXPLICACIÓN + TABLA DE ROLES) ----
    story.append(Paragraph("Explicación de la Estructura Organizacional", h2))
    story.append(Paragraph(
        "Conforme señala Rodríguez Bouza (2024), el <b>modelo de organización híbrida</b> es el esquema más adecuado para "
        "organizaciones en expansión multisucursal, dado que combina la especialización técnica por dominio con unidades "
        "orientadas a actividades transversales y procesos de negocio. En la estructura diseñada para Supermercados La Canasta S.A., "
        "se separa explícitamente el nivel de <b>Gobierno</b> (Directorio y Comité de Gobierno de TI, bajo los principios "
        "<i>Evaluar–Dirigir–Monitorear</i> de la norma ISO/IEC 38500) del nivel de <b>Gestión ejecutiva</b> (Gerencia de TI o CIO), "
        "incorporando además un Oficial de Seguridad de la Información (CISO) en posición de <i>staff</i> independiente para evitar "
        "conflictos de interés en auditorías y controles de ciberseguridad (ISACA, 2018).", body
    ))
    story.append(Paragraph(
        "En el nivel operativo, el departamento se articula alrededor de las cuatro funciones medulares establecidas por "
        "Martínez-Echevarría et al. (2025): (1) <b>Centro de Atención al Usuario (Service Desk)</b>, punto único de contacto "
        "para incidentes y requerimientos en cajas POS y usuarios; (2) <b>Gestión Técnica</b>, encargada de diseñar, construir "
        "y probar servidores, redes, almacenamiento y bases de datos; (3) <b>Gestión de Aplicaciones</b>, responsable del ERP "
        "Cloud, facturación electrónica SRI y analítica BI; y (4) <b>Gestión de Operaciones de TI</b>, dedicada a supervisar y "
        "monitorizar a diario la continuidad operativa 24/7/365. La Tabla 1 detalla la distribución de funciones y su alineación normativa.", body
    ))

    t1_rows = [[Paragraph(c, th) for c in ROLES_TABLE[0]]]
    for r in ROLES_TABLE[1:]:
        t1_rows.append([Paragraph(r[0], tdb), Paragraph(r[1], td), Paragraph(r[2], td), Paragraph(r[3], td)])
    t1 = Table(t1_rows, colWidths=[105, 92, 205, 85])
    t1.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1E3A8A')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#F8FAFC'), colors.white]),
    ]))
    story.append(Spacer(1, 3))
    story.append(t1)
    story.append(Paragraph("Tabla 1. Distribución funcional y gobernanza de roles en el Departamento de TI.", cap))
    story.append(Paragraph("Fuente: Elaboración propia fundamentada en Martínez-Echevarría et al. (2025), ISACA (2018) e ITIL 4.", src))

    story.append(PageBreak())

    # ---- PÁGINA 4 (9.1 EVOLUCIÓN TECNOLÓGICA) ----
    story.append(Paragraph("9. ADMINISTRACIÓN DE LA ARQUITECTURA TECNOLÓGICA", h1))
    story.append(Paragraph("9.1 Evolución tecnológica", h2))
    story.append(Paragraph(
        "La administración de la arquitectura tecnológica en <b>Supermercados La Canasta S.A.</b> se concibe como un proceso "
        "evolutivo planificado que permite transitar desde una operación informática artesanal hacia una plataforma híbrida "
        "gobernada, escalable y alineada con la visión estratégica del negocio (Falagán, 2020; The Open Group, 2022). "
        "Aplicando los principios de negocio propuestos por Rodríguez Bouza (2024) —acatar leyes y normativas (SRI y LOPDP), "
        "maximizar beneficios, asumir el manejo de la información como responsabilidad transversal, asegurar operatividad "
        "24/7/365 y englobar aplicaciones comunes para eliminar el re-trabajo—, la evolución tecnológica del proyecto se "
        "estructura en cuatro fases progresivas:", body
    ))
    story.append(Paragraph(
        "<b>• Fase 1 – Soporte Técnico Empírico Inicial (2012–2018):</b> En sus inicios con dos locales en Ambato, la empresa "
        "operaba sin personal de TI dedicado. La facturación corría en computadores aislados, el inventario se llevaba en "
        "registros manuales y el soporte era estrictamente correctivo mediante terceros (nivel de madurez COBIT 0.5/5.0).<br/>"
        "<b>• Fase 2 – Crecimiento Fragmentado / Diagnóstico Entrega 1 (2019–2025):</b> La expansión a 6 sucursales y 185 "
        "colaboradores sin gobierno TI generó silos de datos por tienda, consolidación manual en Excel con retrasos de 48 horas, "
        "dos servidores torre obsoletos sin climatización ni UPS, enlaces residenciales sin failover y exposición crítica a "
        "ransomware y sanciones del SRI (nivel de madurez COBIT 1.1/5.0).<br/>"
        "<b>• Fase 3 – Estandarización e Infraestructura Híbrida (2026–2027, Modelo Propuesto):</b> Implementación de la nueva "
        "estructura organizacional híbrida, despliegue de un ERP Cloud centralizado con módulo WMS, red corporativa SD-WAN "
        "redundante con VPN IPsec, seguridad Zero Trust/EDR con respaldos inmutables 3-2-1 y SLAs bajo ITIL 4 (meta COBIT 3.4/5.0).<br/>"
        "<b>• Fase 4 – Transformación Digital y Omnicanalidad (2028+):</b> Lanzamiento de comercio electrónico y app móvil de "
        "fidelización, analítica predictiva de demanda (BI/IA) para mantener quiebres de stock bajo el 1.5% y disponibilidad "
        "continua 24/7/365 superior al 99.8% en cajas POS (madurez objetivo COBIT 4.2/5.0).", body
    ))
    if os.path.exists(FIG2):
        story.append(Spacer(1, 3))
        story.append(Image(FIG2, width=6.7*inch, height=3.2*inch))
        story.append(Paragraph("Figura 2. Evolución tecnológica y hoja de ruta arquitectónica — Supermercados La Canasta S.A.", cap))
        story.append(Paragraph("Fuente: Elaboración propia basada en el diagnóstico de Entrega 1, COBIT 2019 y Rodríguez Bouza (2024).", src))

    story.append(PageBreak())

    # ---- PÁGINA 5 (9.2 COMPONENTES TECNOLÓGICOS) ----
    story.append(Paragraph("9.2 Componentes tecnológicos", h2))
    story.append(Paragraph(
        "Conforme señalan Limia y López (2024), un entorno de TI moderno articula componentes de hardware, software, redes, "
        "bases de datos y seguridad dentro de una infraestructura local, en la nube o <b>plataforma híbrida</b> que respalde "
        "de manera confiable las operaciones del negocio. En correspondencia directa con las brechas identificadas en la "
        "Entrega 1 para Supermercados La Canasta S.A., la Tabla 2 detalla los cinco componentes tecnológicos del proyecto:", body
    ))

    t2_rows = [[Paragraph(c, th) for c in COMPONENTS_TABLE[0]]]
    for comp, desc in COMPONENTS_TABLE[1:]:
        t2_rows.append([Paragraph(comp, tdb), Paragraph(desc, td)])
    t2 = Table(t2_rows, colWidths=[82, 405])
    t2.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1E3A8A')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#F8FAFC'), colors.white]),
    ]))
    story.append(Spacer(1, 3))
    story.append(t2)
    story.append(Paragraph("Tabla 2. Componentes tecnológicos principales del proyecto Supermercados La Canasta S.A.", cap))
    story.append(Paragraph("Fuente: Elaboración propia fundamentada en Limia y López (2024), Falagán (2020) y TOGAF 10th Edition.", src))

    story.append(Spacer(1, 4))
    story.append(Paragraph(
        "<b>Instrumentos de Gestión y Niveles de Servicio (SLA):</b> La operación integral de estos cinco componentes se "
        "respalda mediante Acuerdos de Nivel de Servicio (SLA) formales —disponibilidad mínima del 99.8% en puntos de venta, "
        "tiempo objetivo de recuperación (RTO) menor o igual a 2 horas y punto objetivo de recuperación (RPO) menor o igual a "
        "15 minutos— junto con un modelo de asignación de costos basado en actividades (ABC) por sucursal, garantizando "
        "transparencia presupuestaria y mejora continua del servicio (Limia & López, 2024; AXELOS, 2019).", body
    ))

    story.append(PageBreak())

    # ---- PÁGINA 6 (REFERENCIAS APA 7MA) ----
    story.append(Paragraph("REFERENCIAS BIBLIOGRÁFICAS (NORMAS APA 7MA EDICIÓN)", h1))
    story.append(Spacer(1, 6))
    for ref in REFERENCES:
        story.append(Paragraph(ref, ref_s))

    doc.build(story, canvasmaker=HeaderCanvas)

    # Ensamblar sobre plantilla oficial UNIANDES
    tmpl = fitz.open(TEMPLATE_PDF)
    cover = tmpl[0]
    redacts = [
        fitz.Rect(100, 405, 500, 430),
        fitz.Rect(100, 433, 500, 458),
        fitz.Rect(100, 485, 500, 508),
        fitz.Rect(100, 558, 500, 582),
        fitz.Rect(90, 630, 510, 654),
        fitz.Rect(90, 678, 510, 702),
        fitz.Rect(200, 744, 400, 765),
    ]
    for r in redacts:
        cover.add_redact_annot(r, fill=None)
    cover.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE)

    def ctext(p, text, y, fontsize=10, bold=False, color=(0.1, 0.1, 0.1)):
        fn = "times-bold" if bold else "times-roman"
        w = fitz.get_text_length(text, fontname=fn, fontsize=fontsize)
        p.insert_text(fitz.Point((595 - w) / 2, y), text, fontsize=fontsize, fontname=fn, color=color)

    ctext(cover, "FACULTAD DE SISTEMAS MERCANTILES", 415, 11, True, (0.05, 0.15, 0.4))
    ctext(cover, "CARRERA DE SOFTWARE (MODALIDAD EN LINEA)", 437, 10.5, True, (0.1, 0.1, 0.1))

    ctext(cover, "GOBIERNO DE TECNOLOGIAS TIC", 464, 10.5, True, (0.12, 0.23, 0.54))
    ctext(cover, "SEPTIMO SEMESTRE - PARALELO A", 479, 9.5, False, (0.2, 0.2, 0.2))

    ctext(cover, "PROYECTO DE GOBIERNO DE TI — ENTREGA 2", 507, 11, True, (0.05, 0.15, 0.4))
    ctext(cover, "SUPERMERCADOS LA CANASTA S.A.", 523, 10.5, True, (0.1, 0.1, 0.1))
    ctext(cover, "Modelo Organizacional del Departamento TI y Administracion de la Arquitectura Tecnologica", 538, 8.8, False, (0.2, 0.25, 0.35))

    ctext(cover, "OBJETIVO:", 560, 9, True, (0.05, 0.15, 0.4))
    ctext(cover, "Disenar el modelo organizacional del departamento de TI y administrar la arquitectura", 573, 8.3, False, (0.2, 0.25, 0.35))
    ctext(cover, "tecnologica de Supermercados La Canasta S.A. bajo estandares COBIT 2019, ISO 38500 y TOGAF.", 584, 8.3, False, (0.2, 0.25, 0.35))

    ctext(cover, "INTEGRANTES (GRUPO 4):", 610, 9.5, True, (0.05, 0.15, 0.4))
    ctext(cover, "Angel Stalin Aucancela Tamay", 626, 10.5, True, (0.08, 0.12, 0.2))
    ctext(cover, "Felipe Renato Ricaurte Solis", 641, 10.5, True, (0.08, 0.12, 0.2))
    ctext(cover, "Guido Fernando Rea Valverde", 656, 10.5, True, (0.08, 0.12, 0.2))

    ctext(cover, "DOCENTE:", 682, 9.5, True, (0.05, 0.15, 0.4))
    ctext(cover, "Ing. Enrique Villalta, MSc.", 697, 10.5, True, (0.1, 0.1, 0.1))

    ctext(cover, "Ambato - Ecuador", 745, 9.5, False, (0.2, 0.2, 0.2))
    ctext(cover, "Noviembre, 2026", 758, 9.5, False, (0.2, 0.2, 0.2))

    raw = fitz.open(TEMP_RAW_PDF)
    final_doc = fitz.open()
    final_doc.insert_pdf(tmpl, from_page=0, to_page=0)
    for i in range(len(raw)):
        np = final_doc.new_page(width=tmpl[0].rect.width, height=tmpl[0].rect.height)
        np.show_pdf_page(np.rect, tmpl, 2)
        np.show_pdf_page(np.rect, raw, i)

    tmpl.close()
    raw.close()
    final_doc.save(PDF_OUT)
    final_doc.close()
    os.remove(TEMP_RAW_PDF)

    # Copias descriptivas y en raíz
    shutil.copy2(PDF_OUT, os.path.join(ROOT_DIR, "GRUPO 4_Entrega2_Proyecto_GobiernoTI.pdf"))
    shutil.copy2(DOCX_OUT, os.path.join(ROOT_DIR, "GRUPO 4_Entrega2_Proyecto_GobiernoTI.docx"))
    shutil.copy2(PDF_OUT, os.path.join(BASE_DIR, "Entrega_2_Modelo_Organizacional_y_Arquitectura_TI.pdf"))
    shutil.copy2(DOCX_OUT, os.path.join(BASE_DIR, "Entrega_2_Modelo_Organizacional_y_Arquitectura_TI.docx"))
    print("PDF final ensamblado en:", PDF_OUT)

if __name__ == "__main__":
    build_docx()
    build_pdf()
    print("=== ENTREGA 2 COMPLETADA CON ÉXITO ===")
