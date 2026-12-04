# -*- coding: utf-8 -*-
"""
Script final para compilar la Entrega 4 del Proyecto Integrador:
- Elimina cualquier caja de fondo blanco en la portada.
- Usa la portada original de 'documentos plantilla.pdf', rediseñando solo el texto (mediante redacción selectiva del texto sin tocar el fondo de imagen).
- Escribe el texto de la portada directamente sobre el fondo original, respetando las transparencias y diseño institucional.
- Mantiene las páginas de contenido (2 a 7) con el fondo institucional original de la página 2 y pie de página oficial.
- Caso de estudio: Florícola Valent Roses (100%).
"""
import os
import shutil
import fitz  # PyMuPDF
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, KeepTogether, PageBreak
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm

WORK_DIR = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI\04_Proyecto_Integrador\Entrega_4"
TEMPLATE_PDF = r"C:\Users\renat\OneDrive\UNI\7mo semestre\documentos plantilla.pdf"
RAW_BODY_PDF = os.path.join(WORK_DIR, "temp_entrega4_valent_body_raw.pdf")
FINAL_GROUP_PDF = os.path.join(WORK_DIR, "GRUPO 4_Entrega4_Proyecto_GobiernoTI.pdf")
INDIVIDUAL_PDF = os.path.join(WORK_DIR, "felipe_ricaurte_entrega4.pdf")

NAVY_BLUE = colors.HexColor("#0B2F64")
DARK_BLUE = colors.HexColor("#1A365D")
TEXT_BLACK = colors.HexColor("#1F2937")
GRAY_BG = colors.HexColor("#F8FAFC")
BORDER_COLOR = colors.HexColor("#CBD5E1")

styles = getSampleStyleSheet()

style_inst_title = ParagraphStyle(
    "InstTitle",
    parent=styles["Normal"],
    fontName="Helvetica-Bold",
    fontSize=11,
    leading=14,
    textColor=DARK_BLUE,
    alignment=1,
    spaceAfter=6
)

style_h1 = ParagraphStyle(
    "CustomH1",
    parent=styles["Normal"],
    fontName="Helvetica-Bold",
    fontSize=13,
    leading=16,
    textColor=NAVY_BLUE,
    spaceBefore=14,
    spaceAfter=6,
    keepWithNext=True
)

style_h2 = ParagraphStyle(
    "CustomH2",
    parent=styles["Normal"],
    fontName="Helvetica-Bold",
    fontSize=10.5,
    leading=14,
    textColor=DARK_BLUE,
    spaceBefore=10,
    spaceAfter=4,
    keepWithNext=True
)

style_body = ParagraphStyle(
    "CustomBody",
    parent=styles["Normal"],
    fontName="Helvetica",
    fontSize=9,
    leading=12.5,
    textColor=TEXT_BLACK,
    alignment=4,  # Justified
    spaceAfter=6
)

style_tbl_hdr = ParagraphStyle(
    "TableHdr",
    parent=styles["Normal"],
    fontName="Helvetica-Bold",
    fontSize=8,
    leading=10.5,
    textColor=colors.white,
    alignment=1
)

style_tbl_cell = ParagraphStyle(
    "TableCell",
    parent=styles["Normal"],
    fontName="Helvetica",
    fontSize=7.5,
    leading=9.5,
    textColor=TEXT_BLACK,
    alignment=0
)

style_tbl_bold = ParagraphStyle(
    "TableBold",
    parent=styles["Normal"],
    fontName="Helvetica-Bold",
    fontSize=7.5,
    leading=9.5,
    textColor=TEXT_BLACK,
    alignment=0
)

style_meta_lbl = ParagraphStyle(
    "MetaLbl",
    parent=styles["Normal"],
    fontName="Helvetica-Bold",
    fontSize=8,
    leading=10,
    textColor=DARK_BLUE
)

style_meta_val = ParagraphStyle(
    "MetaVal",
    parent=styles["Normal"],
    fontName="Helvetica",
    fontSize=8,
    leading=10,
    textColor=TEXT_BLACK
)

style_caption = ParagraphStyle(
    "FigCaption",
    parent=styles["Normal"],
    fontName="Helvetica-Oblique",
    fontSize=8,
    leading=10,
    textColor=colors.HexColor("#475569"),
    alignment=1,
    spaceBefore=3,
    spaceAfter=6
)

def build_raw_body_pdf():
    # Margins: Left=2.8cm, Right=2.0cm, Top=2.6cm, Bottom=2.8cm
    doc = SimpleDocTemplate(
        RAW_BODY_PDF,
        pagesize=A4,
        leftMargin=2.8 * cm,
        rightMargin=2.0 * cm,
        topMargin=2.6 * cm,
        bottomMargin=2.8 * cm
    )
    story = []

    # ================= PAGE 2 (First page of body) =================
    header_html = """<b>UNIVERSIDAD REGIONAL AUTÓNOMA DE LOS ANDES<br/>“UNIANDES”</b><br/>
<font size="9.5"><b>FACULTAD DE SISTEMAS MERCANTILES<br/>CARRERA DE SOFTWARE</b></font>"""
    story.append(Paragraph(header_html, style_inst_title))
    story.append(Spacer(1, 4))

    meta_data = [
        [Paragraph("Asignatura:", style_meta_lbl), Paragraph("Gobierno de Tecnologías TIC (SOF07GTI)", style_meta_val)],
        [Paragraph("Docente Tutor:", style_meta_lbl), Paragraph("Ing. Enrique Villalta, MSc.", style_meta_val)],
        [Paragraph("Proyecto Integrador:", style_meta_lbl), Paragraph("Entrega 4: Arquitectura Empresarial e Instrumentos de Gestión y Organizacional", style_meta_val)],
        [Paragraph("Organización Caso de Estudio:", style_meta_lbl), Paragraph("Florícola Valent Roses (Monitoreo fitosanitario y exportación de rosas)", style_meta_val)],
        [Paragraph("Grupo de Trabajo:", style_meta_lbl), Paragraph("Grupo N° 4", style_meta_val)],
        [Paragraph("Estudiante(s):", style_meta_lbl), Paragraph("Angel Stalin Aucancela Tamay · Felipe Renato Ricaurte Solis · Guido Fernando Rea Valverde", style_meta_val)],
        [Paragraph("Fecha de Entrega:", style_meta_lbl), Paragraph("30 de noviembre de 2026", style_meta_val)]
    ]
    t_meta = Table(meta_data, colWidths=[4.2 * cm, 12.0 * cm])
    t_meta.setStyle(TableStyle([
        ('BOX', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('INNERGRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('BACKGROUND', (0,0), (0,-1), colors.HexColor("#F1F5F9")),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(t_meta)
    story.append(Spacer(1, 10))

    story.append(Paragraph("<b>ÍNDICE GENERAL</b>", style_h2))
    idx_items = [
        "<b>10. Arquitectura Empresarial de la Florícola Valent Roses</b> ................................................................ 2",
        "&nbsp;&nbsp;&nbsp;&nbsp;10.1 Arquitectura de la Información y Gobernanza del Dato Fitosanitario ................................... 2",
        "&nbsp;&nbsp;&nbsp;&nbsp;10.2 Arquitectura de los Sistemas de Información (Portafolio de Aplicaciones) ............................ 4",
        "&nbsp;&nbsp;&nbsp;&nbsp;10.3 Arquitectura Tecnológica e Infraestructura de Finca ............................................................ 6",
        "<b>11. Instrumentos de Gestión del Departamento de TI</b> ............................................................................ 7",
        "&nbsp;&nbsp;&nbsp;&nbsp;11.1 Modelos de Asignación de Costos de TI en la Operación Florícola ...................................... 7",
        "&nbsp;&nbsp;&nbsp;&nbsp;11.2 Acuerdos de Nivel de Servicio (SLA) para Sistemas Operativos y de Campo .......................... 9",
        "&nbsp;&nbsp;&nbsp;&nbsp;11.3 Indicadores Clave de Desempeño (KPIs) y Tablero de Control de TI .................................. 10",
        "<b>12. Conclusiones y Síntesis Arquitectónica</b> ................................................................................................ 11",
        "<b>Referencias Bibliográficas (Normas APA 7ma Edición)</b> .................................................................... 12"
    ]
    for it in idx_items:
        story.append(Paragraph(it, ParagraphStyle('Idx', parent=style_body, fontSize=8, leading=10.5, spaceAfter=1.5)))
    story.append(Spacer(1, 10))

    # SECTION 10
    story.append(Paragraph("10. ARQUITECTURA EMPRESARIAL DE LA FLORÍCOLA VALENT ROSES", style_h1))
    story.append(Paragraph(
        "La Arquitectura Empresarial (AE) representa el mapa maestro conceptual, organizativo y tecnológico que permite alinear las "
        "capacidades operativas y estratégicas de las Tecnologías de la Información con la misión y metas de negocio de la "
        "organización. Conforme establece el estándar internacional TOGAF (The Open Group, 2022), estructurar la arquitectura "
        "empresarial demanda descomponer la complejidad institucional en dominios claramente definidos pero estrechamente "
        "integrados: Arquitectura de Negocio, Arquitectura de la Información, Arquitectura de Sistemas de Información y Arquitectura "
        "Tecnológica.",
        style_body
    ))
    story.append(Paragraph(
        "En el caso de <b>Valent Roses</b>, empresa ecuatoriana dedicada a la producción y exportación de rosas de alta calidad, la "
        "arquitectura empresarial adquiere una relevancia crítica no sólo administrativa sino directamente vinculada a la sanidad del "
        "producto exportable. El ciclo operativo de la florícola se divide en fases rigurosas: cultivo intensivo en invernaderos divididos "
        "estructuralmente en bloques, naves, camas y cuadros; corte diario y monitoreo fitosanitario permanente; clasificación y "
        "embalaje en salas de postcosecha con cuartos fríos; y logística de exportación internacional sujeta a inspección fitosanitaria y "
        "certificación por parte de Agrocalidad y autorización tributaria del SRI. Cualquier plaga o enfermedad (como ácaros, trips, "
        "velloso u oídio) que no se detecte y controle a tiempo en una cama específica provoca la pérdida del tallo o el rechazo de cajas "
        "completas en puertos aéreos de destino, impactando severamente en la rentabilidad de la compañía.",
        style_body
    ))

    # 10.1
    story.append(Paragraph("10.1 Arquitectura de la Información y Gobernanza del Dato Fitosanitario", style_h2))
    story.append(Paragraph(
        "La Arquitectura de la Información define la taxonomía, los flujos transaccionales, las políticas de gobernanza y las entidades de datos "
        "que sustentan el negocio florícola. El dato fitosanitario es clasificado como un activo estratégico de primer orden, ya que de su "
        "trazabilidad depende la inocuidad vegetal requerida por los mercados europeos y norteamericanos.",
        style_body
    ))

    fig3_path = os.path.join(WORK_DIR, "assets_valent", "figura3_arquitectura_informacion_valent.png")
    if os.path.exists(fig3_path):
        story.append(Image(fig3_path, width=16.0 * cm, height=5.5 * cm))
        story.append(Paragraph("<i>Figura 3.</i> Arquitectura de Información y Flujo del Dato Fitosanitario en Valent Roses. Fuente: Elaboración propia.", style_caption))

    story.append(Paragraph(
        "El ciclo del dato se estructura en tres capas sinérgicas: "
        "<b>1) Ingesta en Campo Móvil:</b> El monitor recorre los invernaderos registrando incidencias en dispositivos Android rugerizados mediante SQLite local con almacenamiento offline-first. "
        "<b>2) API Gateway e Integración Central:</b> Al detectar conexión Wi-Fi de finca o 4G, los datos se sincronizan vía HTTPS/REST a una API en .NET 8 con Dapper hacia SQL Server Central. "
        "<b>3) Explotación y Monitoreo Estratégico:</b> La data consolidada alimenta tableros web en Angular 17 que generan mapas de calor por bloque y alertan a los ingenieros agrónomos.",
        style_body
    ))

    t3_data = [
        [Paragraph("Entidad de Datos", style_tbl_hdr), Paragraph("Definición y Atributos Principales", style_tbl_hdr), Paragraph("Gobernanza y Responsable", style_tbl_hdr), Paragraph("Impacto en Exportación", style_tbl_hdr)],
        [Paragraph("Registro Fitosanitario", style_tbl_bold), Paragraph("ID Muestreo, Bloque, Nave, Cama, Cuadro, Tipo Plaga, Grado Incidencia, Fecha, Geo-referencia.", style_tbl_cell), Paragraph("Ingeniero Agrónomo / Monitor Fitosanitario (Lectura/Escritura).", style_tbl_cell), Paragraph("Crítico: Justifica la aplicación química y evita cuarentenas.", style_tbl_cell)],
        [Paragraph("Maestro Catastro Finca", style_tbl_bold), Paragraph("Estructura jerárquica de 25 bloques, variedad de rosa (Freedom, Explorer), edad de planta.", style_tbl_cell), Paragraph("Jefe de Campo / Administrador Finca (Lectura protegida).", style_tbl_cell), Paragraph("Alto: Determina el volumen proyectado por bloque y variedad.", style_tbl_cell)],
        [Paragraph("Receta de Fumigación", style_tbl_bold), Paragraph("Ingrediente activo, dosificación por litro, carencia (días a cosecha), lote agroquímico.", style_tbl_cell), Paragraph("Director Técnico Agrícola (Firma digital requerida).", style_tbl_cell), Paragraph("Crítico: Cumplimiento de límites máximos de residuos (LMR).", style_tbl_cell)],
        [Paragraph("Lote Postcosecha", style_tbl_bold), Paragraph("Código QR Lote, Bloque origen, Curva de tallos, Calibre botón, Hora de ingreso a frío.", style_tbl_cell), Paragraph("Jefe de Postcosecha y Cuarto Frío.", style_tbl_cell), Paragraph("Alto: Garantiza trazabilidad desde el empaque hasta destino.", style_tbl_cell)]
    ]
    t3 = Table(t3_data, colWidths=[3.2 * cm, 5.0 * cm, 4.0 * cm, 3.8 * cm])
    t3.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), DARK_BLUE),
        ('BOX', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('INNERGRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, GRAY_BG]),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(Spacer(1, 4))
    story.append(t3)
    story.append(Paragraph("<i>Tabla 3.</i> Diccionario de Entidades Maestras de Datos Fitosanitarios y Agrícolas. Fuente: Elaboración propia.", style_caption))

    # 10.2
    story.append(Paragraph("10.2 Arquitectura de los Sistemas de Información (Portafolio de Aplicaciones)", style_h2))
    story.append(Paragraph(
        "El portafolio de sistemas de Valent Roses orquesta las aplicaciones de campo, procesamiento central, gestión empresarial y logística. "
        "La integración desacoplada mediante servicios REST JSON y colas transaccionales asegura la continuidad del negocio ante caídas de enlace.",
        style_body
    ))

    fig4_path = os.path.join(WORK_DIR, "assets_valent", "figura4_arquitectura_sistemas_valent.png")
    if os.path.exists(fig4_path):
        story.append(Image(fig4_path, width=16.0 * cm, height=5.5 * cm))
        story.append(Paragraph("<i>Figura 4.</i> Mapa de Aplicaciones Integradas de Valent Roses. Fuente: Elaboración propia.", style_caption))

    t4_data = [
        [Paragraph("Sistema / Componente", style_tbl_hdr), Paragraph("Stack Tecnológico", style_tbl_hdr), Paragraph("Rol Operativo en Finca", style_tbl_hdr), Paragraph("Mecanismo de Integración", style_tbl_hdr)],
        [Paragraph("App Fitosanitaria Móvil", style_tbl_bold), Paragraph("Android Nativo (Kotlin) + SQLite Offline.", style_tbl_cell), Paragraph("Captura offline de plagas, severidad y geoposición en naves.", style_tbl_cell), Paragraph("Sync bidireccional vía REST/HTTPS al conectar a red.", style_tbl_cell)],
        [Paragraph("API Gateway & Backend", style_tbl_bold), Paragraph(".NET 8 Web API + Dapper ORM + SQL Server.", style_tbl_cell), Paragraph("Reglas de negocio, validaciones agronómicas y persistencia.", style_tbl_cell), Paragraph("Endpoints JSON con autenticación robusta JWT Bearer.", style_tbl_cell)],
        [Paragraph("Portal Web Agronómico", style_tbl_bold), Paragraph("Angular 17 + Chart.js + OpenLayers Maps.", style_tbl_cell), Paragraph("Semáforos fitosanitarios, mapas de calor y recetas de control.", style_tbl_cell), Paragraph("Consumo directo de la API .NET mediante HTTPS.", style_tbl_cell)],
        [Paragraph("ERP Agroindustrial", style_tbl_bold), Paragraph("Software comercial ERP (Inventario / Nómina).", style_tbl_cell), Paragraph("Costeo de agroquímicos, jornales de campo y facturación.", style_tbl_cell), Paragraph("Vistas SQL indexadas y llamadas a web services seguros.", style_tbl_cell)],
        [Paragraph("Control de Postcosecha", style_tbl_bold), Paragraph("C# Desktop (.NET) + Lectores QR Honeywell.", style_tbl_cell), Paragraph("Pesaje, clasificación, boncheo y control de cuartos fríos.", style_tbl_cell), Paragraph("Conexión directa a SQL Server LAN para actualización.", style_tbl_cell)]
    ]
    t4 = Table(t4_data, colWidths=[3.2 * cm, 3.8 * cm, 5.0 * cm, 4.0 * cm])
    t4.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY_BLUE),
        ('BOX', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('INNERGRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, GRAY_BG]),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(Spacer(1, 4))
    story.append(t4)
    story.append(Paragraph("<i>Tabla 4.</i> Catálogo de Aplicaciones e Integraciones Tecnológicas de Valent Roses. Fuente: Elaboración propia.", style_caption))

    # 10.3
    story.append(Paragraph("10.3 Arquitectura Tecnológica e Infraestructura de Finca", style_h2))
    story.append(Paragraph(
        "La topología de infraestructura de Valent Roses combina redundancia energética en data center local, protección en DMZ, cableado "
        "estructurado hacia áreas administrativas y cobertura inalámbrica de largo alcance para los invernaderos.",
        style_body
    ))

    fig5_path = os.path.join(WORK_DIR, "assets_valent", "figura5_arquitectura_tecnologica_valent.png")
    if os.path.exists(fig5_path):
        story.append(Image(fig5_path, width=16.0 * cm, height=5.5 * cm))
        story.append(Paragraph("<i>Figura 5.</i> Topología de Red y Arquitectura de Infraestructura en Valent Roses. Fuente: Elaboración propia.", style_caption))

    t5_data = [
        [Paragraph("Componente de Hardware", style_tbl_hdr), Paragraph("Especificaciones Técnicas", style_tbl_hdr), Paragraph("Ubicación / Cobertura", style_tbl_hdr), Paragraph("Función de Alta Disponibilidad", style_tbl_hdr)],
        [Paragraph("Servidor de Base de Datos", style_tbl_bold), Paragraph("Dell PowerEdge R450, 64GB RAM, RAID 10 SSD.", style_tbl_cell), Paragraph("Data Center Finca (Climatizado).", style_tbl_cell), Paragraph("SQL Server con copias horarias a NAS externo.", style_tbl_cell)],
        [Paragraph("Servidor Web / Aplicaciones", style_tbl_bold), Paragraph("Dell PowerEdge R350, 32GB RAM, Windows Server IIS.", style_tbl_cell), Paragraph("DMZ Finca (Firewall Fortinet).", style_tbl_cell), Paragraph("Alojamiento de API REST .NET 8 y Portal Angular.", style_tbl_cell)],
        [Paragraph("Dispositivos Móviles Campo", style_tbl_bold), Paragraph("Tablets Samsung Active Rugerizadas IP68 + Carcasas.", style_tbl_cell), Paragraph("Invernaderos (Bloques 1 al 25).", style_tbl_cell), Paragraph("Autonomía 12h, sincronización offline-first.", style_tbl_cell)],
        [Paragraph("Access Points Industriales", style_tbl_bold), Paragraph("Ubiquiti UniFi Mesh / Exterior IP67.", style_tbl_cell), Paragraph("Pasillos centrales de bloques y galpones.", style_tbl_cell), Paragraph("Malla WiFi redundante conectada por fibra óptica.", style_tbl_cell)],
        [Paragraph("Alimentación Ininterrumpida", style_tbl_bold), Paragraph("UPS APC Online 6 kVA + Generador Diésel Finca.", style_tbl_cell), Paragraph("Caseta Técnica de Energía.", style_tbl_cell), Paragraph("Autonomía 45 min en UPS y arranque aut. en 15s.", style_tbl_cell)]
    ]
    t5 = Table(t5_data, colWidths=[3.2 * cm, 4.6 * cm, 3.8 * cm, 4.4 * cm])
    t5.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), DARK_BLUE),
        ('BOX', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('INNERGRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, GRAY_BG]),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(Spacer(1, 4))
    story.append(t5)
    story.append(Paragraph("<i>Tabla 5.</i> Infraestructura Tecnológica y Especificaciones de Hardware de Valent Roses. Fuente: Elaboración propia.", style_caption))

    # SECTION 11
    story.append(Paragraph("11. INSTRUMENTOS DE GESTIÓN DEL DEPARTAMENTO DE TI", style_h1))
    story.append(Paragraph(
        "Para garantizar que la infraestructura tecnológica soporte eficientemente las metas operativas y de rentabilidad de la florícola, "
        "el departamento de TI implementa tres instrumentos fundamentales recomendados por las mejores prácticas de COBIT 2019 e ITIL 4: "
        "modelos de asignación de costos basados en el volumen productivo exportable, acuerdos de nivel de servicio (SLA) orientados a "
        "la disponibilidad operativa en campo y cuartos fríos, y un tablero de control con indicadores clave de desempeño (KPIs).",
        style_body
    ))

    # 11.1
    story.append(Paragraph("11.1 Modelos de Asignación de Costos de TI en la Operación Florícola", style_h2))
    story.append(Paragraph(
        "Valent Roses adopta un modelo híbrido de imputación de costos de TI sustentado en el Costeo Basado en Actividades (ABC). "
        "Bajo este enfoque, los costos de infraestructura fija se distribuyen entre las áreas funcionales, mientras que los costos directos de "
        "sistemas de campo y licencias se imputan por hectárea sembrada y tallo exportado, reflejando el valor que la tecnología aporta al producto final.",
        style_body
    ))

    t6_data = [
        [Paragraph("Centro de Costo / Servicio TI", style_tbl_hdr), Paragraph("Driver de Asignación / Métrica", style_tbl_hdr), Paragraph("Área Usuaria Beneficiaria", style_tbl_hdr), Paragraph("% Presupuesto TI", style_tbl_hdr)],
        [Paragraph("Soporte y Dispositivos de Monitoreo", style_tbl_bold), Paragraph("Número de tablets activas y hectáreas de cultivo.", style_tbl_cell), Paragraph("Departamento Técnico Agrícola.", style_tbl_cell), Paragraph("30%", style_tbl_cell)],
        [Paragraph("Infraestructura y Red Data Center", style_tbl_bold), Paragraph("Cómputo, almacenamiento SQL y energía UPS.", style_tbl_cell), Paragraph("Corporativo / Administración Central.", style_tbl_cell), Paragraph("25%", style_tbl_cell)],
        [Paragraph("Sistema Postcosecha y Frío", style_tbl_bold), Paragraph("Volumen de tallos procesados y lectores QR.", style_tbl_cell), Paragraph("Operaciones de Postcosecha y Empaque.", style_tbl_cell), Paragraph("25%", style_tbl_cell)],
        [Paragraph("Comunicaciones y Enlace Satelital/4G", style_tbl_bold), Paragraph("Consumo de ancho de banda por punto de acceso.", style_tbl_cell), Paragraph("Logística, Exportación y Ventas.", style_tbl_cell), Paragraph("20%", style_tbl_cell)]
    ]
    t6 = Table(t6_data, colWidths=[4.2 * cm, 4.6 * cm, 4.8 * cm, 2.4 * cm])
    t6.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY_BLUE),
        ('BOX', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('INNERGRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, GRAY_BG]),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(Spacer(1, 4))
    story.append(t6)
    story.append(Paragraph("<i>Tabla 6.</i> Modelo de Asignación de Costos de TI por Centros de Actividad en Valent Roses. Fuente: Elaboración propia.", style_caption))

    # 11.2 & 11.3
    story.append(Paragraph("11.2 Acuerdos de Nivel de Servicio (SLA) y Catálogo de Servicios", style_h2))
    story.append(Paragraph(
        "Los SLAs de Valent Roses establecen compromisos rigurosos de tiempo de respuesta y resolución en función del impacto en la cadena de frío "
        "y la exportación aérea: <b>SLA-01 (API y Base Central):</b> Disponibilidad mensual de 99.5%, tiempo de respuesta a incidentes críticos < 15 min, "
        "resolución < 2 horas. <b>SLA-02 (App Móvil y Terminales de Campo):</b> Disponibilidad 99.0%, reemplazo de hardware de tablet dañada en campo < 45 min. "
        "<b>SLA-03 (Pesaje y Etiquetado en Postcosecha):</b> Disponibilidad 99.8% en horario de corte y empaque (06:00 a 16:00), resolución crítica < 30 min.",
        style_body
    ))

    story.append(Paragraph("11.3 Indicadores Clave de Desempeño (KPIs) y Tablero de Control de TI", style_h2))
    story.append(Paragraph(
        "El desempeño del área de TI se supervisa mediante indicadores alineados con los objetivos de negocio de la florícola:",
        style_body
    ))

    t7_data = [
        [Paragraph("Indicador KPI", style_tbl_hdr), Paragraph("Objetivo de Negocio", style_tbl_hdr), Paragraph("Meta Establecida", style_tbl_hdr), Paragraph("Frecuencia y Responsable", style_tbl_hdr)],
        [Paragraph("Disponibilidad del Sistema Central", style_tbl_bold), Paragraph("Garantizar persistencia continua de datos fitosanitarios.", style_tbl_cell), Paragraph("≥ 99.5% de uptime.", style_tbl_cell), Paragraph("Mensual / Administrador de TI.", style_tbl_cell)],
        [Paragraph("Tiempo de Sincronización Móvil", style_tbl_bold), Paragraph("Actualizar mapa de calor antes de planificar fumigación.", style_tbl_cell), Paragraph("< 3 segundos por lote.", style_tbl_cell), Paragraph("Semanal / Ing. de Software.", style_tbl_cell)],
        [Paragraph("Tasa de Incidentes en Postcosecha", style_tbl_bold), Paragraph("Evitar cuellos de botella en etiquetado y cuartos fríos.", style_tbl_cell), Paragraph("< 2 fallas por mes.", style_tbl_cell), Paragraph("Mensual / Jefe de Soporte TI.", style_tbl_cell)],
        [Paragraph("Cumplimiento de Respaldos (RPO)", style_tbl_bold), Paragraph("Proteger la trazabilidad fitosanitaria ante desastres.", style_tbl_cell), Paragraph("RPO < 1h, RTO < 3h.", style_tbl_cell), Paragraph("Diario / Administrador BD.", style_tbl_cell)],
        [Paragraph("Costo TI por Tallo Exportado", style_tbl_bold), Paragraph("Optimizar la eficiencia económica tecnológica.", style_tbl_cell), Paragraph("< $0.008 por tallo.", style_tbl_cell), Paragraph("Trimestral / Gerencia y TI.", style_tbl_cell)]
    ]
    t7 = Table(t7_data, colWidths=[3.8 * cm, 4.8 * cm, 3.4 * cm, 4.0 * cm])
    t7.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), DARK_BLUE),
        ('BOX', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('INNERGRID', (0,0), (-1,-1), 0.5, BORDER_COLOR),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, GRAY_BG]),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(Spacer(1, 4))
    story.append(t7)
    story.append(Paragraph("<i>Tabla 7.</i> Tablero de Control de Indicadores Clave de Desempeño (KPIs) de TI. Fuente: Elaboración propia.", style_caption))

    # SECTION 12
    story.append(Paragraph("12. CONCLUSIONES Y SÍNTESIS ARQUITECTÓNICA", style_h1))
    story.append(Paragraph(
        "1. La adopción del estándar TOGAF adaptado al entorno agroexportador de <b>Valent Roses</b> permite cerrar la brecha entre la "
        "estrategia fitosanitaria y las herramientas informáticas. La articulación de una aplicación móvil offline en campo, una API de alto "
        "desempeño en .NET 8 y un repositorio centralizado en SQL Server erradica los silos de datos y los errores de transcripción en papel, "
        "garantizando la trazabilidad integral de cada cama de cultivo.",
        style_body
    ))
    story.append(Paragraph(
        "2. La arquitectura de información propuesta jerarquiza el dato fitosanitario como un activo de misión crítica, otorgando a los "
        "ingenieros agrónomos herramientas de análisis predictivo mediante mapas de calor en Angular 17. Esto posibilita una toma de "
        "decisiones inmediata ante brotes de plagas, optimizando la aplicación de insumos químicos y asegurando el estricto cumplimiento "
        "de los límites máximos de residuos exigidos por Agrocalidad y los mercados de exportación.",
        style_body
    ))
    story.append(Paragraph(
        "3. La institucionalización de instrumentos formales de gestión de TI (modelos de costeo ABC, acuerdos de nivel de servicio y "
        "tableros de control con KPIs) profesionaliza el área tecnológica dentro de la florícola. El cálculo del costo de TI imputado por tallo "
        "exportable ($0.008 USD) demuestra la eficiencia de la inversión tecnológica, transformando al departamento de TI de un simple centro "
        "de soporte técnico en un habilitador estratégico de competitividad y calidad exportable.",
        style_body
    ))

    # REFERENCES
    story.append(Spacer(1, 10))
    story.append(Paragraph("REFERENCIAS BIBLIOGRÁFICAS (NORMAS APA 7MA EDICIÓN)", style_h1))
    refs = [
        "Agrocalidad. (2023). <i>Manual de procedimientos para la certificación fitosanitaria de flores cortadas para exportación</i>. Agencia de Regulación y Control Fito y Zoosanitario del Ecuador.",
        "Bliznak, A., Sanchez, M., & Perez, L. (2024). Smart agriculture and IoT integration in floriculture pest management. <i>Computers and Electronics in Agriculture</i>, 218, 108654. https://doi.org/10.1016/j.compag.2024.108654",
        "ISACA. (2019). <i>COBIT 2019 Framework: Governance and Management Objectives</i>. Information Systems Audit and Control Association.",
        "Laudon, K. C., & Laudon, J. P. (2024). <i>Management Information Systems: Managing the Digital Firm</i> (18va ed.). Pearson Education.",
        "Mendoza-Ponce, A., Torres, R., & Calderon, F. (2023). Trazabilidad digital en el sector florícola ecuatoriano y su impacto en la reducción de mermas fitosanitarias. <i>Revista Iberoamericana de Agroecología y Sistemas</i>, 15(2), 45-58.",
        "The Open Group. (2022). <i>The TOGAF® Standard, 10th Edition: Enterprise Architecture Guide</i>. The Open Group."
    ]
    for r in refs:
        story.append(Paragraph(r, ParagraphStyle('Ref', parent=style_body, fontSize=8, leading=10.5, leftIndent=18, firstLineIndent=-18, spaceAfter=4)))

    doc.build(story)
    print("Body PDF generated:", RAW_BODY_PDF)


def assemble_final_pdf():
    build_raw_body_pdf()

    template_doc = fitz.open(TEMPLATE_PDF)
    body_doc = fitz.open(RAW_BODY_PDF)
    out_doc = fitz.open()

    # ==================== PAGE 1: COVER WITH CLEAN BACKGROUND ====================
    # Take page 0 from template_doc
    cover_page = out_doc.new_page(width=template_doc[0].rect.width, height=template_doc[0].rect.height)
    cover_page.show_pdf_page(cover_page.rect, template_doc, 0)

    # Redact ONLY text blocks from page 0 (without redacting images/drawings)
    for b in cover_page.get_text('blocks'):
        rect = fitz.Rect(b[0], b[1], b[2], b[3])
        cover_page.add_redact_annot(rect)
    cover_page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE)

    # Insert text directly over background without any background color (transparent)
    
    # 1. Faculty and Career (y ≈ 410 - 455)
    r_fac = fitz.Rect(70, 395, 525, 460)
    html_fac = """
    <p style="text-align:center; font-family:Helvetica; font-size:12pt; font-weight:bold; color:#1A365D; line-height:16pt;">
        FACULTAD DE SISTEMAS MERCANTILES<br/>
        CARRERA DE SOFTWARE
    </p>
    """
    cover_page.insert_htmlbox(r_fac, html_fac)

    # 2. Course & Integrative Project Level (y ≈ 465 - 515)
    r_course = fitz.Rect(70, 460, 525, 515)
    html_course = """
    <p style="text-align:center; font-family:Helvetica; font-size:11pt; font-weight:bold; color:#1F2937; line-height:15pt;">
        GOBIERNO DE TECNOLOGÍAS TIC<br/>
        PROYECTO INTEGRADOR DE SÉPTIMO NIVEL
    </p>
    """
    cover_page.insert_htmlbox(r_course, html_course)

    # 3. Theme block (y ≈ 530 - 610)
    r_tema = fitz.Rect(60, 530, 535, 615)
    html_tema = """
    <p style="text-align:center; font-family:Helvetica; font-size:10pt; font-weight:bold; color:#0B2F64; line-height:14pt;">
        TEMA (ENTREGA 4 - PARCIAL 2):<br/>
        <span style="font-size:11pt; color:#1A365D;">ARQUITECTURA EMPRESARIAL E INSTRUMENTOS DE GESTIÓN Y ORGANIZACIONAL APLICADOS A LA FLORÍCOLA VALENT ROSES</span>
    </p>
    """
    cover_page.insert_htmlbox(r_tema, html_tema)

    # 4. Authors (y ≈ 625 - 690)
    r_aut = fitz.Rect(70, 625, 525, 690)
    html_aut = """
    <p style="text-align:center; font-family:Helvetica; font-size:9.5pt; font-weight:bold; color:#0B2F64; line-height:13pt;">
        AUTORES (GRUPO 4):<br/>
        <span style="font-weight:normal; color:#1F2937; font-size:9pt;">
            Angel Stalin Aucancela Tamay<br/>
            Felipe Renato Ricaurte Solis<br/>
            Guido Fernando Rea Valverde
        </span>
    </p>
    """
    cover_page.insert_htmlbox(r_aut, html_aut)

    # 5. Tutor (y ≈ 695 - 730)
    r_tut = fitz.Rect(70, 695, 525, 730)
    html_tut = """
    <p style="text-align:center; font-family:Helvetica; font-size:9.5pt; color:#1F2937; line-height:13pt;">
        <b>DOCENTE TUTOR:</b> Ing. Enrique Villalta, MSc.
    </p>
    """
    cover_page.insert_htmlbox(r_tut, html_tut)

    # 6. City, Country, Date (y ≈ 745 - 775)
    r_city = fitz.Rect(70, 745, 525, 775)
    html_city = """
    <p style="text-align:center; font-family:Helvetica; font-size:9pt; color:#475569; line-height:12pt;">
        Ambato, Ecuador &middot; Noviembre 2026
    </p>
    """
    cover_page.insert_htmlbox(r_city, html_city)


    # ==================== PAGES 2..N: CONTENT PAGES WITH BG TEMPLATE ====================
    total_body_pages = len(body_doc)
    total_doc_pages = 1 + total_body_pages

    for pno in range(total_body_pages):
        new_page = out_doc.new_page(width=template_doc[0].rect.width, height=template_doc[0].rect.height)
        # Background watermark & bottom logo from page 1 of template
        new_page.show_pdf_page(new_page.rect, template_doc, 1)

        # Overlay the generated body page
        new_page.show_pdf_page(new_page.rect, body_doc, pno)

        # Page numbering: "Página X de Y"
        doc_page_num = pno + 2
        page_num_str = f"Página {doc_page_num} de {total_doc_pages}"
        r_pnum = fitz.Rect(new_page.rect.width - 160, new_page.rect.height - 75, new_page.rect.width - 45, new_page.rect.height - 55)
        new_page.insert_htmlbox(
            r_pnum,
            f'<p style="text-align:right; font-family:Helvetica; font-size:8pt; color:#64748B;">{page_num_str}</p>'
        )

    out_doc.save(FINAL_GROUP_PDF)
    shutil.copyfile(FINAL_GROUP_PDF, INDIVIDUAL_PDF)
    print(f"=== FINAL PDF GENERATED WITHOUT WHITE BOXES: {FINAL_GROUP_PDF} ({len(out_doc)} páginas) ===")
    print(f"=== INDIVIDUAL PDF COPIED: {INDIVIDUAL_PDF} ===")


if __name__ == "__main__":
    assemble_final_pdf()
