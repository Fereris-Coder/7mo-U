import os, sys
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak, KeepTogether
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfgen import canvas
import fitz

BASE_DIR = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI\04_Proyecto_Integrador\Entrega_4"
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
RAW_PDF = os.path.join(BASE_DIR, "temp_entrega4_body_raw.pdf")
FINAL_PDF = os.path.join(BASE_DIR, "GRUPO 4_Entrega4_Proyecto_GobiernoTI.pdf")
INDIV_PDF = os.path.join(BASE_DIR, "felipe_ricaurte_entrega4.pdf")
TEMPLATE_PDF = r"C:\Users\renat\OneDrive\UNI\7mo semestre\documentos plantilla.pdf"

class AcademicCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.saveState()
            self.setFont('Times-Roman', 9)
            self.setFillColor(colors.HexColor('#475569'))
            # Page number format (accounting for cover as page 1)
            p_num = self._pageNumber + 1
            tot_num = num_pages + 1
            self.drawRightString(545, 65, f"Página {p_num} de {tot_num}")
            self.restoreState()
            super().showPage()
        super().save()

def generate_body_pdf():
    # Margins: 50 pt left/right, 55 pt top, 80 pt bottom (preserves UNIANDES footer logo)
    doc = SimpleDocTemplate(
        RAW_PDF,
        pagesize=A4,
        leftMargin=50,
        rightMargin=50,
        topMargin=55,
        bottomMargin=80
    )

    styles = getSampleStyleSheet()

    p2_univ = ParagraphStyle(
        'P2Univ',
        fontName='Times-Bold',
        fontSize=12.5,
        leading=15,
        alignment=1,
        textColor=colors.HexColor('#0F172A'),
        spaceAfter=2
    )
    p2_sub = ParagraphStyle(
        'P2Sub',
        fontName='Times-Bold',
        fontSize=11,
        leading=14,
        alignment=1,
        textColor=colors.HexColor('#0F172A'),
        spaceAfter=2
    )
    p2_fac = ParagraphStyle(
        'P2Fac',
        fontName='Times-Bold',
        fontSize=10.5,
        leading=13.5,
        alignment=1,
        textColor=colors.HexColor('#0F172A'),
        spaceAfter=2
    )
    p2_car = ParagraphStyle(
        'P2Car',
        fontName='Times-Bold',
        fontSize=10.5,
        leading=13.5,
        alignment=1,
        textColor=colors.HexColor('#0F172A'),
        spaceAfter=10
    )

    h1 = ParagraphStyle(
        'H1',
        fontName='Times-Bold',
        fontSize=11.5,
        leading=15,
        alignment=0,
        textColor=colors.HexColor('#0F172A'),
        spaceBefore=14,
        spaceAfter=5,
        keepWithNext=True
    )

    h2 = ParagraphStyle(
        'H2',
        fontName='Times-Bold',
        fontSize=10.5,
        leading=13.5,
        alignment=0,
        textColor=colors.HexColor('#0F172A'),
        spaceBefore=10,
        spaceAfter=4,
        keepWithNext=True
    )

    body = ParagraphStyle(
        'Body',
        fontName='Times-Roman',
        fontSize=9.5,
        leading=13.5,
        alignment=4,  # Justified
        textColor=colors.HexColor('#1E293B'),
        spaceAfter=5
    )

    caption = ParagraphStyle(
        'Caption',
        fontName='Times-Italic',
        fontSize=8.5,
        leading=11,
        alignment=1,
        textColor=colors.HexColor('#334155'),
        spaceBefore=3,
        spaceAfter=8
    )

    tbl_text = ParagraphStyle(
        'TblText',
        fontName='Times-Roman',
        fontSize=8,
        leading=11,
        alignment=0,
        textColor=colors.HexColor('#1E293B')
    )

    tbl_text_bold = ParagraphStyle(
        'TblTextBold',
        parent=tbl_text,
        fontName='Times-Bold',
        textColor=colors.HexColor('#0F172A')
    )

    tbl_header = ParagraphStyle(
        'TblHeader',
        parent=tbl_text,
        fontName='Times-Bold',
        textColor=colors.white
    )

    bib_style = ParagraphStyle(
        'BibStyle',
        fontName='Times-Roman',
        fontSize=8.5,
        leading=12,
        alignment=0,
        textColor=colors.HexColor('#1E293B'),
        leftIndent=20,
        firstLineIndent=-20,
        spaceAfter=4.5
    )

    elements = []

    # ENCABEZADO INSTITUCIONAL PÁGINA 2
    elements.append(Paragraph("UNIVERSIDAD REGIONAL AUTÓNOMA DE LOS ANDES “UNIANDES”", p2_univ))
    elements.append(Paragraph("FACULTAD DE SISTEMAS MERCANTILES · CARRERA DE SOFTWARE", p2_sub))
    elements.append(Paragraph("GOBIERNO DE TECNOLOGÍAS TIC · PROYECTO INTEGRADOR", p2_fac))
    elements.append(Paragraph("TEMA: DISEÑO DE UN MODELO DE GOBIERNO Y GESTIÓN DE TI PARA SUPERMERCADOS LA CANASTA S.A.", p2_car))

    # TABLA DE METADATOS INSTITUCIONALES (7 filas x 2 columnas)
    meta_data = [
        [Paragraph("Asignatura:", tbl_text_bold), Paragraph("Gobierno de Tecnologías TIC · Séptimo Semestre (Paralelo A)", tbl_text)],
        [Paragraph("Docente Tutor:", tbl_text_bold), Paragraph("Ing. Enrique Villalta, MSc.", tbl_text)],
        [Paragraph("Proyecto Integrador:", tbl_text_bold), Paragraph("Entrega 4: Arquitectura Empresarial e Instrumentos de Gestión y Organizacional", tbl_text)],
        [Paragraph("Organización Caso de Estudio:", tbl_text_bold), Paragraph("Supermercados La Canasta S.A. (Cadena Comercial Minorista - 6 Sucursales)", tbl_text)],
        [Paragraph("Grupo de Trabajo:", tbl_text_bold), Paragraph("Grupo N° 4", tbl_text)],
        [Paragraph("Estudiante(s):", tbl_text_bold), Paragraph("Angel Stalin Aucancela Tamay · Felipe Renato Ricaurte Solis · Guido Fernando Rea Valverde", tbl_text)],
        [Paragraph("Fecha de Entrega:", tbl_text_bold), Paragraph("30 de noviembre de 2026", tbl_text)]
    ]
    t0 = Table(meta_data, colWidths=[140, 355])
    t0.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#475569')),
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#FFFFFF')),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    elements.append(t0)
    elements.append(Spacer(1, 10))

    # ÍNDICE GENERAL DEL PROYECTO
    elements.append(Paragraph("ÍNDICE GENERAL", h1))
    idx_text = (
        "<b>10. Arquitectura Empresarial de Supermercados La Canasta S.A.</b> ................................................................ 2<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;10.1 Arquitectura de la Información y Gobernanza de Datos .................................................................... 2<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;10.2 Arquitectura de los Sistemas de Información (Portafolio de Aplicaciones) ............................................ 4<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;10.3 Arquitectura Tecnológica e Infraestructura Híbrida ......................................................................... 6<br/>"
        "<b>11. Instrumentos de Gestión del Departamento de TI</b> ................................................................................ 7<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;11.1 Modelos de Asignación de Costos de TI ........................................................................................ 7<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;11.2 Acuerdos de Nivel de Servicio (SLA) y Catálogo de Servicios ............................................................. 9<br/>"
        "&nbsp;&nbsp;&nbsp;&nbsp;11.3 Indicadores Clave de Desempeño (KPIs) y Tablero de Control de TI .................................................. 10<br/>"
        "<b>12. Conclusiones y Síntesis Arquitectónica</b> ............................................................................................ 11<br/>"
        "<b>Referencias Bibliográficas (Normas APA 7ma Edición)</b> ............................................................................... 12"
    )
    elements.append(Paragraph(idx_text, body))
    elements.append(Spacer(1, 8))

    # ==========================================================================
    # 10. ARQUITECTURA EMPRESARIAL
    # ==========================================================================
    elements.append(Paragraph("10. ARQUITECTURA EMPRESARIAL DE SUPERMERCADOS LA CANASTA S.A.", h1))
    elements.append(Paragraph(
        "La Arquitectura Empresarial (AE) representa el mapa maestro conceptual, organizativo y tecnológico que permite alinear "
        "las capacidades operativas y estratégicas de las Tecnologías de la Información con la misión y metas de negocio de la organización. "
        "Conforme establece el estándar internacional TOGAF (The Open Group, 2022), estructurar la arquitectura empresarial demanda descomponer "
        "la complejidad institucional en dominios claramente definidos pero estrechamente integrados: Arquitectura de Negocio, Arquitectura de la Información, "
        "Arquitectura de Sistemas de Información y Arquitectura Tecnológica. En el contexto de Supermercados La Canasta S.A., empresa minorista "
        "con 6 sucursales en la provincia de Tungurahua y 185 colaboradores, el diagnóstico organizacional previo (Entregas 1 y 2) evidenció "
        "la existencia de severos 'silos de información', desconexión en tiempo real de los puntos de venta (POS) y ausencia de un catálogo maestro "
        "de datos unificado. La presente entrega formula el diseño integral de las arquitecturas de información, sistemas e infraestructura, "
        "junto con los instrumentos de gestión que garantizan su gobernabilidad operativa y financiera.",
        body
    ))

    # 10.1 Arquitectura de la Información
    elements.append(Paragraph("10.1 Arquitectura de la Información y Gobernanza de Datos", h2))
    elements.append(Paragraph(
        "La Arquitectura de la Información define la estructura, el ciclo de vida, la calidad, la seguridad y el flujo mediante el cual "
        "los datos se capturan, procesan y transforman en conocimiento accionable para la toma de decisiones directivas y operativas. "
        "Como fundamentan Bliznak et al. (2024) y Bernardo et al. (2024), una gobernanza de datos eficaz exige erradicar la fragmentación mediante "
        "la designación de propietarios del dato (Data Owners), la estandarización de catálogos maestros y el establecimiento de reglas de validación en el origen. "
        "Para superar el rezago actual —donde cada sucursal consolida inventarios al cierre del día mediante planillas Excel no sincronizadas—, "
        "se establece una arquitectura de datos moderna basada en el paradigma Lakehouse y procesamiento transaccional en tiempo real.",
        body
    ))

    fig3_path = os.path.join(ASSETS_DIR, "figura3_arquitectura_informacion_canasta.png")
    if os.path.exists(fig3_path):
        elements.append(Image(fig3_path, width=475, height=285))
        elements.append(Paragraph("<b>Figura 3.</b> Arquitectura de la Información y Gobernanza de Datos de Supermercados La Canasta S.A. Fuente: Elaboración propia.", caption))

    elements.append(Paragraph(
        "El modelo se estructura en tres capas funcionales complementadas por un marco transversal de Gobierno y Calidad de Datos:<br/>"
        "• <b>Capa de Ingesta y Fuentes Operativas:</b> Captura los eventos transaccionales en tiempo real desde 28 cajas POS, balanzas electrónicas, "
        "lectores omnidireccionales, portal de proveedores B2B, app móvil y biométricos de talento humano.<br/>"
        "• <b>Capa de Procesamiento y Almacenamiento Central (Cloud Lakehouse):</b> Procesamiento en streaming mediante Apache Kafka, catálogo maestro "
        "de artículos (MDM) y base relacional Azure SQL con respaldos inmutables en Amazon S3.<br/>"
        "• <b>Capa de Explotación y Analítica de Negocio:</b> Tableros directivos en Power BI con análisis predictivo de rotación, alertas de quiebre de stock "
        "y liquidaciones automáticas para el Servicio de Rentas Internas (SRI).",
        body
    ))

    # Tabla 3
    t3_data = [
        [Paragraph("Dominio de Datos", tbl_header), Paragraph("Origen del Dato", tbl_header), Paragraph("Almacenamiento y Repositorio", tbl_header), Paragraph("Propietario / Dueño del Dato", tbl_header)],
        [Paragraph("Catálogo de Artículos y Precios", tbl_text_bold), Paragraph("Jefatura de Compras", tbl_text), Paragraph("Base Central ERP (Maestro MDM)", tbl_text), Paragraph("Jefe Comercial / Compras", tbl_text)],
        [Paragraph("Ventas y Transacciones POS", tbl_text_bold), Paragraph("28 Cajas POS (6 tiendas)", tbl_text), Paragraph("Base Local SQLite → Azure SQL", tbl_text), Paragraph("Administradores de Sucursal", tbl_text)],
        [Paragraph("Inventario, Stock y Mermas", tbl_text_bold), Paragraph("Bodega Central y Tiendas", tbl_text), Paragraph("Módulo Inventario ERP Cloud", tbl_text), Paragraph("Jefe de Logística y Almacén", tbl_text)],
        [Paragraph("Clientes y Club La Canasta", tbl_text_bold), Paragraph("App Móvil, Web y Cajas", tbl_text), Paragraph("Módulo CRM y Base Fidelización", tbl_text), Paragraph("Jefe de Marketing y Ventas", tbl_text)],
        [Paragraph("Facturación y Comprobantes SRI", tbl_text_bold), Paragraph("API Facturación Electrónica", tbl_text), Paragraph("Repositorio XML SRI + Azure SQL", tbl_text), Paragraph("Contador General", tbl_text)],
        [Paragraph("Talento Humano y Nómina", tbl_text_bold), Paragraph("Relojes Biométricos y RRHH", tbl_text), Paragraph("Módulo Nómina ERP + Nube RRHH", tbl_text), Paragraph("Jefe de Talento Humano", tbl_text)]
    ]
    t3 = Table(t3_data, colWidths=[110, 110, 150, 125])
    t3.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1E3A8A')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#475569')),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.HexColor('#F8FAFC'), colors.HexColor('#FFFFFF')]),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    elements.append(t3)
    elements.append(Paragraph("<b>Tabla 3.</b> Matriz de Dominios de Datos, Repositorios y Gobernanza de Responsables. Fuente: Elaboración propia.", caption))

    # 10.2 Arquitectura de Sistemas de Información
    elements.append(Paragraph("10.2 Arquitectura de los Sistemas de Información (Portafolio de Aplicaciones)", h2))
    elements.append(Paragraph(
        "La Arquitectura de Sistemas de Información define el catálogo ordenado de aplicaciones de software, su funcionalidad de soporte "
        "a los procesos operativos y la interoperabilidad mediante la cual intercambian servicios y transacciones (Syamfithriani et al., 2024). "
        "En la situación actual de Supermercados La Canasta S.A., los puntos de venta operaban sobre un software empaquetado antiguo desconectado "
        "de la contabilidad central, lo que obligaba a digitadores a ingresar manualmente facturas de compras y notas de crédito. "
        "La solución arquitectónica propuesta adopta un esquema orientado a servicios (SOA) orquestado por un núcleo ERP Cloud unificado.",
        body
    ))

    fig4_path = os.path.join(ASSETS_DIR, "figura4_arquitectura_sistemas_canasta.png")
    if os.path.exists(fig4_path):
        elements.append(Image(fig4_path, width=475, height=305))
        elements.append(Paragraph("<b>Figura 4.</b> Mapa Integrado de Sistemas de Información y Flujo de Servicios. Fuente: Elaboración propia.", caption))

    # Tabla 4
    t4_data = [
        [Paragraph("Sistema / Aplicación", tbl_header), Paragraph("Tipo de Software", tbl_header), Paragraph("Procesos Soportados", tbl_header), Paragraph("Criticidad", tbl_header), Paragraph("Integración", tbl_header)],
        [Paragraph("ERP Cloud Central", tbl_text_bold), Paragraph("Empaquetado SaaS", tbl_text), Paragraph("Contabilidad, Compras, Inventario, Finanzas", tbl_text), Paragraph("Tier 1 (Crítica)", tbl_text), Paragraph("Base SQL / REST", tbl_text)],
        [Paragraph("POS Front-Desk Cajas", tbl_text_bold), Paragraph("Cliente Ligero Híbrido", tbl_text), Paragraph("Cobro, Facturación, Control de Gaveta", tbl_text), Paragraph("Tier 1 (Crítica)", tbl_text), Paragraph("API REST + Offline", tbl_text)],
        [Paragraph("Facturación Electrónica SRI", tbl_text_bold), Paragraph("Microservicio API", tbl_text), Paragraph("Generación XML, Firma y Autorización SRI", tbl_text), Paragraph("Tier 1 (Alta)", tbl_text), Paragraph("SOAP / HTTPS REST", tbl_text)],
        [Paragraph("CRM & E-commerce", tbl_text_bold), Paragraph("Desarrollo Cloud Web/App", tbl_text), Paragraph("Ventas en Línea, Puntos y Fidelización", tbl_text), Paragraph("Tier 2 (Media-Alta)", tbl_text), Paragraph("API Gateway JWT", tbl_text)],
        [Paragraph("Portal B2B Proveedores", tbl_text_bold), Paragraph("Portal Web Extranet", tbl_text), Paragraph("Citas de Entrega y Facturas de Compras", tbl_text), Paragraph("Tier 3 (Media)", tbl_text), Paragraph("REST hacia ERP", tbl_text)]
    ]
    t4 = Table(t4_data, colWidths=[95, 85, 145, 85, 85])
    t4.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1E3A8A')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#475569')),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.HexColor('#F8FAFC'), colors.HexColor('#FFFFFF')]),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    elements.append(t4)
    elements.append(Paragraph("<b>Tabla 4.</b> Portafolio de Sistemas de Información, Procesos y Niveles de Criticidad. Fuente: Elaboración propia.", caption))

    # 10.3 Arquitectura Tecnológica
    elements.append(Paragraph("10.3 Arquitectura Tecnológica e Infraestructura Híbrida", h2))
    elements.append(Paragraph(
        "La Arquitectura Tecnológica comprende los componentes de infraestructura física, virtualizada y de comunicaciones que sustentan "
        "la ejecución confiable y segura de las aplicaciones y el flujo de datos. En concordancia con los marcos de ciberseguridad NIST CSF 2.0 "
        "(Pascoe et al., 2024) y la norma ISO/IEC 27001 (ISO, 2022), la topología tecnológica de Supermercados La Canasta S.A. se diseña bajo un "
        "modelo híbrido distribuido que combina la elasticidad de la nube pública con la resiliencia en el borde (Edge Computing) de cada sucursal.",
        body
    ))

    fig5_path = os.path.join(ASSETS_DIR, "figura5_arquitectura_tecnologica_canasta.png")
    if os.path.exists(fig5_path):
        elements.append(Image(fig5_path, width=475, height=305))
        elements.append(Paragraph("<b>Figura 5.</b> Topología de Infraestructura Tecnológica, Comunicaciones y Seguridad Perimetral. Fuente: Elaboración propia.", caption))

    # ==========================================================================
    # 11. INSTRUMENTOS DE GESTIÓN DEL DEPARTAMENTO DE TI
    # ==========================================================================
    elements.append(Paragraph("11. INSTRUMENTOS DE GESTIÓN DEL DEPARTAMENTO DE TI", h1))
    elements.append(Paragraph(
        "Para que la Dirección de Tecnologías de la Información opere como un socio estratégico del negocio y no como un centro de gastos descontrolado, "
        "requiere instrumentos formales de gestión que transparenten el costo de los servicios informáticos, comprometan niveles de servicio con "
        "las unidades de negocio y monitoricen el rendimiento técnico mediante métricas cuantitativas (Pérez, 2025; ISACA, 2018).",
        body
    ))

    # 11.1 Modelos de Asignación de Costos
    elements.append(Paragraph("11.1 Modelos de Asignación de Costos de TI", h2))
    elements.append(Paragraph(
        "La gestión financiera de TI busca determinar con precisión cuánto cuesta entregar cada servicio tecnológico a las distintas áreas "
        "y sucursales de Supermercados La Canasta S.A. Conforme expone Pérez (2025), las empresas que prorratean el gasto de informática como un simple "
        "gasto general terminan generando ineficiencias, sobreutilización de recursos y falta de responsabilidad presupuestaria. "
        "Para resolver esto, se adopta un modelo mixto de Asignación de Costos Basado en Actividades (Activity-Based Costing - ABC) y Costeo por Usuario/Servicio.",
        body
    ))

    # Tabla 5: Costos
    t5_data = [
        [Paragraph("Centro de Servicio TI", tbl_header), Paragraph("Componentes Incluidos", tbl_header), Paragraph("Inductor de Costo (Cost Driver)", tbl_header), Paragraph("Tarifa Imputada", tbl_header), Paragraph("Área Usuaria Asignada", tbl_header)],
        [Paragraph("Puesto de Venta POS", tbl_text_bold), Paragraph("Hardware POS, lector, impresora, red y soporte", tbl_text), Paragraph("Número de cajas activas", tbl_text), Paragraph("$85,00 / caja / mes", tbl_text), Paragraph("Operaciones / Cada Tienda", tbl_text)],
        [Paragraph("Puesto Administrativo", tbl_text_bold), Paragraph("PC escritorio, Office 365, ERP y LAN", tbl_text), Paragraph("Número de PCs de oficina", tbl_text), Paragraph("$55,00 / usuario / mes", tbl_text), Paragraph("Administración / RRHH", tbl_text)],
        [Paragraph("Servicio ERP Cloud", tbl_text_bold), Paragraph("Licencia SaaS, nube Azure y base SQL", tbl_text), Paragraph("Número de licencias concurrentes", tbl_text), Paragraph("$70,00 / usuario / mes", tbl_text), Paragraph("Comercial / Compras / Bodega", tbl_text)],
        [Paragraph("Conectividad SD-WAN", tbl_text_bold), Paragraph("Fibra óptica, backup 4G LTE y firewall", tbl_text), Paragraph("Sucursal física interconectada", tbl_text), Paragraph("$140,00 / tienda / mes", tbl_text), Paragraph("Cada una de las 6 Tiendas", tbl_text)],
        [Paragraph("Facturación SRI", tbl_text_bold), Paragraph("Firma digital, timbrado y custodia XML", tbl_text), Paragraph("Volumen de comprobantes XML", tbl_text), Paragraph("$0,012 / comprobante", tbl_text), Paragraph("Contabilidad / Operaciones", tbl_text)]
    ]
    t5 = Table(t5_data, colWidths=[95, 125, 100, 85, 90])
    t5.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1E3A8A')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#475569')),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.HexColor('#F8FAFC'), colors.HexColor('#FFFFFF')]),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    elements.append(t5)
    elements.append(Paragraph("<b>Tabla 5.</b> Modelo de Asignación de Costos de TI por Servicio e Inductores. Fuente: Elaboración propia basada en Pérez (2025).", caption))

    # 11.2 Acuerdos de Nivel de Servicio (SLA)
    elements.append(Paragraph("11.2 Acuerdos de Nivel de Servicio (SLA) y Catálogo de Servicios", h2))
    elements.append(Paragraph(
        "Un Acuerdo de Nivel de Servicio (Service Level Agreement - SLA) es el compromiso contractual interno suscrito entre el Departamento de TI "
        "y las direcciones usuarias para definir formalmente la disponibilidad, los tiempos de atención y la calidad esperada de los servicios informáticos (AXELOS, 2019). "
        "En una cadena de supermercados donde 10 minutos de inactividad en cajas causan el abandono de carritos de compras y pérdidas económicas irreversibles, "
        "los SLAs diferencian de manera rigurosa la atención por nivel de severidad del incidente.",
        body
    ))

    # Tabla 6: SLAs
    t6_data = [
        [Paragraph("Servicio de TI", tbl_header), Paragraph("Disponibilidad Comprometida", tbl_header), Paragraph("Nivel de Severidad", tbl_header), Paragraph("Tiempo Máx. Respuesta", tbl_header), Paragraph("Tiempo Máx. Solución (RTO)", tbl_header)],
        [Paragraph("Cobro y Facturación POS", tbl_text_bold), Paragraph("99.90% (Lun a Dom 07:00 a 22:00)", tbl_text), Paragraph("Severidad 1 (Tienda detenida)", tbl_text), Paragraph("Menor a 10 min", tbl_text), Paragraph("Menor a 45 min", tbl_text)],
        [Paragraph("Servidor ERP Cloud", tbl_text_bold), Paragraph("99.80% (Horario continuo 24/7)", tbl_text), Paragraph("Severidad 1 (Falla total ERP)", tbl_text), Paragraph("Menor a 15 min", tbl_text), Paragraph("Menor a 60 min", tbl_text)],
        [Paragraph("Conectividad WAN", tbl_text_bold), Paragraph("99.70% (Mensual acumulado)", tbl_text), Paragraph("Severidad 2 (Caída enlace fibra)", tbl_text), Paragraph("Menor a 15 min (Failover)", tbl_text), Paragraph("Menor a 2 horas (ISP)", tbl_text)],
        [Paragraph("Soporte a Estaciones PC", tbl_text_bold), Paragraph("98.50% (Horario administrativo)", tbl_text), Paragraph("Severidad 3 (Usuario individual)", tbl_text), Paragraph("Menor a 1 hora", tbl_text), Paragraph("Menor a 4 horas", tbl_text)]
    ]
    t6 = Table(t6_data, colWidths=[100, 115, 105, 85, 90])
    t6.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1E3A8A')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#475569')),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.HexColor('#F8FAFC'), colors.HexColor('#FFFFFF')]),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    elements.append(t6)
    elements.append(Paragraph("<b>Tabla 6.</b> Acuerdos de Nivel de Servicio (SLA) para Sistemas Operativos de La Canasta S.A. Fuente: Elaboración propia.", caption))

    # 11.3 Indicadores Clave de Desempeño (KPIs)
    elements.append(Paragraph("11.3 Indicadores Clave de Desempeño (KPIs) y Tablero de Control de TI", h2))
    elements.append(Paragraph(
        "Siguiendo los lineamientos del marco COBIT 2019 (ISACA, 2018), el éxito del gobierno tecnológico se mide a través del Cuadro de Mando "
        "Integral de TI (IT Balanced Scorecard), asegurando que los esfuerzos operativos se traduzcan en valor tangible para el negocio minorista. "
        "Se establecen métricas distribuidas en cuatro perspectivas fundamentales:",
        body
    ))

    # Tabla 7: KPIs
    t7_data = [
        [Paragraph("Perspectiva CMI", tbl_header), Paragraph("Objetivo Estratégico", tbl_header), Paragraph("Indicador Clave (KPI)", tbl_header), Paragraph("Meta Mensual", tbl_header), Paragraph("Fórmula de Cálculo", tbl_header)],
        [Paragraph("Financiera", tbl_text_bold), Paragraph("Optimizar costo operación TI", tbl_text), Paragraph("Variación presupuestaria TI", tbl_text), Paragraph("± 5% del presupuesto", tbl_text), Paragraph("(Gasto Real - Plan) / Plan", tbl_text)],
        [Paragraph("Financiera", tbl_text_bold), Paragraph("Reducir mermas de inventario", tbl_text), Paragraph("Ahorro por precisión stock", tbl_text), Paragraph("≥ $15.000 / trimestre", tbl_text), Paragraph("Mermas Previas - Mermas ERP", tbl_text)],
        [Paragraph("Clientes / Negocio", tbl_text_bold), Paragraph("Continuidad de servicio cajas", tbl_text), Paragraph("Disponibilidad Sistema POS", tbl_text), Paragraph("≥ 99.90% mensual", tbl_text), Paragraph("(Horas Op - Horas Caída)/Horas Op", tbl_text)],
        [Paragraph("Clientes / Negocio", tbl_text_bold), Paragraph("Velocidad atención al cliente", tbl_text), Paragraph("Tiempo medio cobro por caja", tbl_text), Paragraph("≤ 45 seg / transacción", tbl_text), Paragraph("Tiempo Total / Total Clientes", tbl_text)],
        [Paragraph("Procesos Internos", tbl_text_bold), Paragraph("Resolución oportuna de fallas", tbl_text), Paragraph("Cumplimiento SLAs soporte", tbl_text), Paragraph("≥ 95% de incidentes", tbl_text), Paragraph("(Tickets en SLA / Total) * 100", tbl_text)],
        [Paragraph("Aprendizaje / TI", tbl_text_bold), Paragraph("Cultura de ciberseguridad", tbl_text), Paragraph("Respuesta simulacro phishing", tbl_text), Paragraph("≤ 3% vulnerables", tbl_text), Paragraph("(Clics / Total Evaluados) * 100", tbl_text)]
    ]
    t7 = Table(t7_data, colWidths=[85, 110, 105, 95, 100])
    t7.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1E3A8A')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#475569')),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.HexColor('#F8FAFC'), colors.HexColor('#FFFFFF')]),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('LEFTPADDING', (0,0), (-1,-1), 4),
        ('RIGHTPADDING', (0,0), (-1,-1), 4),
    ]))
    elements.append(t7)
    elements.append(Paragraph("<b>Tabla 7.</b> Tablero de Indicadores Clave de Desempeño (KPIs) para TI. Fuente: Elaboración propia.", caption))

    # ==========================================================================
    # 12. CONCLUSIONES
    # ==========================================================================
    elements.append(Paragraph("12. CONCLUSIONES Y SÍNTESIS ARQUITECTÓNICA", h1))
    elements.append(Paragraph(
        "1. La formulación de la Arquitectura Empresarial bajo el estándar TOGAF permitió transformar una operación minorista históricamente fragmentada "
        "en un ecosistema digital integrado, donde los datos fluyen en tiempo real desde los puntos de venta hacia el núcleo ERP Cloud sin intermediación manual.<br/>"
        "2. La implementación del modelo de operación híbrida (Cloud + Edge Offline) para las 28 cajas registradoras erradica la vulnerabilidad de parálisis comercial "
        "ante cortes de Internet, blindando la continuidad del negocio y asegurando el cumplimiento tributario ante el Servicio de Rentas Internas.<br/>"
        "3. La formalización de instrumentos de gestión como el costeo por actividad (ABC), los acuerdos de nivel de servicio (SLA) con metas de 99.90% "
        "y los KPIs alineados con COBIT 2019 consolidan la transición del departamento de TI de un simple taller de reparaciones a un motor estratégico de rentabilidad.",
        body
    ))

    # ==========================================================================
    # REFERENCIAS BIBLIOGRÁFICAS
    # ==========================================================================
    elements.append(Paragraph("REFERENCIAS BIBLIOGRÁFICAS (NORMAS APA 7MA EDICIÓN)", h1))
    bibs = [
        "AXELOS. (2019). ITIL Foundation: ITIL 4 Edition. TSO (The Stationery Office).",
        "Bernardo, B. M. V., São Mamede, H., Barroso, J. M. P., & Santos, V. M. P. D. (2024). Data governance & quality management—Innovation and breakthroughs across different fields. Journal of Innovation & Knowledge, 9(4), Artículo 100598. https://doi.org/10.1016/j.jik.2024.100598",
        "Bliznak, K., Munk, M., & Pilkova, A. (2024). A systematic review of recent literature on data governance (2017–2023). IEEE Access, 12, 149875–149888. https://doi.org/10.1109/ACCESS.2024.3476373",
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
        elements.append(Paragraph(b, bib_style))

    doc.build(elements, canvasmaker=AcademicCanvas)
    print("Body PDF generated:", RAW_PDF)

def stamp_with_template():
    tmpl_doc = fitz.open(TEMPLATE_PDF)
    cover_page = tmpl_doc[0]

    # Redact template placeholders
    cover_page.add_redact_annot(fitz.Rect(90, 395, 500, 720), fill=None)
    cover_page.add_redact_annot(fitz.Rect(180, 740, 420, 775), fill=None)
    cover_page.apply_redactions()

    w = cover_page.rect.width

    # Insert official text into template placeholders
    f_text = "FACULTAD DE SISTEMAS MERCANTILES"
    cover_page.insert_text(fitz.Point((w - fitz.get_text_length(f_text, fontname='helv', fontsize=11))/2, 422), f_text, fontname='helv', fontsize=11, color=(0.1, 0.1, 0.1))

    c_text = "CARRERA DE SOFTWARE"
    cover_page.insert_text(fitz.Point((w - fitz.get_text_length(c_text, fontname='helv', fontsize=11))/2, 448), c_text, fontname='helv', fontsize=11, color=(0.1, 0.1, 0.1))

    a_text = "GOBIERNO DE TECNOLOGÍAS TIC"
    cover_page.insert_text(fitz.Point((w - fitz.get_text_length(a_text, fontname='helv', fontsize=10.5))/2, 474), a_text, fontname='helv', fontsize=10.5, color=(0.1, 0.1, 0.1))

    n_text = "PROYECTO INTEGRADOR DE SÉPTIMO NIVEL"
    cover_page.insert_text(fitz.Point((w - fitz.get_text_length(n_text, fontname='helv', fontsize=10.5))/2, 498), n_text, fontname='helv', fontsize=10.5, color=(0.1, 0.1, 0.1))

    t_label = "TEMA (ENTREGA 4 - PARCIAL 2):"
    cover_page.insert_text(fitz.Point((w - fitz.get_text_length(t_label, fontname='hebo', fontsize=10.5))/2, 542), t_label, fontname='hebo', fontsize=10.5, color=(0.12, 0.23, 0.54))

    t_box = fitz.Rect(50, 550, 545, 615)
    t_full = "ARQUITECTURA EMPRESARIAL E INSTRUMENTOS DE GESTIÓN Y ORGANIZACIONAL APLICADOS A SUPERMERCADOS LA CANASTA S.A."
    cover_page.insert_textbox(t_box, t_full, fontname='hebo', fontsize=9.5, color=(0.1, 0.1, 0.1), align=1)

    aut_label = "AUTORES (GRUPO 4):"
    cover_page.insert_text(fitz.Point((w - fitz.get_text_length(aut_label, fontname='hebo', fontsize=10.5))/2, 630), aut_label, fontname='hebo', fontsize=10.5, color=(0.12, 0.23, 0.54))

    aut_box = fitz.Rect(80, 635, 515, 680)
    aut_names = "Angel Stalin Aucancela Tamay\nFelipe Renato Ricaurte Solis\nGuido Fernando Rea Valverde"
    cover_page.insert_textbox(aut_box, aut_names, fontname='helv', fontsize=9.5, color=(0.1, 0.1, 0.1), align=1)

    tut_text = "DOCENTE TUTOR: Ing. Enrique Villalta, MSc."
    cover_page.insert_text(fitz.Point((w - fitz.get_text_length(tut_text, fontname='helv', fontsize=10))/2, 705), tut_text, fontname='helv', fontsize=10, color=(0.1, 0.1, 0.1))

    loc_text = "Ambato, Ecuador - Noviembre 2026"
    cover_page.insert_text(fitz.Point((w - fitz.get_text_length(loc_text, fontname='helv', fontsize=9.5))/2, 755), loc_text, fontname='helv', fontsize=9.5, color=(0.2, 0.2, 0.2))

    body_doc = fitz.open(RAW_PDF)

    final_doc = fitz.open()
    final_doc.insert_pdf(tmpl_doc, from_page=0, to_page=0)

    # For each body page, stamp over page 2 of tmpl_doc (UNIANDES background + footer logo)
    for b_idx in range(len(body_doc)):
        final_doc.insert_pdf(tmpl_doc, from_page=2, to_page=2)
        curr_page = final_doc[-1]
        curr_page.show_pdf_page(curr_page.rect, body_doc, b_idx)

    final_doc.save(FINAL_PDF)
    print(f"=== FINAL PDF GENERATED: {FINAL_PDF} ({len(final_doc)} páginas) ===")
    
    # Save individual copy
    final_doc.save(INDIV_PDF)
    print(f"=== INDIVIDUAL PDF GENERATED: {INDIV_PDF} ===")

if __name__ == "__main__":
    generate_body_pdf()
    stamp_with_template()
