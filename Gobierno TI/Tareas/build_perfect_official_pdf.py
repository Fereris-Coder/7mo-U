import os, sys
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak, KeepTogether
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfgen import canvas
import fitz

BASE_DIR = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI\Tareas"
ASSETS_DIR = os.path.join(BASE_DIR, "valent_assets")
RAW_PDF = os.path.join(BASE_DIR, "temp_valent_body_raw.pdf")
FINAL_PDF = os.path.join(BASE_DIR, "felipe_ricaurte_taller1.4.pdf")
TEMPLATE_PDF = r"C:\Users\renat\OneDrive\UNI\7mo semestre\documentos plantilla.pdf"

# Canvas for body pages (margins: left 50, right 50, top 60, bottom 65)
class CleanCanvas(canvas.Canvas):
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
            # Add page number at bottom right (above the template logo)
            self.saveState()
            self.setFont('Times-Roman', 9)
            self.setFillColor(colors.HexColor('#475569'))
            # Page number format: Página X de Y (accounting for cover as page 1)
            p_num = self._pageNumber + 1
            tot_num = num_pages + 1
            self.drawRightString(545, 65, f"Página {p_num} de {tot_num}")
            self.restoreState()
            super().showPage()
        super().save()

def generate_body_pdf():
    # A4: 595.27 x 841.89 points (matches template exactly)
    doc = SimpleDocTemplate(
        RAW_PDF,
        pagesize=A4,
        leftMargin=50,
        rightMargin=50,
        topMargin=55,
        bottomMargin=80
    )

    styles = getSampleStyleSheet()

    # Headings and styles
    p2_univ = ParagraphStyle(
        'P2Univ',
        fontName='Times-Bold',
        fontSize=13,
        leading=16,
        alignment=1,
        textColor=colors.HexColor('#0F172A'),
        spaceAfter=2
    )
    p2_sub = ParagraphStyle(
        'P2Sub',
        fontName='Times-Bold',
        fontSize=12,
        leading=15,
        alignment=1,
        textColor=colors.HexColor('#0F172A'),
        spaceAfter=2
    )
    p2_fac = ParagraphStyle(
        'P2Fac',
        fontName='Times-Bold',
        fontSize=11,
        leading=14,
        alignment=1,
        textColor=colors.HexColor('#0F172A'),
        spaceAfter=2
    )
    p2_car = ParagraphStyle(
        'P2Car',
        fontName='Times-Bold',
        fontSize=11,
        leading=14,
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
        fontSize=10,
        leading=14,
        alignment=4,  # Justified
        textColor=colors.HexColor('#1E293B'),
        spaceAfter=6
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
        fontSize=8.5,
        leading=11.5,
        alignment=0,
        textColor=colors.HexColor('#1E293B')
    )

    tbl_text_bold = ParagraphStyle(
        'TblTextBold',
        parent=tbl_text,
        fontName='Times-Bold',
        textColor=colors.HexColor('#0F172A')
    )

    bib_style = ParagraphStyle(
        'BibStyle',
        fontName='Times-Roman',
        fontSize=9,
        leading=12.5,
        alignment=0,
        textColor=colors.HexColor('#1E293B'),
        leftIndent=22,
        firstLineIndent=-22,
        spaceAfter=5
    )

    elements = []

    # La página 2 inicia directamente con el Objetivo de la Actividad

    # OBJETIVO GENERAL
    elements.append(Paragraph("Objetivo de la Actividad", h1))
    elements.append(Paragraph(
        "Proporcionar una comprensión detallada sobre los elementos fundamentales de la arquitectura empresarial, "
        "incluyendo la arquitectura de la información, la arquitectura de los sistemas de información y la arquitectura "
        "tecnológica, aplicándolos al caso de la florícola Valent Roses.",
        body
    ))

    # INTRODUCCIÓN
    elements.append(Paragraph("Introducción", h1))
    elements.append(Paragraph(
        "Hablar de arquitectura empresarial suele sonar a algo reservado para grandes corporaciones, "
        "pero en realidad cualquier empresa que dependa de datos para producir ya tiene una, aunque no la haya "
        "dibujado nunca. Lo que cambia es si esa arquitectura está pensada o si simplemente fue creciendo según "
        "las urgencias. Marcos como TOGAF la dividen en capas: negocio, información (datos), sistemas de información "
        "(aplicaciones) y tecnología (The Open Group, 2022). Este taller trabaja las tres últimas usando un caso que conocemos de cerca.",
        body
    ))
    elements.append(Paragraph(
        "Elegimos <b>Valent Roses</b>, una florícola ecuatoriana dedicada al cultivo y exportación de rosas, porque es "
        "la misma organización de nuestro proyecto integrador y porque en ella se está implementando un sistema propio "
        "de monitoreo de plagas (web, aplicación Android y API en .NET). Eso nos permite describir con bastante precisión "
        "una parte de la arquitectura y, al mismo tiempo, mirar con ojo crítico las partes que todavía dependen de hojas "
        "de cálculo o de sistemas aislados.",
        body
    ))

    # LA EMPRESA EN POCAS LÍNEAS
    elements.append(Paragraph("La empresa en pocas líneas", h2))
    elements.append(Paragraph(
        "El negocio de una florícola gira alrededor de un ciclo bastante exigente: el cultivo en invernaderos organizados "
        "por bloques, naves y camas; la cosecha diaria; la postcosecha, donde se clasifican, empacan y etiquetan los tallos; "
        "y la exportación, que depende de pedidos de clientes en el exterior, de agencias de carga y de certificados fitosanitarios "
        "emitidos por Agrocalidad. Una plaga que no se detecta a tiempo en una cama puede terminar en una caja rechazada en destino, "
        "así que la información de campo tiene un impacto económico directo. Por eso, en este caso, la arquitectura de la información "
        "no es un tema administrativo: está pegada a la calidad del producto.",
        body
    ))

    # TABLA 1: ÁREAS CLAVE
    t1_data = [
        [Paragraph("Área", tbl_text_bold), Paragraph("Qué información produce o necesita", tbl_text_bold)],
        [Paragraph("Producción / cultivo", tbl_text_bold), Paragraph("Estructura de bloques, naves, camas y cuadros; variedades sembradas; labores culturales; aplicaciones fitosanitarias.", tbl_text)],
        [Paragraph("Monitoreo fitosanitario", tbl_text_bold), Paragraph("Registros de plagas y enfermedades por cama y cuadro, niveles de incidencia, fotos, fecha y monitoreador responsable.", tbl_text)],
        [Paragraph("Postcosecha", tbl_text_bold), Paragraph("Tallos cosechados, clasificación por grado y longitud, cajas armadas, rechazos.", tbl_text)],
        [Paragraph("Ventas y exportación", tbl_text_bold), Paragraph("Clientes, pedidos, disponibilidad, guías aéreas, certificados fitosanitarios, facturación.", tbl_text)],
        [Paragraph("Administración y talento humano", tbl_text_bold), Paragraph("Personal, asistencia, nómina, costos, contabilidad.", tbl_text)]
    ]
    t1 = Table(t1_data, colWidths=[130, 365])
    t1.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#475569')),
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#FFFFFF')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    elements.append(t1)
    elements.append(Paragraph("<b>Tabla 1.</b> Áreas clave de Valent Roses y requerimientos de información. Elaboración propia.", caption))

    # 1. ARQUITECTURA DE LA INFORMACIÓN
    elements.append(Paragraph("1. Arquitectura de la información", h1))
    elements.append(Paragraph(
        "La arquitectura de la información define qué datos tiene la empresa, de dónde salen, dónde se guardan, "
        "quién responde por ellos y cómo llegan a quien toma decisiones. Bliznak et al. (2024) explican que la gobernanza "
        "de datos busca justamente eso: que la organización trate sus datos como un activo, con responsables, reglas de "
        "calidad y un ciclo de vida definido. El siguiente mapa conceptual resume cómo se ve eso en Valent Roses.",
        body
    ))

    # FIGURA 1
    fig1_path = os.path.join(ASSETS_DIR, "figura1_mapa_conceptual.png")
    if os.path.exists(fig1_path):
        elements.append(Image(fig1_path, width=470, height=345))
        elements.append(Paragraph("<b>Figura 1.</b> Mapa conceptual de la arquitectura de la información de Valent Roses. Elaboración propia.", caption))

    elements.append(Paragraph("1.1 Cómo se gestionan los datos", h2))
    elements.append(Paragraph(
        "El dato más valioso, y también el más delicado, es el que nace en el invernadero. Un monitoreador recorre "
        "las camas y registra qué plaga encontró, en qué cuadro y con qué nivel de incidencia. Antes esto se anotaba en papel "
        "y alguien lo pasaba a Excel al final del día, con todos los errores de transcripción que eso implica. Con el sistema "
        "de monitoreo propio, el registro se hace directamente en una aplicación Android que funciona sin conexión: los datos "
        "se guardan en el teléfono y se sincronizan con el servidor cuando hay red, algo clave porque la señal dentro de los "
        "invernaderos no es confiable.",
        body
    ))
    elements.append(Paragraph(
        "Para que esa información sirva, la empresa necesita un modelo de datos común. La estructura física de la finca "
        "(bloque, nave, cama y cuadro) funciona como la columna vertebral: casi todo dato operativo se puede ubicar en ella. "
        "Sobre esa estructura se cuelgan catálogos que deben ser únicos para toda la organización, como el listado de plagas y "
        "enfermedades o el de variedades. Si cada área tuviera su propia lista, los reportes dejarían de cuadrar, que es justamente "
        "el problema típico de los \"silos de información\" que describen Laudon y Laudon (2024).",
        body
    ))

    # TABLA 2: DOMINIOS DE DATOS
    t2_data = [
        [Paragraph("Dominio de datos", tbl_text_bold), Paragraph("Dónde se origina", tbl_text_bold), Paragraph("Dónde se almacena", tbl_text_bold), Paragraph("Responsable (dueño del dato)", tbl_text_bold)],
        [Paragraph("Estructura de finca", tbl_text_bold), Paragraph("Jefatura de producción", tbl_text), Paragraph("SQL Server (catálogo)", tbl_text), Paragraph("Jefe de producción", tbl_text)],
        [Paragraph("Monitoreo de plagas", tbl_text_bold), Paragraph("App Android en campo", tbl_text), Paragraph("Base local → SQL Server", tbl_text), Paragraph("Responsable fitosanitario", tbl_text)],
        [Paragraph("Cosecha y postcosecha", tbl_text_bold), Paragraph("Salas de postcosecha", tbl_text), Paragraph("Sistema de postcosecha / hojas de cálculo", tbl_text), Paragraph("Jefe de postcosecha", tbl_text)],
        [Paragraph("Clientes y pedidos", tbl_text_bold), Paragraph("Área comercial", tbl_text), Paragraph("ERP / módulo comercial", tbl_text), Paragraph("Gerencia comercial", tbl_text)],
        [Paragraph("Facturación y contabilidad", tbl_text_bold), Paragraph("Administración", tbl_text), Paragraph("ERP + SRI (comprobantes electrónicos)", tbl_text), Paragraph("Contador general", tbl_text)],
        [Paragraph("Personal y nómina", tbl_text_bold), Paragraph("Talento humano", tbl_text), Paragraph("Sistema de nómina", tbl_text), Paragraph("Jefe de talento humano", tbl_text)]
    ]
    t2 = Table(t2_data, colWidths=[105, 110, 150, 130])
    t2.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#475569')),
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#FFFFFF')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    elements.append(t2)
    elements.append(Paragraph("<b>Tabla 2.</b> Dominios de datos, ciclo de origen, almacenamiento y responsabilidad. Elaboración propia.", caption))

    elements.append(Paragraph("1.2 Flujo de la información dentro de la organización", h2))
    elements.append(Paragraph(
        "El flujo no es lineal sino un ciclo: lo que se observa en campo se convierte en una decisión que vuelve al campo "
        "como una labor (por ejemplo, una aplicación fitosanitaria en un bloque específico). La Figura 2 muestra ese recorrido "
        "para el caso del monitoreo de plagas, que es el proceso mejor sistematizado de la empresa.",
        body
    ))

    # FIGURA 2
    fig2_path = os.path.join(ASSETS_DIR, "figura2_ciclo_flujo.png")
    if os.path.exists(fig2_path):
        elements.append(Image(fig2_path, width=475, height=155))
        elements.append(Paragraph("<b>Figura 2.</b> Ciclo del flujo de información en el proceso de monitoreo de plagas. Elaboración propia.", caption))

    elements.append(Paragraph(
        "En las áreas comercial y administrativa el flujo es distinto: el pedido del cliente entra por el área de ventas, "
        "se cruza con la disponibilidad que reporta postcosecha, se arma la carga y finalmente se emite la factura electrónica, "
        "que el SRI autoriza en línea. Aquí todavía hay pasos manuales entre sistemas, como copiar la disponibilidad desde una "
        "hoja de cálculo, y ese es uno de los puntos que retomamos en el análisis.",
        body
    ))

    # 2. ARQUITECTURA DE LOS SISTEMAS DE INFORMACIÓN
    elements.append(Paragraph("2. Arquitectura de los sistemas de información", h1))
    elements.append(Paragraph(
        "La capa de aplicaciones responde a la pregunta de qué software soporta cada proceso y cómo se comunican esos "
        "programas entre sí. Syamfithriani et al. (2024) señalan que la arquitectura empresarial aporta valor en la transformación "
        "digital cuando logra que sistemas y procesos funcionen de forma coherente, no por la cantidad de software que se tenga. "
        "En Valent Roses conviven un sistema desarrollado a medida y sistemas de tipo empaquetado para la parte administrativa.",
        body
    ))

    # FIGURA 3
    fig3_path = os.path.join(ASSETS_DIR, "figura3_sistemas_informacion.png")
    if os.path.exists(fig3_path):
        elements.append(Image(fig3_path, width=470, height=320))
        elements.append(Paragraph("<b>Figura 3.</b> Sistemas de información principales de Valent Roses y sus relaciones. Elaboración propia.", caption))

    elements.append(Paragraph("2.1 Descripción de los sistemas", h2))

    # TABLA 3: SISTEMAS
    t3_data = [
        [Paragraph("Sistema", tbl_text_bold), Paragraph("Tipo", tbl_text_bold), Paragraph("Función y procesos que soporta", tbl_text_bold)],
        [Paragraph("Sistema de Monitoreo de Plagas", tbl_text_bold), Paragraph("Desarrollo propio (Android, Angular, .NET, SQL Server)", tbl_text), Paragraph("Registro de plagas y enfermedades por cama y cuadro, gestión de catálogos de la finca, control de usuarios por rol y reportes gráficos de incidencia para la toma de decisiones fitosanitarias.", tbl_text)],
        [Paragraph("ERP administrativo-financiero", tbl_text_bold), Paragraph("Software empaquetado", tbl_text), Paragraph("Contabilidad, compras de insumos (químicos, cartón, material de empaque), inventario y emisión de comprobantes electrónicos autorizados por el SRI.", tbl_text)],
        [Paragraph("Gestión comercial (CRM)", tbl_text_bold), Paragraph("Módulo del ERP u hojas de cálculo", tbl_text), Paragraph("Registro de clientes, pedidos fijos y pedidos de temporada (San Valentín, Día de la Madre), seguimiento de reclamos.", tbl_text)],
        [Paragraph("Producción y postcosecha", tbl_text_bold), Paragraph("Mixto (planillas y sistema de etiquetado)", tbl_text), Paragraph("Registro de tallos cosechados, clasificación por grado, armado de cajas y etiquetas de exportación.", tbl_text)],
        [Paragraph("Nómina y talento humano", tbl_text_bold), Paragraph("Software empaquetado", tbl_text), Paragraph("Fichas de personal, asistencia, roles de pago y obligaciones con el IESS.", tbl_text)],
        [Paragraph("Sistema gestor de base de datos", tbl_text_bold), Paragraph("Microsoft SQL Server", tbl_text), Paragraph("Almacena los datos del sistema de monitoreo; centraliza catálogos y registros históricos.", tbl_text)]
    ]
    t3 = Table(t3_data, colWidths=[115, 120, 260])
    t3.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#475569')),
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#FFFFFF')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    elements.append(t3)
    elements.append(Paragraph("<b>Tabla 3.</b> Portafolio de aplicaciones de información y procesos soportados. Elaboración propia.", caption))

    elements.append(Paragraph("2.2 Cómo se relacionan", h2))
    elements.append(Paragraph(
        "El sistema de monitoreo tiene una arquitectura en capas bien separada: los clientes (app y web) nunca tocan la base "
        "de datos directamente, sino que pasan por una API que valida al usuario y aplica las reglas de negocio. Esa decisión "
        "facilita mantener el sistema y agregar después otros clientes, por ejemplo un canal de mensajería, sin rehacer la lógica.",
        body
    ))
    elements.append(Paragraph(
        "El resto de sistemas, en cambio, se comunica sobre todo de forma manual. Ventas consulta la disponibilidad en una "
        "planilla de postcosecha, y talento humano carga en la nómina información que viene de registros de asistencia. En el "
        "diagrama esas conexiones aparecen en rojo punteado. No es algo raro en empresas medianas del sector, pero sí es donde "
        "aparecen los errores y los retrasos. Brée y Karger (2022) ubican la falta de alineación entre negocio y TI entre los retos "
        "más repetidos de la gestión de arquitectura empresarial: cada sistema funciona bien por separado, pero el proceso completo "
        "depende de personas que hacen de \"puente\".",
        body
    ))

    # 3. ARQUITECTURA TECNOLÓGICA (INFRAESTRUCTURA)
    elements.append(Paragraph("3. Arquitectura tecnológica (infraestructura)", h1))
    elements.append(Paragraph(
        "La capa tecnológica es el soporte físico y lógico de todo lo anterior: servidores, red, bases de datos, dispositivos "
        "y servicios de nube. En una florícola tiene una particularidad: buena parte de los usuarios trabaja dentro de invernaderos, "
        "lejos de las oficinas y con conectividad irregular, por lo que la red de campo pesa tanto como el centro de datos.",
        body
    ))

    # FIGURA 4
    fig4_path = os.path.join(ASSETS_DIR, "figura4_infraestructura_tecnologica.png")
    if os.path.exists(fig4_path):
        elements.append(Image(fig4_path, width=470, height=345))
        elements.append(Paragraph("<b>Figura 4.</b> Infraestructura tecnológica de Valent Roses y sus conexiones. Elaboración propia.", caption))

    elements.append(Paragraph("3.1 Componentes clave", h2))

    # TABLA 4: COMPONENTES
    t4_data = [
        [Paragraph("Componente", tbl_text_bold), Paragraph("Rol dentro de la operación", tbl_text_bold)],
        [Paragraph("Firewall / router", tbl_text_bold), Paragraph("Única puerta entre internet y la finca. Separa la DMZ de la red interna, publica solo el puerto HTTPS del servidor web y permite VPN para soporte remoto.", tbl_text)],
        [Paragraph("Servidor web (IIS)", tbl_text_bold), Paragraph("Aloja la API en .NET y el portal en Angular del sistema de monitoreo. Expone el servicio bajo un dominio propio con certificado SSL.", tbl_text)],
        [Paragraph("Servidor de base de datos", tbl_text_bold), Paragraph("SQL Server con la información de monitoreo. No se publica a internet; solo el servidor web y los equipos autorizados pueden conectarse.", tbl_text)],
        [Paragraph("Servidor de aplicaciones", tbl_text_bold), Paragraph("Ejecuta el ERP y el sistema de nómina, que se usan desde las PCs de oficina dentro de la LAN.", tbl_text)],
        [Paragraph("Red de campo", tbl_text_bold), Paragraph("Puntos de acceso exteriores y datos móviles. Como la cobertura es irregular, la aplicación móvil está diseñada para trabajar sin conexión.", tbl_text)],
        [Paragraph("Dispositivos", tbl_text_bold), Paragraph("Teléfonos o tablets Android en campo; PCs e impresoras de etiquetas en oficinas y postcosecha.", tbl_text)],
        [Paragraph("Respaldo y energía", tbl_text_bold), Paragraph("Copias diarias en un NAS y una copia fuera de la finca; UPS para evitar cortes en servidores durante fallas eléctricas, frecuentes en zonas rurales.", tbl_text)]
    ]
    t4 = Table(t4_data, colWidths=[125, 370])
    t4.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#475569')),
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#FFFFFF')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
    ]))
    elements.append(t4)
    elements.append(Paragraph("<b>Tabla 4.</b> Componentes de infraestructura tecnológica y roles operativos. Elaboración propia.", caption))

    elements.append(Paragraph("3.2 Cómo se conectan para respaldar la operación", h2))
    elements.append(Paragraph(
        "Seguimos un registro de punta a punta. El monitoreador guarda el dato en su teléfono dentro del invernadero. "
        "Cuando consigue señal, ya sea por un punto de acceso de la finca o por 4G, la aplicación envía los registros pendientes "
        "por HTTPS al dominio del sistema. La petición llega al firewall, que solo deja pasar ese tráfico hacia el servidor web "
        "en la DMZ. La API valida el token del usuario, revisa que la cama y la plaga existan en los catálogos y escribe en SQL "
        "Server, que está en la red interna y no es visible desde afuera. Desde las oficinas, el jefe técnico abre el portal "
        "web y ve la información actualizada en las gráficas.",
        body
    ))
    elements.append(Paragraph(
        "Esta separación por zonas responde a un principio básico de seguridad: si el servidor expuesto a internet fuera "
        "comprometido, el atacante todavía tendría que atravesar otra barrera para llegar a los datos. Es el tipo de control "
        "que la norma ISO/IEC 27001 pide documentar y que el NIST Cybersecurity Framework 2.0 agrupa dentro de la función "
        "Proteger (International Organization for Standardization, 2022; Pascoe et al., 2024).",
        body
    ))

    # 4. ANÁLISIS CRÍTICO
    elements.append(Paragraph("4. Análisis crítico", h1))
    elements.append(Paragraph(
        "Mirando las tres capas juntas, se nota que la arquitectura de Valent Roses está madura en un punto y fragmentada "
        "en el resto. El monitoreo de plagas tiene modelo de datos propio, separación en capas, control de acceso por roles "
        "y un diseño pensado para la realidad del campo. Lo demás todavía funciona como islas unidas por archivos de Excel "
        "y por la memoria de las personas. Khairina et al. (2024) recuerdan que una arquitectura empresarial se evalúa por cuánto "
        "ayuda a alinear la estrategia del negocio con la de TI, no por sus piezas aisladas, y aquí esa alineación todavía es parcial.",
        body
    ))

    # TABLA 5: FORTALEZAS Y DEBILIDADES
    t5_data = [
        [Paragraph("Fortalezas", tbl_text_bold), Paragraph("Debilidades y riesgos", tbl_text_bold)],
        [
            Paragraph("• Captura del dato en el origen, sin transcripción en papel.<br/>"
                      "• Diseño offline que se adapta a la falta de señal en invernaderos.<br/>"
                      "• API como única vía de acceso a la base de datos.<br/>"
                      "• Base de datos no expuesta a internet.<br/>"
                      "• Estructura de finca usada como modelo común de ubicación.", tbl_text),
            Paragraph("• Integración manual entre postcosecha, ventas y ERP.<br/>"
                      "• Catálogos duplicados (variedades, clientes) en varios sistemas.<br/>"
                      "• Dependencia de pocas personas que conocen el sistema propio.<br/>"
                      "• Sin dueños del dato formalmente designados.<br/>"
                      "• Los respaldos existen, pero no hay pruebas periódicas de restauración.", tbl_text)
        ]
    ]
    t5 = Table(t5_data, colWidths=[247, 248])
    t5.setStyle(TableStyle([
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#475569')),
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#FFFFFF')),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
    ]))
    elements.append(t5)
    elements.append(Paragraph("<b>Tabla 5.</b> Matriz de fortalezas y debilidades de la arquitectura de Valent Roses. Elaboración propia.", caption))

    elements.append(Paragraph("4.1 Propuestas de mejora", h2))
    elements.append(Paragraph(
        "<b>1. Definir dueños del dato y un catálogo maestro:</b> Que la estructura de finca, las variedades y los clientes "
        "tengan un solo origen oficial, del que los demás sistemas lean. Es una decisión más organizativa que técnica y es "
        "lo que más reduciría los reportes que no cuadran (Bernardo et al., 2024).",
        body
    ))
    elements.append(Paragraph(
        "<b>2. Integrar postcosecha con ventas mediante la API existente:</b> Ya hay una API funcionando, así que extenderla "
        "para publicar la disponibilidad diaria de tallos evitaría que ventas trabaje con una planilla del día anterior.",
        body
    ))
    elements.append(Paragraph(
        "<b>3. Documentar la arquitectura:</b> Mantener actualizados los diagramas de este taller en un repositorio compartido, "
        "junto con el manual de despliegue del servidor IIS. Así el conocimiento no depende de una sola persona.",
        body
    ))
    elements.append(Paragraph(
        "<b>4. Probar los respaldos:</b> Restaurar al menos una vez al mes la base de datos en un ambiente de pruebas. "
        "Un respaldo que nunca se probó no es una garantía.",
        body
    ))
    elements.append(Paragraph(
        "<b>5. Medir:</b> Definir dos o tres indicadores simples (porcentaje de camas monitoreadas a tiempo, tiempo entre "
        "detección y aplicación, disponibilidad del servidor) para que TI pueda demostrar su aporte al negocio, como recomiendan "
        "los modelos de evaluación de arquitectura empresarial (Khairina et al., 2024).",
        body
    ))

    # 5. CONCLUSIONES
    elements.append(Paragraph("5. Conclusiones", h1))
    elements.append(Paragraph(
        "Separar la arquitectura en información, sistemas y tecnología nos obligó a ver cosas que en el día a día pasan "
        "desapercibidas. La más clara es que el problema principal de la empresa no es la falta de tecnología, sino la "
        "falta de integración: hay buenos componentes, pero el dato no siempre circula solo entre ellos.",
        body
    ))
    elements.append(Paragraph(
        "El sistema de monitoreo de plagas sirve como modelo de lo que se puede replicar en otras áreas: capturar el "
        "dato donde ocurre, centralizarlo detrás de una API y exponerlo en reportes útiles para quien decide. Extender "
        "ese patrón a postcosecha y ventas, junto con reglas claras sobre quién es dueño de cada dato, sería el siguiente "
        "paso natural para que la arquitectura de Valent Roses deje de crecer por partes y empiece a responder a una visión de conjunto.",
        body
    ))

    # REFERENCIAS BIBLIOGRÁFICAS
    elements.append(Paragraph("Referencias bibliográficas", h1))
    elements.append(Paragraph(
        "Bernardo, B. M. V., São Mamede, H., Barroso, J. M. P., & Santos, V. M. P. D. (2024). "
        "Data governance & quality management—Innovation and breakthroughs across different fields. "
        "<i>Journal of Innovation & Knowledge</i>, 9(4), Artículo 100598. https://doi.org/10.1016/j.jik.2024.100598",
        bib_style
    ))
    elements.append(Paragraph(
        "Bliznak, K., Munk, M., & Pilkova, A. (2024). "
        "A systematic review of recent literature on data governance (2017–2023). "
        "<i>IEEE Access</i>, 12, 149875–149888. https://doi.org/10.1109/ACCESS.2024.3476373",
        bib_style
    ))
    elements.append(Paragraph(
        "Brée, T., & Karger, E. (2022). "
        "Challenges in enterprise architecture management: Overview and future research. "
        "<i>Journal of Governance and Regulation</i>, 11(2), 355–367. https://doi.org/10.22495/jgrv11i2siart15",
        bib_style
    ))
    elements.append(Paragraph(
        "International Organization for Standardization. (2022). "
        "<i>Information security, cybersecurity and privacy protection — Information security management systems — Requirements</i> "
        "(ISO/IEC 27001:2022). ISO.",
        bib_style
    ))
    elements.append(Paragraph(
        "Khairina, D. M., Purwanto, P., & Nugraheni, D. M. K. (2024). "
        "Systematic literature review on evaluation models and methods in enterprise architecture research. "
        "<i>Bulletin of Electrical Engineering and Informatics</i>, 13(4), 2851–2864. https://doi.org/10.11591/eei.v13i4.6943",
        bib_style
    ))
    elements.append(Paragraph(
        "Laudon, K. C., & Laudon, J. P. (2024). "
        "<i>Management information systems: Managing the digital firm</i> (17.ª ed., edición global). Pearson.",
        bib_style
    ))
    elements.append(Paragraph(
        "Pascoe, C., Quinn, S., & Scarfone, K. (2024). "
        "<i>The NIST Cybersecurity Framework (CSF) 2.0</i> (NIST CSWP 29). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.CSWP.29",
        bib_style
    ))
    elements.append(Paragraph(
        "Syamfithriani, T. S., Wibisono, Y., Munir, M., Wibowo, L. A., & Rahayu, A. (2024). "
        "Systematic literature review: The role of enterprise architecture in digital transformation in the era of the fourth industrial revolution. "
        "En <i>Proceedings of the 8th Global Conference on Business, Management, and Entrepreneurship (GCBME 2023)</i> (pp. 418–425). Atlantis Press. https://doi.org/10.2991/978-94-6463-443-3_55",
        bib_style
    ))
    elements.append(Paragraph(
        "The Open Group. (2022). "
        "<i>The TOGAF standard</i> (10.ª ed.). The Open Group.",
        bib_style
    ))

    doc.build(elements, canvasmaker=CleanCanvas)
    print("Body PDF generated:", RAW_PDF)

def stamp_with_template():
    # 1. Prepare Cover Page from template page 0
    tmpl_doc = fitz.open(TEMPLATE_PDF)
    cover_page = tmpl_doc[0]

    # Redact template placeholders (keeping UNIVERSIDAD REGIONAL AUTÓNOMA / DE LOS ANDES “UNIANDES”)
    for b in cover_page.get_text("blocks"):
        txt = b[4].strip()
        if txt and not txt.startswith("UNIVERSIDAD") and not txt.startswith("DE LOS ANDES"):
            cover_page.add_redact_annot(fitz.Rect(b[0], b[1], b[2], b[3]))
    cover_page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE)

    w = cover_page.rect.width

    # Insert official text into template placeholders
    f_text = "FACULTAD DE SISTEMAS MERCANTILES"
    cover_page.insert_text(fitz.Point((w - fitz.get_text_length(f_text, fontname='helv', fontsize=11))/2, 422), f_text, fontname='helv', fontsize=11, color=(0.1, 0.1, 0.1))

    c_text = "CARRERA DE SOFTWARE"
    cover_page.insert_text(fitz.Point((w - fitz.get_text_length(c_text, fontname='helv', fontsize=11))/2, 448), c_text, fontname='helv', fontsize=11, color=(0.1, 0.1, 0.1))

    a_text = "GOBIERNO DE LAS TECNOLOGÍAS DE LA INFORMACIÓN"
    cover_page.insert_text(fitz.Point((w - fitz.get_text_length(a_text, fontname='helv', fontsize=10.5))/2, 474), a_text, fontname='helv', fontsize=10.5, color=(0.1, 0.1, 0.1))

    n_text = "SÉPTIMO NIVEL (MODALIDAD HÍBRIDA)"
    cover_page.insert_text(fitz.Point((w - fitz.get_text_length(n_text, fontname='helv', fontsize=10.5))/2, 498), n_text, fontname='helv', fontsize=10.5, color=(0.1, 0.1, 0.1))

    t_label = "TEMA:"
    cover_page.insert_text(fitz.Point((w - fitz.get_text_length(t_label, fontname='hebo', fontsize=11))/2, 545), t_label, fontname='hebo', fontsize=11, color=(0.12, 0.23, 0.54))

    t_box = fitz.Rect(60, 552, 535, 615)
    t_full = "TALLER 1.4: ARQUITECTURA DE LA INFORMACIÓN, DE LOS SISTEMAS DE INFORMACIÓN Y TECNOLÓGICA DE VALENT ROSES"
    cover_page.insert_textbox(t_box, t_full, fontname='hebo', fontsize=9.5, color=(0.1, 0.1, 0.1), align=1)

    aut_label = "AUTORES (GRUPO 4):"
    cover_page.insert_text(fitz.Point((w - fitz.get_text_length(aut_label, fontname='hebo', fontsize=10.5))/2, 630), aut_label, fontname='hebo', fontsize=10.5, color=(0.12, 0.23, 0.54))

    aut_box = fitz.Rect(80, 635, 515, 680)
    aut_names = "Angel Stalin Aucancela Tamay\nFelipe Renato Ricaurte Solis\nGuido Fernando Rea Valverde"
    cover_page.insert_textbox(aut_box, aut_names, fontname='helv', fontsize=9.5, color=(0.1, 0.1, 0.1), align=1)

    tut_text = "DOCENTE TUTOR: Ing. Enrique Villalta, MSc."
    cover_page.insert_text(fitz.Point((w - fitz.get_text_length(tut_text, fontname='helv', fontsize=10))/2, 705), tut_text, fontname='helv', fontsize=10, color=(0.1, 0.1, 0.1))

    loc_text = "Ambato, Ecuador - 2026"
    cover_page.insert_text(fitz.Point((w - fitz.get_text_length(loc_text, fontname='helv', fontsize=9.5))/2, 755), loc_text, fontname='helv', fontsize=9.5, color=(0.2, 0.2, 0.2))

    # 2. Open body doc generated by ReportLab
    body_doc = fitz.open(RAW_PDF)

    # 3. Create final doc
    final_doc = fitz.open()
    # Add Cover Page
    final_doc.insert_pdf(tmpl_doc, from_page=0, to_page=0)

    # For each body page, create a page with template background (page 2 of tmpl_doc)
    # and overlay the ReportLab content cleanly on top!
    for b_idx in range(len(body_doc)):
        # Insert a fresh page from template page 2 (with background watermark and UNIANDES footer logo)
        final_doc.insert_pdf(tmpl_doc, from_page=2, to_page=2)
        curr_page = final_doc[-1]
        # Overlay the rendered content of body page on top of it!
        curr_page.show_pdf_page(curr_page.rect, body_doc, b_idx)

    final_doc.save(FINAL_PDF)
    print(f"=== PDF OFICIAL STAMPED GENERADO: {FINAL_PDF} ({len(final_doc)} páginas) ===")

if __name__ == "__main__":
    generate_body_pdf()
    stamp_with_template()
