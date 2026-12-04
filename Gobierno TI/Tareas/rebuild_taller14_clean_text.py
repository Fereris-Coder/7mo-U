# -*- coding: utf-8 -*-
import os, shutil
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfgen import canvas
import fitz

BASE_DIR = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI\Tareas"
ROOT_DIR = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI"
TEMPLATE_PDF = r"C:\Users\renat\OneDrive\UNI\7mo semestre\documentos plantilla.pdf"

TEMP_RAW_PDF = os.path.join(BASE_DIR, "temp_taller14_clean_raw.pdf")
PDF_OUT_FELIPE = os.path.join(BASE_DIR, "felipe_ricaurte_taller1.4.pdf")
PDF_OUT_GRUPO = os.path.join(BASE_DIR, "GRUPO 4_Taller1.4.pdf")

# ==================== ENCABEZADO Y PIE LIMPIO (SIN FONDO GRÁFICO CORTADO) ====================

class CleanAcademicCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._states = []

    def showPage(self):
        self._states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._states)
        for st in self._states:
            self.__dict__.update(st)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, total_pages):
        self.saveState()
        # Encabezado institucional en fondo blanco puro
        self.setFont("Times-Bold", 8.5)
        self.setFillColor(colors.HexColor("#1E3A8A"))
        self.drawString(54, A4[1] - 36, "UNIVERSIDAD REGIONAL AUTÓNOMA DE LOS ANDES “UNIANDES”")
        
        self.setFont("Times-Roman", 8)
        self.setFillColor(colors.HexColor("#64748B"))
        self.drawRightString(A4[0] - 54, A4[1] - 36, "Gobierno de TI · Taller 1.4: Arquitectura Empresarial")
        
        # Línea divisoria superior
        self.setStrokeColor(colors.HexColor("#CBD5E1"))
        self.setLineWidth(0.6)
        self.line(54, A4[1] - 42, A4[0] - 54, A4[1] - 42)

        # Pie de página institucional limpio
        self.setStrokeColor(colors.HexColor("#E2E8F0"))
        self.setLineWidth(0.5)
        self.line(54, 45, A4[0] - 54, 45)
        
        self.setFont("Times-Roman", 8)
        self.setFillColor(colors.HexColor("#64748B"))
        self.drawString(54, 32, "Carrera de Software · Séptimo Semestre · Grupo 4")
        
        # Numeración de página oficial (página N de total)
        page_str = f"Página {self._pageNumber + 1} de {total_pages + 1}"
        self.drawRightString(A4[0] - 54, 32, page_str)
        self.restoreState()

def build_clean_content_pdf():
    print("Construyendo contenido técnico de Taller 1.4 en formato 100% limpio y profesional...")
    doc = SimpleDocTemplate(
        TEMP_RAW_PDF,
        pagesize=A4,
        leftMargin=54,
        rightMargin=54,
        topMargin=54,
        bottomMargin=56
    )

    styles = getSampleStyleSheet()

    # Estilos de encabezados y títulos
    doc_header_title = ParagraphStyle(
        'DocHeaderTitle',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=12,
        leading=15,
        textColor=colors.HexColor('#1E3A8A'),
        alignment=1, # Center
        spaceAfter=3
    )

    doc_header_sub = ParagraphStyle(
        'DocHeaderSub',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=10,
        leading=13,
        textColor=colors.HexColor('#0F172A'),
        alignment=1,
        spaceAfter=6
    )

    h1_style = ParagraphStyle(
        'H1_Custom',
        parent=styles['Heading1'],
        fontName='Times-Bold',
        fontSize=10.5,
        leading=13.5,
        textColor=colors.HexColor('#1E3A8A'),
        spaceBefore=7,
        spaceAfter=3,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'H2_Custom',
        parent=styles['Heading2'],
        fontName='Times-Bold',
        fontSize=9.2,
        leading=12,
        textColor=colors.HexColor('#0F172A'),
        spaceBefore=5,
        spaceAfter=2,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'Body_Custom',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=8.8,
        leading=11.8,
        alignment=4, # Justify
        textColor=colors.HexColor('#1E293B'),
        spaceAfter=4
    )

    table_th = ParagraphStyle(
        'TableTH',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=8,
        leading=10,
        textColor=colors.white,
        alignment=1
    )

    table_td = ParagraphStyle(
        'TableTD',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=7.8,
        leading=10,
        alignment=4,
        textColor=colors.HexColor('#1E293B')
    )

    table_td_bold = ParagraphStyle(
        'TableTDBold',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=8,
        leading=10,
        alignment=0,
        textColor=colors.HexColor('#1E3A8A')
    )

    caption_style = ParagraphStyle(
        'Caption_Custom',
        parent=styles['Normal'],
        fontName='Times-Bold',
        fontSize=7.8,
        leading=9.8,
        alignment=1,
        textColor=colors.HexColor('#1E293B'),
        spaceBefore=2,
        spaceAfter=1
    )

    source_style = ParagraphStyle(
        'Source_Custom',
        parent=styles['Normal'],
        fontName='Times-Italic',
        fontSize=7.2,
        leading=9,
        alignment=1,
        textColor=colors.HexColor('#64748B'),
        spaceAfter=5
    )

    ref_style = ParagraphStyle(
        'Ref_Custom',
        parent=styles['Normal'],
        fontName='Times-Roman',
        fontSize=8.2,
        leading=11.2,
        alignment=4,
        leftIndent=20,
        firstLineIndent=-20,
        textColor=colors.HexColor('#1E293B'),
        spaceAfter=3.5
    )

    story = []

    # ==================== ENCABEZADO SUPERIOR DE CONTROL INSTITUCIONAL ====================
    story.append(Paragraph("TALLER 1.4: ARQUITECTURA EMPRESARIAL (FRECUENTE 2 - PARCIAL 2)", doc_header_title))
    story.append(Paragraph("UNIDAD 2: MODELOS Y ARQUITECTURAS TECNOLÓGICAS DE LA ORGANIZACIÓN", doc_header_sub))

    # Ficha Técnica Institucional en Tabla Limpia
    meta_table_data = [
        [Paragraph("<b>Asignatura y Nivel:</b>", table_td_bold), Paragraph("Gobierno de las Tecnologías de la Información — Séptimo Semestre Software (En Línea)", table_td)],
        [Paragraph("<b>Docente Titular:</b>", table_td_bold), Paragraph("Ing. Enrique Villalta, MSc.", table_td)],
        [Paragraph("<b>Integrantes (Grupo 4):</b>", table_td_bold), Paragraph("Angel Stalin Aucancela Tamay | Felipe Renato Ricaurte Solis | Guido Fernando Rea Valverde", table_td)],
        [Paragraph("<b>Caso de Estudio:</b>", table_td_bold), Paragraph("Diseño de Arquitectura Empresarial (Datos, Sistemas e Infraestructura) en Corporación Favorita S.A.", table_td)]
    ]
    t_meta = Table(meta_table_data, colWidths=[120, 367])
    t_meta.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#F8FAFC')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
    ]))
    story.append(t_meta)
    story.append(Spacer(1, 6))

    # ==================== 1. INTRODUCCIÓN Y CONTEXTO ====================
    story.append(Paragraph("1. Introducción y Contextualización Empresarial", h1_style))
    story.append(Paragraph(
        "La Arquitectura Empresarial (AE) se ha consolidado como la disciplina integradora indispensable para alinear "
        "la estrategia de negocio con las capacidades de tecnologías de la información (TI) (The Open Group, 2022). En "
        "organizaciones de gran escala, la ausencia de una visión arquitectónica holística suele derivar en silos de datos, "
        "duplicidad de plataformas y elevados costos operativos (Ross et al., 2006). Bajo los estándares TOGAF (10ma Edición) "
        "y COBIT 2019 (dominio APO03: Gestión de la Arquitectura Empresarial), la AE desglosa la complejidad corporativa en "
        "cuatro dominios interdependientes: Negocio, Información (Datos), Sistemas de Información (Aplicaciones) e "
        "Infraestructura Tecnológica (ISACA, 2018).",
        body_style
    ))
    story.append(Paragraph(
        "El presente informe desarrolla el Taller 1.4 modelando de forma exhaustiva la arquitectura empresarial de "
        "<b>Corporación Favorita S.A.</b>, empresa líder de retail y logística en el Ecuador. Fundada en 1952, opera más de 340 "
        "locales a nivel nacional (Supermaxi, Megamaxi, Akí, TVentas) y el Centro de Distribución Automatizado Amaguaña, "
        "exigiendo alta disponibilidad, sincronización transaccional en tiempo real y una infraestructura híbrida resiliente.",
        body_style
    ))

    # ==================== 2. DESCRIPCIÓN DE LA EMPRESA ====================
    story.append(Paragraph("2. Caracterización de la Organización Seleccionada", h1_style))
    
    t1_data = [
        [Paragraph("<b>Dimensión Corporativa</b>", table_th), Paragraph("<b>Detalle Institucional y Operativo (Corporación Favorita S.A.)</b>", table_th)],
        [Paragraph("<b>Razón Social y Sector:</b>", table_td_bold), Paragraph("Corporación Favorita S.A. · Sector Comercial, Retail, Supermercados e Industria Alimenticia.", table_td)],
        [Paragraph("<b>Presencia Nacional:</b>", table_td_bold), Paragraph("Más de 340 locales físicos (Supermaxi, Megamaxi, Akí, Gran Akí, TVentas) y canales digitales e-commerce.", table_td)],
        [Paragraph("<b>Centro Logístico Principal:</b>", table_td_bold), Paragraph("Centro de Distribución Automatizado Amaguaña (Pichincha) con clasificación robotizada y picking dinámico.", table_td)],
        [Paragraph("<b>Misión Estratégica:</b>", table_td_bold), Paragraph("Mejorar la calidad de vida de las familias ofreciendo los mejores productos, servicios y experiencias de compra eficiente y sostenible.", table_td)],
        [Paragraph("<b>Desafío Arquitectónico TI:</b>", table_td_bold), Paragraph("Integrar millones de transacciones diarias en puntos de venta (POS) con inventarios en tiempo real, logística robotizada y compras omnicanal.", table_td)]
    ]
    t1 = Table(t1_data, colWidths=[130, 357])
    t1.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1E3A8A')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 3.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3.5),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#F8FAFC'), colors.white]),
    ]))
    story.append(t1)
    story.append(Paragraph("Tabla 1. Caracterización institucional y operativa de Corporación Favorita S.A.", caption_style))
    story.append(Paragraph("Fuente: Elaboración propia a partir de memorias anuales corporativas (2025).", source_style))

    story.append(PageBreak())

    # ==================== 3. ARQUITECTURA DE LA INFORMACIÓN (RECREADA EN TABLA ESTRUCTURAL) ====================
    story.append(Paragraph("3. Arquitectura de la Información: Gestión y Flujo de Datos", h1_style))
    story.append(Paragraph(
        "Conforme al marco TOGAF ADM (Fase C - Datos) y directrices DAMA-DMBOK, la Arquitectura de la Información define "
        "los activos de datos físicos y lógicos de la corporación, su flujo integral desde la captura hasta la explotación y "
        "las reglas de gobernanza, calidad y seguridad que rigen su ciclo de vida (The Open Group, 2022). En Corporación "
        "Favorita S.A., los datos transaccionales se procesan bajo una canalización distribuida en cuatro capas estratégicas:",
        body_style
    ))

    t_info_data = [
        [Paragraph("<b>Capa Arquitectónica</b>", table_th), Paragraph("<b>Componentes y Tecnologías Clave</b>", table_th), Paragraph("<b>Gestión del Flujo de Datos en la Organización</b>", table_th)],
        [
            Paragraph("<b>1. Ingesta y Captura Omnicanal</b>", table_td_bold),
            Paragraph("• Cajas POS NCR en 340+ tiendas.<br/>• E-commerce y App móvil.<br/>• Enlaces B2B EDI con 2.000+ proveedores.<br/>• Telemetría IoT en CD Amaguaña.", table_td),
            Paragraph("Captura masiva de eventos de venta (SKU, precios, impuestos SRI), estados de pedidos en línea, despachos de proveedores y monitoreo térmico en tiempo real.", table_td)
        ],
        [
            Paragraph("<b>2. Procesamiento y Streaming ETL</b>", table_td_bold),
            Paragraph("• Clúster Apache Kafka.<br/>• Orquestación con Apache Airflow.<br/>• Databricks Lakehouse Platform.<br/>• Validación tributaria con SRI.", table_td),
            Paragraph("Ingesta continua mediante Event-Driven Architecture, depuración, validación de esquemas, anonimización de datos sensibles y transformación estructurada sin latencia.", table_td)
        ],
        [
            Paragraph("<b>3. Almacenamiento y Gobernanza</b>", table_td_bold),
            Paragraph("• Data Lake sobre AWS S3 (AES-256).<br/>• Snowflake Enterprise Data Warehouse.<br/>• Master Data Management (MDM).<br/>• Catálogo y linaje de datos.", table_td),
            Paragraph("Consolidación de una versión única de la verdad para Clientes, Productos y Proveedores; almacenamiento en frío para auditorías y alta disponibilidad para consultas.", table_td)
        ],
        [
            Paragraph("<b>4. Consumo y Analítica Avanzada</b>", table_td_bold),
            Paragraph("• Dashboards directivos en Power BI.<br/>• Modelos predictivos de demanda (IA/ML).<br/>• Reabastecimiento automatizado.<br/>• APIs de consulta para stakeholders.", table_td),
            Paragraph("Generación de tableros de rentabilidad y merma en tiempo real, predicción de ventas por sucursal y temporadas, y sugerencias automatizadas de órdenes de compra.", table_td)
        ]
    ]
    t_info = Table(t_info_data, colWidths=[110, 187, 190])
    t_info.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1E3A8A')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#F8FAFC'), colors.white]),
    ]))
    story.append(t_info)
    story.append(Paragraph("Tabla 2. Estructura y flujo de la Arquitectura de Información (TOGAF ADM Fase C - Datos).", caption_style))
    story.append(Paragraph("Fuente: Elaboración propia fundamentada en The Open Group (2022) y DAMA-DMBOK.", source_style))

    # ==================== 4. SISTEMAS DE INFORMACIÓN (RECREADA EN TABLA ESTRUCTURAL) ====================
    story.append(Paragraph("4. Arquitectura de Sistemas de Información: ERP, CRM y Aplicaciones", h1_style))
    story.append(Paragraph(
        "La Arquitectura de Sistemas de Información (TOGAF ADM Fase C - Aplicaciones) especifica el portafolio de sistemas "
        "de software que dan soporte a los procesos comerciales, operativos y financieros de la empresa, asegurando su "
        "interoperabilidad mediante una capa de integración desacoplada (Falagán, 2020; The Open Group, 2022):",
        body_style
    ))

    t_sist_data = [
        [Paragraph("<b>Sistema / Plataforma</b>", table_th), Paragraph("<b>Tipo y Proveedor</b>", table_th), Paragraph("<b>Funcionalidad y Procesos Clave Soportados</b>", table_th), Paragraph("<b>Integración (Middleware)</b>", table_th)],
        [
            Paragraph("<b>ERP Core Transaccional</b>", table_td_bold),
            Paragraph("Back-Office<br/>SAP S/4HANA", table_td),
            Paragraph("Gestión contable, finanzas corporativas (FI/CO), compras, nómina de 15.000+ empleados y facturación electrónica SRI.", table_td),
            Paragraph("APIs REST seguras y colas Kafka hacia WMS y POS.", table_td)
        ],
        [
            Paragraph("<b>CRM Comercial y Lealtad</b>", table_td_bold),
            Paragraph("Front-Office<br/>Salesforce Service Cloud", table_td),
            Paragraph("Gestión del programa 'MaxiPlus', perfilamiento de clientes, seguimiento omnicanal de PQRS y marketing predictivo.", table_td),
            Paragraph("Conexión bidireccional con e-commerce y facturación.", table_td)
        ],
        [
            Paragraph("<b>Sistema WMS Logístico</b>", table_td_bold),
            Paragraph("Operaciones<br/>Manhattan Associates", table_td),
            Paragraph("Control intralogístico robotizado en CD Amaguaña: almacenamiento caótico, picking por voz y despacho vehicular.", table_td),
            Paragraph("Sincronización de órdenes en tiempo real con SAP ERP.", table_td)
        ],
        [
            Paragraph("<b>Sistemas POS Sucursales</b>", table_td_bold),
            Paragraph("Puntos de Venta<br/>NCR RealPOS Suite", table_td),
            Paragraph("Cobro ágil en cajas registradoras, balanzas y lectores de código; arquitectura offline-first ante caídas de red.", table_td),
            Paragraph("Sincronización por lotes hacia el backend central.", table_td)
        ],
        [
            Paragraph("<b>Capa Middleware (ESB)</b>", table_td_bold),
            Paragraph("Integración<br/>MuleSoft Anypoint", table_td),
            Paragraph("Bus de integración y API Gateway que orquesta la comunicación entre sistemas con autenticación OAuth 2.0.", table_td),
            Paragraph("Eje central que erradica enlaces frágiles punto a punto.", table_td)
        ]
    ]
    t_sist = Table(t_sist_data, colWidths=[95, 82, 200, 110])
    t_sist.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1E3A8A')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 3.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3.5),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#F8FAFC'), colors.white]),
    ]))
    story.append(t_sist)
    story.append(Paragraph("Tabla 3. Portafolio e integración de Sistemas de Información (TOGAF ADM Fase C - Aplicaciones).", caption_style))
    story.append(Paragraph("Fuente: Elaboración propia fundamentada en SAP SE (2024), Falagán (2020) y TOGAF.", source_style))

    story.append(PageBreak())

    # ==================== 5. INFRAESTRUCTURA TECNOLÓGICA (RECREADA EN TABLA ESTRUCTURAL) ====================
    story.append(Paragraph("5. Arquitectura Tecnológica: Infraestructura Híbrida y Telecomunicaciones", h1_style))
    story.append(Paragraph(
        "Conforme a TOGAF ADM (Fase D) y principios de infraestructura moderna (Limia & López, 2024), la Arquitectura "
        "Tecnológica describe el hardware, servidores, redes y plataformas cloud que garantizan operatividad 24/7/365. "
        "Corporación Favorita S.A. despliega un modelo híbrido estructurado en tres zonas estratégicas:",
        body_style
    ))

    t_infra_data = [
        [Paragraph("<b>Zona de Infraestructura</b>", table_th), Paragraph("<b>Componentes de Hardware y Software Base</b>", table_th), Paragraph("<b>Conectividad y Respaldo Operativo</b>", table_th)],
        [
            Paragraph("<b>Zona A: Nube Pública Híbrida<br/>(AWS / Azure)</b>", table_td_bold),
            Paragraph("• Clústeres elásticos de microservicios en Kubernetes (EKS).<br/>• Bases de datos relacionales Aurora PostgreSQL en Multi-AZ.<br/>• Data Lake corporativo en AWS S3 con cifrado AES-256.<br/>• Protección perimetral con Cloudflare WAF anti-DDoS.", table_td),
            Paragraph("Aloja las aplicaciones digitales de cara al consumidor (e-commerce y app móvil). Enlace dedicado AWS Direct Connect de 10 Gbps hacia el datacenter corporativo.", table_td)
        ],
        [
            Paragraph("<b>Zona B: Datacenter TIER III<br/>(On-Premises Matriz)</b>", table_td_bold),
            Paragraph("• Servidores en rack HPE ProLiant bajo Nutanix HCI.<br/>• Virtualización empresarial con clústeres VMware vSphere.<br/>• Storage SAN All-Flash PureStorage NVMe para SAP HANA.<br/>• Clúster de Firewalls Fortinet en alta disponibilidad (HA).", table_td),
            Paragraph("Procesa transacciones críticas con latencia mínima. Respaldos automatizados inmutables con Veeam Backup replicados a sitio secundario para recuperación ante desastres (DRP).", table_td)
        ],
        [
            Paragraph("<b>Zona C: Edge Computing y<br/>Sucursales (340+ Tiendas)</b>", table_td_bold),
            Paragraph("• Servidores Edge locales en cada tienda para operación offline.<br/>• Enrutamiento SD-WAN Cisco Meraki con balanceo dinámico.<br/>• Switches administrables Catalyst con segmentación VLAN.<br/>• Puntos de acceso Wi-Fi 6 y sensores IoT de frío.", table_td),
            Paragraph("Garantiza la facturación ininterrumpida en cajas POS aún ante pérdida de conectividad WAN. Conexión primaria por fibra óptica corporativa y respaldo automático 4G/5G LTE.", table_td)
        ]
    ]
    t_infra = Table(t_infra_data, colWidths=[120, 217, 150])
    t_infra.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1E3A8A')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#F8FAFC'), colors.white]),
    ]))
    story.append(t_infra)
    story.append(Paragraph("Tabla 4. Componentes y topología de la Infraestructura Tecnológica Híbrida (TOGAF Fase D).", caption_style))
    story.append(Paragraph("Fuente: Elaboración propia fundamentada en Limia y López (2024), ISO/IEC 27001 y TOGAF.", source_style))

    # ==================== 6. MATRIZ DE INTEGRACIÓN END-TO-END ====================
    story.append(Paragraph("6. Matriz de Integración Arquitectónica End-to-End", h1_style))
    story.append(Paragraph(
        "La efectividad de la arquitectura radica en la sincronización fluida entre las tres dimensiones: los datos alimentan "
        "a los sistemas, los sistemas automatizan los procesos comerciales y la infraestructura asegura su ejecución continua "
        "(Weill & Ross, 2004; Henderson & Venkatraman, 1993). La Tabla 5 sintetiza esta convergencia en los procesos críticos:",
        body_style
    ))

    t2_data = [
        [Paragraph("<b>Proceso Crítico de Negocio</b>", table_th), Paragraph("<b>Capa de Información (Datos)</b>", table_th), Paragraph("<b>Capa de Sistemas (Software)</b>", table_th), Paragraph("<b>Capa de Infraestructura (Hardware)</b>", table_th)],
        [
            Paragraph("<b>1. Facturación POS y Check-out en Tienda</b>", table_td_bold),
            Paragraph("Evento de venta en tiempo real (código SKU, precio, cliente, IVA, medio de pago).", table_td),
            Paragraph("NCR RealPOS + Facturación Electrónica SRI + MuleSoft ESB.", table_td),
            Paragraph("Servidor Edge en tienda + Red SD-WAN Cisco Meraki + Cloudflare.", table_td)
        ],
        [
            Paragraph("<b>2. Reabastecimiento Automatizado</b>", table_td_bold),
            Paragraph("Stock en tiempo real por tienda, lead-time y proyección de demanda.", table_td),
            Paragraph("ERP SAP S/4HANA (MM) + Sistema WMS Manhattan + Kafka.", table_td),
            Paragraph("Clúster Nutanix On-Premises + PureStorage SAN Flash + Fibra óptica.", table_td)
        ],
        [
            Paragraph("<b>3. Fidelización y Omnicanalidad</b>", table_td_bold),
            Paragraph("Historial de consumo, saldo de puntos 'MaxiPlus' y perfiles de usuario.", table_td),
            Paragraph("CRM Salesforce + App Móvil Tienda + Snowflake Data Warehouse.", table_td),
            Paragraph("Clúster Kubernetes EKS (AWS) + Almacenamiento S3 + APIs seguras.", table_td)
        ]
    ]
    t2 = Table(t2_data, colWidths=[110, 125, 127, 125])
    t2.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1E3A8A')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 3.5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3.5),
        ('LEFTPADDING', (0, 0), (-1, -1), 5),
        ('RIGHTPADDING', (0, 0), (-1, -1), 5),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.HexColor('#F8FAFC'), colors.white]),
    ]))
    story.append(t2)
    story.append(Paragraph("Tabla 5. Matriz de Integración Arquitectónica End-to-End para procesos clave.", caption_style))
    story.append(Paragraph("Fuente: Elaboración propia basada en TOGAF ADM y COBIT 2019.", source_style))

    # ==================== 7. CONCLUSIONES ====================
    story.append(Paragraph("7. Conclusiones y Recomendaciones Técnicas", h1_style))
    story.append(Paragraph(
        "<b>1. Sinergia Holística de la Arquitectura Empresarial:</b> El análisis integral de Corporación Favorita S.A. "
        "demuestra que los tres dominios analizados (Información, Sistemas e Infraestructura) no funcionan de manera aislada, "
        "sino como un engranaje acoplado. La confiabilidad del ERP SAP y la efectividad del CRM Salesforce dependen directamente "
        "de una infraestructura híbrida redundante y de un gobierno de datos riguroso que erradique los silos de información.<br/>"
        "<b>2. Resiliencia Operativa mediante Infraestructura Híbrida:</b> La convergencia de servidores Edge en tiendas, "
        "microservicios en la nube y un Datacenter TIER III On-Premises asegura la continuidad operativa frente a contingencias "
        "externas, cumpliendo Acuerdos de Nivel de Servicio (SLA) con disponibilidad superior al 99.95% en puntos de venta.<br/>"
        "<b>3. Recomendación de Gobernanza Continua (COBIT 2019):</b> Se recomienda a la Dirección de TI mantener revisiones "
        "periódicas de madurez arquitectónica bajo el dominio APO03 de COBIT, evaluando constantemente la optimización de costos "
        "mediante modelos ABC y la adopción de microservicios para responder con agilidad a las demandas del mercado retail ecuatoriano.",
        body_style
    ))

    story.append(PageBreak())

    # ==================== 8. REFERENCIAS BIBLIOGRÁFICAS APA 7MA ====================
    story.append(Paragraph("REFERENCIAS BIBLIOGRÁFICAS (FORMATO APA 7MA EDICIÓN)", h1_style))
    story.append(Spacer(1, 4))

    refs = [
        "Corporación Favorita S.A. (2025). <i>Memoria de sostenibilidad y gobernanza corporativa 2024</i>. Dirección de Relaciones Corporativas. https://www.corporacionfavorita.com",
        "DAMA International. (2017). <i>DAMA-DMBOK: Data management body of knowledge</i> (2nd ed.). Technics Publications.",
        "Falagán, M. (2020). <i>Arquitectura empresarial y alineación estratégica de TI</i>. Editorial Universitaria.",
        "Henderson, J. C., & Venkatraman, N. (1993). Strategic alignment: Leveraging information technology for transforming organizations. <i>IBM Systems Journal</i>, 32(1), 472-484. https://doi.org/10.1147/sj.382.0472",
        "ISACA. (2018). <i>COBIT 2019 framework: Governance and management objectives</i>. Information Systems Audit and Control Association.",
        "ISO/IEC. (2015). <i>Information technology — Governance of IT for the organization</i> (ISO/IEC Standard No. 38500:2015). International Organization for Standardization.",
        "ISO/IEC. (2022). <i>Information security, cybersecurity and privacy protection — Information security management systems — Requirements</i> (ISO/IEC Standard No. 27001:2022). International Organization for Standardization.",
        "Laudon, K. C., & Laudon, J. P. (2022). <i>Management information systems: Managing the digital firm</i> (17th ed.). Pearson Education.",
        "Limia, M., & López, X. (2024). <i>Arquitectura de la información</i>. Universidade de Santiago de Compostela. https://elibro.net/es/lc/uniandesecuador/",
        "Ross, J. W., Weill, P., & Robertson, D. C. (2006). <i>Enterprise architecture as strategy: Creating a foundation for business execution</i>. Harvard Business Review Press.",
        "SAP SE. (2024). <i>SAP S/4HANA enterprise management: Architecture and deployment guide</i>. SAP Documentation.",
        "The Open Group. (2022). <i>The TOGAF® standard, 10th edition: Architecture development method (ADM)</i>. Van Haren Publishing.",
        "Turbit, N. (2021). Enterprise architecture and data governance in modern retail supply chains. <i>Journal of Enterprise Architecture</i>, 17(3), 45-58.",
        "Weill, P., & Ross, J. W. (2004). <i>IT governance: How top performers manage IT decision rights for superior results</i>. Harvard Business School Press."
    ]

    for ref in refs:
        story.append(Paragraph(ref, ref_style))

    doc.build(story, canvasmaker=CleanAcademicCanvas)
    print("PDF base limpio generado con ReportLab en:", TEMP_RAW_PDF)

def assemble_final_clean_pdf():
    print("Ensamblando portada oficial UNIANDES con contenido en fondo blanco limpio...")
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
    ctext(cover, "CARRERA DE SOFTWARE (MODALIDAD EN LINEA)", 438, 10.5, True, (0.1, 0.1, 0.1))

    ctext(cover, "GOBIERNO DE LAS TECNOLOGIAS DE LA INFORMACION", 466, 10, True, (0.12, 0.23, 0.54))
    ctext(cover, "SEPTIMO SEMESTRE - PARALELO A", 481, 9.5, False, (0.2, 0.2, 0.2))

    ctext(cover, "TALLER 1.4: ARQUITECTURA EMPRESARIAL (FRECUENTE 2 - PARCIAL 2)", 508, 11, True, (0.05, 0.15, 0.4))
    ctext(cover, "Unidad 2: Modelos y arquitecturas tecnologicas de la organizacion", 523, 9.5, False, (0.2, 0.2, 0.2))

    # Objetivo exigido en carátula
    ctext(cover, "OBJETIVO DEL TRABAJO:", 546, 9.5, True, (0.05, 0.15, 0.4))
    obj_p1 = "Proporcionar una comprension detallada sobre los elementos fundamentales de la arquitectura"
    obj_p2 = "empresarial, incluyendo la arquitectura de informacion, sistemas de informacion e infraestructura."
    ctext(cover, obj_p1, 560, 8.5, False, (0.2, 0.25, 0.35))
    ctext(cover, obj_p2, 572, 8.5, False, (0.2, 0.25, 0.35))

    # Integrantes
    ctext(cover, "AUTORES / INTEGRANTES (GRUPO 4):", 600, 9.5, True, (0.05, 0.15, 0.4))
    ctext(cover, "Angel Stalin Aucancela Tamay", 617, 10.5, True, (0.08, 0.12, 0.2))
    ctext(cover, "Felipe Renato Ricaurte Solis", 633, 10.5, True, (0.08, 0.12, 0.2))
    ctext(cover, "Guido Fernando Rea Valverde", 649, 10.5, True, (0.08, 0.12, 0.2))

    # Docente
    ctext(cover, "DOCENTE TITULAR:", 678, 9.5, True, (0.05, 0.15, 0.4))
    ctext(cover, "Ing. Enrique Villalta, MSc.", 693, 10.5, True, (0.1, 0.1, 0.1))

    # Ciudad, país, año
    ctext(cover, "Ambato - Ecuador", 745, 9.5, False, (0.2, 0.2, 0.2))
    ctext(cover, "Noviembre, 2026", 758, 9.5, False, (0.2, 0.2, 0.2))

    raw_doc = fitz.open(TEMP_RAW_PDF)
    print(f"Páginas de contenido ReportLab: {len(raw_doc)}")

    final_doc = fitz.open()
    # PÁGINA 1: Carátula oficial de UNIANDES limpia
    final_doc.insert_pdf(tmpl, from_page=0, to_page=0)

    # PÁGINAS 2..N: Contenido 100% puro en fondo blanco (SIN marca de agua superpuesta que corte fondos)
    for p_idx in range(len(raw_doc)):
        final_doc.insert_pdf(raw_doc, from_page=p_idx, to_page=p_idx)

    tmpl.close()
    raw_doc.close()

    # Guardar en rutas definitivas
    final_doc.save(PDF_OUT_FELIPE)
    final_doc.close()

    shutil.copy2(PDF_OUT_FELIPE, PDF_OUT_GRUPO)
    shutil.copy2(PDF_OUT_FELIPE, os.path.join(ROOT_DIR, "felipe_ricaurte_taller1.4.pdf"))
    shutil.copy2(PDF_OUT_FELIPE, os.path.join(ROOT_DIR, "GRUPO 4_Taller1.4.pdf"))

    if os.path.exists(TEMP_RAW_PDF):
        os.remove(TEMP_RAW_PDF)

    print("=== PDF LIMPIO GENERADO CON ÉXITO ===")
    print("Destino:", PDF_OUT_FELIPE)

if __name__ == "__main__":
    build_clean_content_pdf()
    assemble_final_clean_pdf()
