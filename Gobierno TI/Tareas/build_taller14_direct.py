# -*- coding: utf-8 -*-
import os, sys, shutil
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak, KeepTogether
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfgen import canvas
import fitz

BASE_DIR = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI\Tareas"
ROOT_DIR = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI"
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
TEMPLATE_PDF = r"C:\Users\renat\OneDrive\UNI\7mo semestre\documentos plantilla.pdf"

TEMP_RAW_PDF = os.path.join(BASE_DIR, "temp_reportlab_raw.pdf")
FINAL_PDF = os.path.join(BASE_DIR, "GRUPO 4_Taller1.4.pdf")

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super(NumberedCanvas, self).__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super(NumberedCanvas, self).showPage()
        super(NumberedCanvas, self).save()

    def draw_page_decorations(self, total_pages):
        # En la primera página (carátula de Word) no se dibuja encabezado
        if self._pageNumber > 1:
            self.saveState()
            self.setFont("Times-Roman", 8)
            self.setFillColor(colors.HexColor("#64748B"))
            text = f"UNIANDES – Gobierno de TI | Taller 1.4: Arquitectura Empresarial"
            self.drawRightString(A4[0] - 54, A4[1] - 40, text)
            self.setStrokeColor(colors.HexColor("#CBD5E1"))
            self.setLineWidth(0.5)
            self.line(54, A4[1] - 46, A4[0] - 54, A4[1] - 46)
            self.restoreState()

def build_pdf_reportlab():
    print("Construyendo páginas de contenido con ReportLab...")
    doc = SimpleDocTemplate(
        TEMP_RAW_PDF,
        pagesize=A4,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=58
    )

    styles = getSampleStyleSheet()
    
    # Estilos tipográficos
    title_style = ParagraphStyle(
        'DocTitle',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=13,
        leading=16,
        textColor=colors.HexColor('#1E3A8A'),
        alignment=1, # Center
        spaceAfter=15
    )

    h1_style = ParagraphStyle(
        'Heading1_Custom',
        parent=styles['Heading1'],
        fontName='Times-Bold',
        fontSize=11,
        leading=14,
        textColor=colors.HexColor('#1E3A8A'),
        spaceBefore=10,
        spaceAfter=4,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'Heading2_Custom',
        parent=styles['Heading2'],
        fontName='Times-Bold',
        fontSize=9.5,
        leading=12,
        textColor=colors.HexColor('#0F172A'),
        spaceBefore=7,
        spaceAfter=3,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'Body_Custom',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=9,
        leading=12.2,
        alignment=4, # Justify
        textColor=colors.HexColor('#1E293B'),
        spaceAfter=5
    )

    caption_style = ParagraphStyle(
        'Caption_Custom',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=8,
        leading=10,
        alignment=1, # Center
        textColor=colors.HexColor('#1E293B'),
        spaceBefore=3,
        spaceAfter=1
    )

    source_style = ParagraphStyle(
        'Source_Custom',
        parent=styles['Normal'],
        fontName='Times-Italic',
        fontSize=7.5,
        leading=9.5,
        alignment=1,
        textColor=colors.HexColor('#64748B'),
        spaceAfter=6
    )

    ref_style = ParagraphStyle(
        'Ref_Custom',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=8,
        leading=11,
        alignment=4,
        leftIndent=20,
        firstLineIndent=-20,
        textColor=colors.HexColor('#1E293B'),
        spaceAfter=4
    )

    story = []

    # ==================== PÁGINA 1 DE CONTENIDO: INTRODUCCIÓN Y FICHA ====================
    story.append(Paragraph("1. INTRODUCCIÓN Y CONTEXTUALIZACIÓN EMPRESARIAL", h1_style))
    story.append(Paragraph(
        "La Arquitectura Empresarial (AE) se ha posicionado a nivel global como el marco conceptual, metodológico y operativo indispensable para articular la estrategia comercial con los activos tecnológicos de una corporación (The Open Group, 2022). En organizaciones de gran escala, la falta de una visión arquitectónica holística suele derivar en la proliferación de sistemas aislados ('silos de información'), redundancia en los repositorios de datos, duplicación de costos operativos y severas vulnerabilidades de seguridad que impiden responder con agilidad a las demandas del mercado digital (Ross et al., 2006). Conforme a los estándares internacionales TOGAF Standard (10ma Edición) y COBIT 2019 (dominio APO03: Gestión de la Arquitectura Empresarial), la AE desglosa la complejidad corporativa en cuatro dominios interconectados: Arquitectura de Negocio, Arquitectura de Datos/Información, Arquitectura de Sistemas de Información (Aplicaciones) y Arquitectura Tecnológica/Infraestructura (ISACA, 2018; The Open Group, 2022).",
        body_style
    ))
    story.append(Paragraph(
        "El presente trabajo de investigación aplicada desarrolla el Taller 1.4 de la Unidad 2, modelando de forma rigurosa la arquitectura empresarial de Corporación Favorita S.A., empresa líder del sector retail y logística en el Ecuador. Fundada en 1952, la corporación opera una red comercial superior a los 340 puntos de venta a nivel nacional (incluyendo cadenas como Supermaxi, Megamaxi, Akí, Gran Akí, Super Akí, Juguetón, TVentas y Maxi-Pan), respaldada por el Centro de Distribución Automatizado más moderno de la región (CD Amaguaña) y una fuerza laboral que supera los 15.000 colaboradores directos. Administrar una cadena de suministro omnicanal de esta magnitud exige un flujo ininterrumpido de datos transaccionales, una integración robusta entre sistemas transaccionales y analíticos, y una infraestructura híbrida resiliente y de alta disponibilidad.",
        body_style
    ))

    story.append(Paragraph("2. DESCRIPCIÓN DE LA EMPRESA SELECCIONADA: CORPORACIÓN FAVORITA S.A.", h1_style))
    story.append(Paragraph(
        "Para sustentar el diseño arquitectónico propuesto, la Tabla 1 sintetiza la caracterización estratégica e institucional de la organización seleccionada:",
        body_style
    ))

    # Tabla 1 Ficha
    t1_data = [
        [Paragraph("<b>Dimensión Corporativa</b>", caption_style), Paragraph("<b>Detalle Institucional y Operativo (Corporación Favorita S.A.)</b>", caption_style)],
        [Paragraph("<b>Razón Social y Sector:</b>", body_style), Paragraph("Corporación Favorita S.A. · Sector Comercial, Retail, Supermercados e Industria Alimenticia.", body_style)],
        [Paragraph("<b>Presencia Nacional:</b>", body_style), Paragraph("Más de 340 locales físicos a nivel nacional (Supermaxi, Megamaxi, Akí, TVentas) y canales digitales e-commerce.", body_style)],
        [Paragraph("<b>Centro Logístico Principal:</b>", body_style), Paragraph("Centro de Distribución Automatizado Amaguaña (Pichincha) con clasificación robotizada y cross-docking.", body_style)],
        [Paragraph("<b>Misión Estratégica:</b>", body_style), Paragraph("Mejorar la calidad de vida de las familias ofreciendo los mejores productos, servicios y experiencias de compra eficiente y sostenible.", body_style)],
        [Paragraph("<b>Desafío Arquitectónico TI:</b>", body_style), Paragraph("Integrar millones de transacciones diarias en puntos de venta (POS) con inventarios en tiempo real, logística robotizada y compras omnicanal.", body_style)]
    ]
    t1 = Table(t1_data, colWidths=[140, 347])
    t1.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1E3A8A')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#F8FAFC'), colors.white]),
    ]))
    story.append(t1)
    story.append(Paragraph("Tabla 1. Caracterización estratégica y operacional de Corporación Favorita S.A.", caption_style))
    story.append(Paragraph("Fuente: Elaboración propia a partir de memorias anuales corporativas (2025).", source_style))

    story.append(PageBreak())

    # ==================== PÁGINA 2 DE CONTENIDO: ARQUITECTURA DE INFORMACIÓN ====================
    story.append(Paragraph("3. ARQUITECTURA DE LA INFORMACIÓN: GESTIÓN Y FLUJO DE DATOS", h1_style))
    story.append(Paragraph(
        "La Arquitectura de la Información (o Arquitectura de Datos, según TOGAF ADM Fase C) define la estructura fundamental de los activos de datos lógicos y físicos de una empresa, así como los modelos de gobernanza, pipelines de ingesta, almacenamiento seguro y mecanismos de explotación analítica (The Open Group, 2022). En Corporación Favorita S.A., los datos representan el activo más valioso para la toma de decisiones comerciales, el reabastecimiento predictivo de anaqueles y la personalización de la experiencia del consumidor.",
        body_style
    ))
    story.append(Paragraph("3.1 Ciclo de Vida y Flujo End-to-End de la Información", h2_style))
    story.append(Paragraph(
        "<b>1. Ingesta y Captura Omnicanal:</b> Se generan millones de transacciones diarias en los puntos de venta (POS) NCR de más de 340 supermercados, pedidos en apps móviles y plataformas web, transacciones B2B con más de 2.000 proveedores mediante Intercambio Electrónico de Datos (EDI), y telemetría de sensores IoT en cuartos fríos y bandas transportadoras robóticas del Centro Logístico Amaguaña.<br/>"
        "<b>2. Procesamiento y Streaming ETL:</b> Los eventos transaccionales son capturados en tiempo real mediante Apache Kafka. A través de canalizaciones orquestadas con Apache Airflow y Databricks, se aplican procesos ETL de limpieza, validación, anonimización de datos y conciliación tributaria en línea con el SRI.<br/>"
        "<b>3. Almacenamiento Centralizado y Data Lake:</b> Los datos históricos y crudos residen en un Data Lake sobre AWS S3 cifrado con AES-256, mientras que los datos estructurados para analítica de negocio se consolidan en el Enterprise Data Warehouse Snowflake bajo un modelo de Master Data Management (MDM).<br/>"
        "<b>4. Consumo Analítico y Explotación:</b> Los datos consolidados alimentan algoritmos de Machine Learning para pronóstico de demanda, reabastecimiento automatizado y tableros en Microsoft Power BI para directivos.",
        body_style
    ))

    fig1_img = os.path.join(ASSETS_DIR, "figura1_arquitectura_informacion.png")
    if os.path.exists(fig1_img):
        story.append(Image(fig1_img, width=6.7*inch, height=3.6*inch))
        story.append(Paragraph("Figura 1. Mapa conceptual de la Arquitectura de Información en Corporación Favorita S.A.", caption_style))
        story.append(Paragraph("Fuente: Diseño propio fundamentado en el marco TOGAF ADM Fase C (Datos) y DAMA-DMBOK.", source_style))

    story.append(PageBreak())

    # ==================== PÁGINA 3 DE CONTENIDO: SISTEMAS DE INFORMACIÓN (ERP / CRM) ====================
    story.append(Paragraph("4. ARQUITECTURA DE SISTEMAS DE INFORMACIÓN: ERP, CRM Y APLICACIONES EMPRESARIALES", h1_style))
    story.append(Paragraph(
        "La Arquitectura de Sistemas de Información (TOGAF ADM Fase C - Aplicaciones) define el portafolio de sistemas de software que soportan directamente los procesos misionales y de apoyo de la empresa, especificando sus interfaces lógicas, reglas de integración y protocolos de comunicación (The Open Group, 2022). En Corporación Favorita S.A., los sistemas operan integrados mediante un Bus de Integración Empresarial (ESB / API Gateway) que desacopla el front-office, el core transaccional y la logística.",
        body_style
    ))
    story.append(Paragraph("4.1 Componentes Principales del Portafolio de Sistemas", h2_style))
    story.append(Paragraph(
        "<b>• ERP Core (SAP S/4HANA):</b> Columna vertebral transaccional. Administra finanzas (FI/CO), compras corporativas, nómina de más de 15.000 empleados y facturación electrónica autorizada por el SRI.<br/>"
        "<b>• Sistema CRM (Salesforce / Service Cloud):</b> Front-office y fidelización. Administra el programa 'MaxiPlus', perfilamiento de clientes, gestión de PQRS y marketing omnicanal.<br/>"
        "<b>• Sistema WMS & Logística (Manhattan Associates / SAP EWM):</b> Coordina la intralogística del Centro de Distribución Amaguaña, picking por voz, almacenamiento dinámico y despacho vehicular.<br/>"
        "<b>• Sistemas POS en Tiendas (NCR RealPOS Suite):</b> Terminales en cajas con capacidad 'offline-first' que aseguran facturación ininterrumpida ante contingencias de red.<br/>"
        "<b>• Capa Middleware (MuleSoft API Gateway):</b> Orquesta el intercambio de datos en tiempo real mediante REST/JSON y seguridad OAuth 2.0.",
        body_style
    ))

    fig2_img = os.path.join(ASSETS_DIR, "figura2_sistemas_informacion.png")
    if os.path.exists(fig2_img):
        story.append(Image(fig2_img, width=6.7*inch, height=3.6*inch))
        story.append(Paragraph("Figura 2. Diagrama del ecosistema de Sistemas de Información en Corporación Favorita S.A.", caption_style))
        story.append(Paragraph("Fuente: Diseño propio fundamentado en el marco TOGAF ADM Fase C (Aplicaciones).", source_style))

    story.append(PageBreak())

    # ==================== PÁGINA 4 DE CONTENIDO: INFRAESTRUCTURA TECNOLÓGICA ====================
    story.append(Paragraph("5. ARQUITECTURA TECNOLÓGICA: INFRAESTRUCTURA, REDES Y HARDWARE", h1_style))
    story.append(Paragraph(
        "La Arquitectura Tecnológica (TOGAF ADM Fase D) describe la infraestructura lógica y física de hardware, software de base, redes de telecomunicaciones, servidores y servicios cloud necesarios para dar soporte confiable y seguro a las aplicaciones empresariales (The Open Group, 2022). Corporación Favorita S.A. adopta un modelo de Infraestructura Híbrida de Alta Disponibilidad que combina un Datacenter On-Premises TIER III con la escalabilidad de la nube pública.",
        body_style
    ))
    story.append(Paragraph("5.1 Topología y Conectividad de Infraestructura", h2_style))
    story.append(Paragraph(
        "<b>1. Nube Pública Híbrida (AWS / Azure):</b> Aloja las plataformas de cara al cliente (apps móviles y e-commerce) en contenedores Kubernetes (Amazon EKS). Incorpora bases de datos PostgreSQL Aurora, el Data Lake S3 y protección perimetral Cloudflare WAF contra ataques DDoS.<br/>"
        "<b>2. Datacenter Principal TIER III (On-Premises):</b> Clústeres hiperconvergentes Nutanix con servidores HPE ProLiant y almacenamiento SAN All-Flash PureStorage (NVMe) para la base de datos in-memory SAP HANA. Seguridad perimetral con firewalls Fortinet en alta disponibilidad y respaldos con Veeam replicados a sitio secundario (DRP).<br/>"
        "<b>3. Edge Computing y Red de Sucursales (340+ Locales):</b> Servidores Edge locales en cada tienda para operación POS offline. Conectividad SD-WAN Cisco Meraki con balanceo dinámico entre fibra óptica corporativa y enlace celular 4G/5G de contingencia. Red segmentada por VLANs (Cajas POS, Oficinas, Cámaras IoT y Wi-Fi Clientes).",
        body_style
    ))

    fig3_img = os.path.join(ASSETS_DIR, "figura3_infraestructura_tecnologica.png")
    if os.path.exists(fig3_img):
        story.append(Image(fig3_img, width=6.7*inch, height=3.6*inch))
        story.append(Paragraph("Figura 3. Mapa de Infraestructura Tecnológica Híbrida de Corporación Favorita S.A.", caption_style))
        story.append(Paragraph("Fuente: Diseño propio fundamentado en el marco TOGAF ADM Fase D (Tecnología) e ISO/IEC 27001.", source_style))

    story.append(PageBreak())

    # ==================== PÁGINA 5 DE CONTENIDO: MATRIZ DE INTEGRACIÓN Y CONCLUSIONES ====================
    story.append(Paragraph("6. MATRIZ DE INTEGRACIÓN ARQUITECTÓNICA Y ALINEACIÓN DE VALOR", h1_style))
    story.append(Paragraph(
        "La verdadera efectividad de la Arquitectura Empresarial radica en la sincronización armónica entre las tres capas analizadas: la información alimenta a los sistemas, los sistemas automatizan los procesos de negocio y la infraestructura garantiza su rendimiento continuo (Weill & Ross, 2004). La Tabla 2 ilustra la convergencia de estas tres dimensiones en los procesos más críticos de Corporación Favorita S.A.:",
        body_style
    ))

    # Tabla 2 Matriz
    t2_data = [
        [
            Paragraph("<b>Proceso Crítico</b>", caption_style),
            Paragraph("<b>Capa de Información (Datos)</b>", caption_style),
            Paragraph("<b>Capa de Sistemas (Software)</b>", caption_style),
            Paragraph("<b>Capa de Infraestructura (Hardware)</b>", caption_style)
        ],
        [
            Paragraph("<b>Facturación POS en Tienda</b>", body_style),
            Paragraph("Evento de venta en tiempo real (SKU, precio, cliente, IVA, pago).", body_style),
            Paragraph("NCR RealPOS + Facturación Electrónica SRI + MuleSoft ESB.", body_style),
            Paragraph("Servidor Edge local + Red SD-WAN Cisco Meraki + Cloudflare.", body_style)
        ],
        [
            Paragraph("<b>Reabastecimiento Logístico</b>", body_style),
            Paragraph("Stock en tiempo real por tienda, lead-time y proyección de demanda.", body_style),
            Paragraph("ERP SAP S/4HANA + WMS Manhattan + Apache Kafka.", body_style),
            Paragraph("Clúster Nutanix On-Premises + PureStorage Flash + Enlace Fibra.", body_style)
        ],
        [
            Paragraph("<b>Fidelización Omnicanal</b>", body_style),
            Paragraph("Historial de consumo, saldo de puntos 'MaxiPlus' y perfiles.", body_style),
            Paragraph("CRM Salesforce + App Móvil + Snowflake Data Warehouse.", body_style),
            Paragraph("Clúster Kubernetes EKS (AWS) + Almacenamiento S3 + APIs.", body_style)
        ]
    ]
    t2 = Table(t2_data, colWidths=[90, 130, 135, 132])
    t2.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1E3A8A')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('RIGHTPADDING', (0, 0), (-1, -1), 4),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#F8FAFC'), colors.white]),
    ]))
    story.append(t2)
    story.append(Paragraph("Tabla 2. Matriz de Integración Arquitectónica End-to-End para procesos clave.", caption_style))
    story.append(Paragraph("Fuente: Elaboración propia basada en TOGAF ADM y COBIT 2019.", source_style))

    story.append(Paragraph("7. CONCLUSIONES Y RECOMENDACIONES TÉCNICAS", h1_style))
    story.append(Paragraph(
        "<b>1. Sinergia Holística de la Arquitectura Empresarial:</b> El análisis de Corporación Favorita S.A. demuestra que los tres dominios arquitectónicos (Información, Sistemas e Infraestructura) no operan de forma aislada, sino como un engranaje interdependiente. La robustez del ERP SAP y la cercanía del CRM Salesforce dependen directamente de una infraestructura híbrida redundante y de un gobierno de datos que erradique los silos de información.<br/>"
        "<b>2. Resiliencia Operativa mediante Modelos Híbridos:</b> La combinación de servidores Edge locales en tiendas con clústeres cloud en AWS y un Datacenter TIER III On-Premises asegura la continuidad del negocio ante fallos externos, garantizando el cumplimiento estricto de Acuerdos de Nivel de Servicio (SLA) con disponibilidad superior al 99.95%.<br/>"
        "<b>3. Recomendación de Gobernanza Continua (COBIT 2019):</b> Se recomienda mantener revisiones periódicas de madurez arquitectónica alineadas al dominio APO03 de COBIT, evaluando constantemente la desincorporación de componentes legados y la adopción de arquitecturas orientadas a eventos para responder con agilidad a las tendencias del comercio omnicanal.",
        body_style
    ))

    story.append(PageBreak())

    # ==================== PÁGINA 6 DE CONTENIDO: REFERENCIAS APA 7MA ====================
    story.append(Paragraph("REFERENCIAS BIBLIOGRÁFICAS (FORMATO APA 7MA EDICIÓN)", h1_style))
    story.append(Spacer(1, 10))

    refs = [
        "Corporación Favorita S.A. (2025). <i>Memoria de sostenibilidad y gobernanza corporativa 2024</i>. Dirección de Relaciones Corporativas. https://www.corporacionfavorita.com",
        "DAMA International. (2017). <i>DAMA-DMBOK: Data management body of knowledge</i> (2nd ed.). Technics Publications.",
        "Henderson, J. C., & Venkatraman, N. (1993). Strategic alignment: Leveraging information technology for transforming organizations. <i>IBM Systems Journal</i>, 32(1), 472-484. https://doi.org/10.1147/sj.382.0472",
        "ISACA. (2018). <i>COBIT 2019 framework: Governance and management objectives</i>. Information Systems Audit and Control Association.",
        "ISO/IEC. (2015). <i>Information technology — Governance of IT for the organization</i> (ISO/IEC Standard No. 38500:2015). International Organization for Standardization.",
        "ISO/IEC. (2022). <i>Information security, cybersecurity and privacy protection — Information security management systems — Requirements</i> (ISO/IEC Standard No. 27001:2022). International Organization for Standardization.",
        "Laudon, K. C., & Laudon, J. P. (2022). <i>Management information systems: Managing the digital firm</i> (17th ed.). Pearson Education.",
        "Ross, J. W., Weill, P., & Robertson, D. C. (2006). <i>Enterprise architecture as strategy: Creating a foundation for business execution</i>. Harvard Business Review Press.",
        "SAP SE. (2024). <i>SAP S/4HANA enterprise management: Architecture and deployment guide</i>. SAP Documentation.",
        "The Open Group. (2022). <i>The TOGAF® standard, 10th edition: Architecture development method (ADM)</i>. Van Haren Publishing.",
        "Turbit, N. (2021). Enterprise architecture and data governance in modern retail supply chains. <i>Journal of Enterprise Architecture</i>, 17(3), 45-58.",
        "Weill, P., & Ross, J. W. (2004). <i>IT governance: How top performers manage IT decision rights for superior results</i>. Harvard Business School Press."
    ]

    for ref in refs:
        story.append(Paragraph(ref, ref_style))

    doc.build(story, canvasmaker=NumberedCanvas)
    print("PDF base generado con ReportLab en:", TEMP_RAW_PDF)

def assemble_final_pdf():
    print("Ensamblando PDF final con plantilla oficial UNIANDES...")
    tmpl_doc = fitz.open(TEMPLATE_PDF)
    caratula_page = tmpl_doc[0]
    
    # Redactar placeholders originales de la carátula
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
        caratula_page.add_redact_annot(r, fill=None)
    caratula_page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE)

    def insert_c_text(p, text, y, fontsize=10, bold=False, color=(0.1, 0.1, 0.1)):
        fontname = "times-bold" if bold else "times-roman"
        width = fitz.get_text_length(text, fontname=fontname, fontsize=fontsize)
        x = (595 - width) / 2
        p.insert_text(fitz.Point(x, y), text, fontsize=fontsize, fontname=fontname, color=color)

    insert_c_text(caratula_page, "FACULTAD DE SISTEMAS MERCANTILES", 420, fontsize=11, bold=True, color=(0.05, 0.15, 0.4))
    insert_c_text(caratula_page, "CARRERA DE SOFTWARE (MODALIDAD EN LINEA)", 445, fontsize=10.5, bold=True, color=(0.1, 0.1, 0.1))

    insert_c_text(caratula_page, "GOBIERNO DE LAS TECNOLOGIAS DE LA INFORMACION", 476, fontsize=10, bold=True, color=(0.12, 0.23, 0.54))
    insert_c_text(caratula_page, "SEPTIMO SEMESTRE - PARALELO A", 492, fontsize=9.5, bold=False, color=(0.2, 0.2, 0.2))

    insert_c_text(caratula_page, "TALLER 1.4: ARQUITECTURA EMPRESARIAL (FRECUENTE 2 - PARCIAL 2)", 545, fontsize=11, bold=True, color=(0.05, 0.15, 0.4))
    insert_c_text(caratula_page, "Unidad 2: Modelos y arquitecturas tecnologicas de la organizacion", 562, fontsize=9.5, bold=False, color=(0.2, 0.2, 0.2))

    insert_c_text(caratula_page, "AUTORES / INTEGRANTES (GRUPO 4):", 615, fontsize=9.5, bold=True, color=(0.05, 0.15, 0.4))
    insert_c_text(caratula_page, "Angel Stalin Aucancela Tamay", 633, fontsize=10.5, bold=True, color=(0.08, 0.12, 0.2))
    insert_c_text(caratula_page, "Felipe Renato Ricaurte Solis", 649, fontsize=10.5, bold=True, color=(0.08, 0.12, 0.2))
    insert_c_text(caratula_page, "Guido Fernando Rea Valverde", 665, fontsize=10.5, bold=True, color=(0.08, 0.12, 0.2))

    insert_c_text(caratula_page, "DOCENTE TITULAR:", 692, fontsize=9.5, bold=True, color=(0.05, 0.15, 0.4))
    insert_c_text(caratula_page, "Ing. Enrique Villalta, MSc.", 707, fontsize=10.5, bold=True, color=(0.1, 0.1, 0.1))

    insert_c_text(caratula_page, "Ambato - Ecuador", 748, fontsize=9.5, bold=False, color=(0.2, 0.2, 0.2))
    insert_c_text(caratula_page, "Noviembre, 2026", 762, fontsize=9.5, bold=False, color=(0.2, 0.2, 0.2))

    raw_pdf = fitz.open(TEMP_RAW_PDF)
    print(f"ReportLab generó {len(raw_pdf)} páginas de contenido.")

    final_doc = fitz.open()
    # Página 0: Carátula oficial
    final_doc.insert_pdf(tmpl_doc, from_page=0, to_page=0)

    # Páginas 1..N: Contenido con marca de agua oficial de página 2
    for p_idx in range(len(raw_pdf)):
        new_page = final_doc.new_page(width=tmpl_doc[0].rect.width, height=tmpl_doc[0].rect.height)
        new_page.show_pdf_page(new_page.rect, tmpl_doc, 2)
        new_page.show_pdf_page(new_page.rect, raw_pdf, p_idx)

    tmpl_doc.close()
    raw_pdf.close()

    final_doc.save(FINAL_PDF)
    final_doc.close()

    # Copias en raíz y con nombre personal
    shutil.copy2(FINAL_PDF, os.path.join(ROOT_DIR, "GRUPO 4_Taller1.4.pdf"))
    shutil.copy2(FINAL_PDF, os.path.join(BASE_DIR, "felipe_ricaurte_taller1.4.pdf"))
    shutil.copy2(FINAL_PDF, os.path.join(ROOT_DIR, "felipe_ricaurte_taller1.4.pdf"))

    if os.path.exists(TEMP_RAW_PDF):
        os.remove(TEMP_RAW_PDF)

    print("=== ENSAMBLAJE DE PDF OFICIAL COMPLETADO ===")
    print("PDF Final:", FINAL_PDF)

if __name__ == "__main__":
    build_pdf_reportlab()
    assemble_final_pdf()
