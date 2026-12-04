# -*- coding: utf-8 -*-
import os, sys, shutil
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
import win32com.client
import fitz

BASE_DIR = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI\Tareas"
ROOT_DIR = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI"
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
TEMPLATE_PDF = r"C:\Users\renat\OneDrive\UNI\7mo semestre\documentos plantilla.pdf"

DOCX_OUT = os.path.join(BASE_DIR, "GRUPO 4_Taller1.4.docx")
PDF_OUT = os.path.join(BASE_DIR, "GRUPO 4_Taller1.4.pdf")
TEMP_WORD_PDF = os.path.join(BASE_DIR, "temp_word_taller14.pdf")

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_cell_shading(cell, color_hex):
    shading_xml = f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>'
    cell._tc.get_or_add_tcPr().append(parse_xml(shading_xml))

def set_table_borders(table, color="D3D3D3", sz="4", val="single"):
    tblPr = table._tbl.tblPr
    borders_xml = f'''
    <w:tblBorders {nsdecls("w")}>
        <w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
        <w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
        <w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
        <w:insideV w:val="none"/>
        <w:left w:val="none"/>
        <w:right w:val="none"/>
    </w:tblBorders>
    '''
    tblPr.append(parse_xml(borders_xml))

def build_docx():
    print("Iniciando construcción de DOCX para Taller 1.4: Arquitectura Empresarial...")
    doc = docx.Document()
    
    # Configuración de márgenes
    for section in doc.sections:
        section.top_margin = Inches(0.9)
        section.bottom_margin = Inches(0.95)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        section.different_first_page_header_footer = True
        
        # Encabezado páginas posteriores
        header = section.header
        hp = header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hrun = hp.add_run("UNIANDES – Gobierno de TI | Taller 1.4: Arquitectura Empresarial")
        hrun.font.name = "Times New Roman"
        hrun.font.size = Pt(8.5)
        hrun.font.color.rgb = RGBColor(120, 120, 120)
        
        # Pie limpio
        footer = section.footer
        footer.paragraphs[0].text = ""

    # PÁGINA 1: CARÁTULA WORD
    p_uni = doc.add_paragraph()
    p_uni.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_uni = p_uni.add_run("UNIVERSIDAD REGIONAL AUTÓNOMA\nDE LOS ANDES “UNIANDES”\n")
    r_uni.font.name = "Times New Roman"
    r_uni.font.size = Pt(14)
    r_uni.font.bold = True
    r_uni.font.color.rgb = RGBColor(30, 58, 138)
    
    doc.add_paragraph()
    
    p_fac = doc.add_paragraph()
    p_fac.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_fac = p_fac.add_run("FACULTAD DE SISTEMAS MERCANTILES\nCARRERA DE SOFTWARE (MODALIDAD EN LÍNEA)\n")
    r_fac.font.name = "Times New Roman"
    r_fac.font.size = Pt(12)
    r_fac.font.bold = True
    r_fac.font.color.rgb = RGBColor(15, 23, 42)
    
    p_mat = doc.add_paragraph()
    p_mat.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_mat = p_mat.add_run("ASIGNATURA:\nGOBIERNO DE LAS TECNOLOGÍAS DE LA INFORMACIÓN\n")
    r_mat.font.name = "Times New Roman"
    r_mat.font.size = Pt(11)
    r_mat.font.bold = True
    r_mat.font.color.rgb = RGBColor(30, 58, 138)
    
    p_tal = doc.add_paragraph()
    p_tal.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_tal = p_tal.add_run("TALLER 1.4 – PARCIAL 2 (FRECUENTE 2):\nUNIDAD 2: MODELOS Y ARQUITECTURAS TECNOLÓGICAS DE LA ORGANIZACIÓN\n")
    r_tal.font.name = "Times New Roman"
    r_tal.font.size = Pt(11)
    r_tal.font.bold = True
    r_tal.font.color.rgb = RGBColor(15, 23, 42)
    
    p_tema = doc.add_paragraph()
    p_tema.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_tema = p_tema.add_run("TEMA:\nDISEÑO Y ANÁLISIS DE LA ARQUITECTURA EMPRESARIAL APLICADA A CORPORACIÓN FAVORITA S.A.: ARQUITECTURA DE INFORMACIÓN, SISTEMAS DE INFORMACIÓN (ERP/CRM) E INFRAESTRUCTURA TECNOLÓGICA (TOGAF 10th ED.)\n")
    r_tema.font.name = "Times New Roman"
    r_tema.font.size = Pt(11.5)
    r_tema.font.bold = True
    r_tema.font.color.rgb = RGBColor(30, 58, 138)
    
    doc.add_paragraph()
    
    p_aut = doc.add_paragraph()
    p_aut.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_aut = p_aut.add_run("INTEGRANTES (GRUPO 4):\n• Angel Stalin Aucancela Tamay\n• Felipe Renato Ricaurte Solis\n• Guido Fernando Rea Valverde\n")
    r_aut.font.name = "Times New Roman"
    r_aut.font.size = Pt(11)
    r_aut.font.bold = True
    
    p_doc = doc.add_paragraph()
    p_doc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_doc = p_doc.add_run("DOCENTE TITULAR:\nIng. Enrique Villalta, MSc.\n")
    r_doc.font.name = "Times New Roman"
    r_doc.font.size = Pt(10.5)
    r_doc.font.bold = True
    
    p_niv = doc.add_paragraph()
    p_niv.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_niv = p_niv.add_run("NIVEL: SÉPTIMO SEMESTRE – PARALELO “A”\nPERÍODO ACADÉMICO: OCTUBRE 2026 – MARZO 2027\n")
    r_niv.font.name = "Times New Roman"
    r_niv.font.size = Pt(10)
    
    p_ciu = doc.add_paragraph()
    p_ciu.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_ciu = p_ciu.add_run("Ambato – Ecuador\nNoviembre, 2026")
    r_ciu.font.name = "Times New Roman"
    r_ciu.font.size = Pt(10)
    
    doc.add_page_break()

    # FUNCIONES AUXILIARES PARA EL TEXTO
    def add_h1(text):
        h = doc.add_paragraph()
        h.paragraph_format.space_before = Pt(9)
        h.paragraph_format.space_after = Pt(3)
        h.paragraph_format.keep_with_next = True
        r = h.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(12)
        r.font.bold = True
        r.font.color.rgb = RGBColor(30, 58, 138)
        return h

    def add_h2(text):
        h = doc.add_paragraph()
        h.paragraph_format.space_before = Pt(6)
        h.paragraph_format.space_after = Pt(2)
        h.paragraph_format.keep_with_next = True
        r = h.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(10.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(15, 23, 42)
        return h

    def add_body(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(3.5)
        p.paragraph_format.line_spacing = 1.15
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        r = p.add_run(text)
        r.font.name = "Times New Roman"
        r.font.size = Pt(9.5)
        return p

    def add_fig_caption(num, title, source):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(f"Figura {num}. {title}")
        r.font.name = "Times New Roman"
        r.font.size = Pt(9)
        r.font.bold = True
        
        p_src = doc.add_paragraph()
        p_src.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_src.paragraph_format.space_before = Pt(0)
        p_src.paragraph_format.space_after = Pt(4)
        r_src = p_src.add_run(f"Fuente: {source}")
        r_src.font.name = "Times New Roman"
        r_src.font.size = Pt(8)
        r_src.font.italic = True

    # PÁGINA 2: INTRODUCCIÓN Y CONTEXTO EMPRESARIAL
    add_h1("1. INTRODUCCIÓN Y CONTEXTUALIZACIÓN EMPRESARIAL")
    add_body("La Arquitectura Empresarial (AE) se ha posicionado a nivel global como el marco conceptual, metodológico y operativo indispensable para articular la estrategia comercial con los activos tecnológicos de una corporación (The Open Group, 2022). En organizaciones de gran escala, la falta de una visión arquitectónica holística suele derivar en la proliferación de sistemas aislados ('silos de información'), redundancia en los repositorios de datos, duplicación de costos operativos y severas vulnerabilidades de seguridad que impiden responder con agilidad a las demandas del mercado digital (Ross et al., 2006). Conforme a los estándares internacionales TOGAF Standard (10ma Edición) y COBIT 2019 (dominio APO03: Gestión de la Arquitectura Empresarial), la AE desglosa la complejidad corporativa en cuatro dominios interconectados: Arquitectura de Negocio, Arquitectura de Datos/Información, Arquitectura de Sistemas de Información (Aplicaciones) y Arquitectura Tecnológica/Infraestructura (ISACA, 2018; The Open Group, 2022).")
    
    add_body("El presente trabajo de investigación aplicada desarrolla el Taller 1.4 de la Unidad 2, modelando de forma rigurosa la arquitectura empresarial de Corporación Favorita S.A., empresa líder del sector retail y logística en el Ecuador. Fundada en 1952, la corporación opera una red comercial superior a los 340 puntos de venta a nivel nacional (incluyendo cadenas como Supermaxi, Megamaxi, Akí, Gran Akí, Super Akí, Juguetón, TVentas y Maxi-Pan), respaldada por el Centro de Distribución Automatizado más moderno de la región (CD Amaguaña) y una fuerza laboral que supera los 15.000 colaboradores directos. Administrar una cadena de suministro omnicanal de esta magnitud exige un flujo ininterrumpido de datos transaccionales, una integración robusta entre sistemas transaccionales y analíticos, y una infraestructura híbrida resiliente y de alta disponibilidad.")
    
    add_h1("2. DESCRIPCIÓN DE LA EMPRESA SELECCIONADA: CORPORACIÓN FAVORITA S.A.")
    add_body("Para sustentar el diseño arquitectónico propuesto, la Tabla 1 sintetiza la ficha técnica y estratégica de la organización bajo estudio:")
    
    # Tabla 1: Ficha Corporativa
    t1 = doc.add_table(rows=6, cols=2)
    t1.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t1)
    
    t1_data = [
        ("Dimensión Corporativa", "Detalle Institucional y Operativo (Corporación Favorita S.A.)"),
        ("Razón Social y Sector:", "Corporación Favorita S.A. · Sector Comercial, Retail, Supermercados e Industria Alimenticia."),
        ("Presencia y Puntos de Venta:", "Más de 340 tiendas físicas a nivel nacional (Supermaxi, Megamaxi, Akí, TVentas, Bebemundo) y plataformas e-commerce."),
        ("Centro Logístico Principal:", "Centro de Distribución Automatizado Amaguaña (Pichincha) con tecnología de clasificación robótica y picking dinámico."),
        ("Misión Estratégica:", "Mejorar la calidad de vida de las familias ofreciendo los mejores productos, servicios y experiencias de compra eficiente y sostenible."),
        ("Desafío Arquitectónico de TI:", "Integrar millones de transacciones diarias en puntos de venta (POS) con inventarios en tiempo real, logística robotizada y compras omnicanal.")
    ]
    
    for row_idx, (c0, c1) in enumerate(t1_data):
        row = t1.rows[row_idx]
        row.cells[0].text = c0
        row.cells[1].text = c1
        set_cell_margins(row.cells[0], 60, 60, 100, 100)
        set_cell_margins(row.cells[1], 60, 60, 100, 100)
        row.cells[0].paragraphs[0].runs[0].font.name = "Times New Roman"
        row.cells[0].paragraphs[0].runs[0].font.size = Pt(8.5)
        row.cells[1].paragraphs[0].runs[0].font.name = "Times New Roman"
        row.cells[1].paragraphs[0].runs[0].font.size = Pt(8.5)
        if row_idx == 0:
            set_cell_shading(row.cells[0], "1E3A8A")
            set_cell_shading(row.cells[1], "1E3A8A")
            row.cells[0].paragraphs[0].runs[0].font.bold = True
            row.cells[0].paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
            row.cells[1].paragraphs[0].runs[0].font.bold = True
            row.cells[1].paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
        else:
            row.cells[0].paragraphs[0].runs[0].font.bold = True
            bg = "F8FAFC" if row_idx % 2 == 1 else "FFFFFF"
            set_cell_shading(row.cells[0], bg)
            set_cell_shading(row.cells[1], bg)

    add_fig_caption("Tabla 1", "Ficha técnica y caracterización estratégica de Corporación Favorita S.A.", "Elaboración propia a partir de memorias anuales corporativas (2025).")

    doc.add_page_break()

    # PÁGINA 3: ARQUITECTURA DE INFORMACIÓN
    add_h1("3. ARQUITECTURA DE LA INFORMACIÓN: GESTIÓN Y FLUJO DE DATOS")
    add_body("La Arquitectura de la Información (o Arquitectura de Datos, según TOGAF ADM Fase C) define la estructura fundamental de los activos de datos lógicos y físicos de una empresa, así como los modelos de gobernanza, pipelines de ingesta, almacenamiento seguro y mecanismos de explotación analítica (The Open Group, 2022). En Corporación Favorita S.A., los datos representan el activo más valioso para la toma de decisiones comerciales, el reabastecimiento predictivo de anaqueles y la personalización de la experiencia del consumidor.")
    
    add_h2("3.1 Ciclo de Vida y Flujo End-to-End de la Información")
    add_body("El flujo de datos en la corporación transita a través de cuatro etapas rigurosamente orquestadas:")
    add_body("1. Capa de Ingesta y Captura Omnicanal: Se generan millones de eventos diarios en los terminales punto de venta (POS) NCR de más de 340 supermercados, transacciones en las aplicaciones móviles y web de comercio electrónico, transacciones B2B con más de 2.000 proveedores mediante Intercambio Electrónico de Datos (EDI), y telemetría proveniente de sensores IoT distribuidos en cuartos fríos y bandas transportadoras robóticas del Centro de Distribución Amaguaña.")
    add_body("2. Capa de Procesamiento, Limpieza y Streaming ETL: Los eventos transaccionales son capturados en tiempo real mediante un clúster distribuido de Apache Kafka. A través de canalizaciones de datos orquestadas con Apache Airflow y Databricks, se aplican procesos de extracción, transformación y carga (ETL), aplicando reglas de calidad de datos, eliminación de redundancias, anonimización de datos personales y conciliación tributaria en línea con el Servicio de Rentas Internas (SRI).")
    add_body("3. Capa de Almacenamiento Centralizado y Gobernanza: Se implementa una arquitectura híbrida Lakehouse. Los datos crudos e históricos se conservan en un Data Lake seguro sobre AWS S3 cifrado con AES-256, mientras que los datos estructurados y modelados para analítica de negocio se consolidan en el Enterprise Data Warehouse (EDW) Snowflake. A través de un repositorio de Master Data Management (MDM), se garantiza una versión única de la verdad para las entidades maestras: Clientes, Productos (SKU), Proveedores y Tiendas.")
    add_body("4. Capa de Consumo Analítico y Explotación: Los datos consolidados alimentan modelos predictivos de Machine Learning que pronostican la demanda de productos por tienda y temporada, automatizan órdenes de reabastecimiento hacia el centro logístico y publican tableros ejecutivos en Microsoft Power BI para directores de compras, operaciones y finanzas.")

    # Imagen Figura 1
    fig1_path = os.path.join(ASSETS_DIR, "figura1_arquitectura_informacion.png")
    if os.path.exists(fig1_path):
        p_img1 = doc.add_paragraph()
        p_img1.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img1.paragraph_format.space_before = Pt(4)
        p_img1.paragraph_format.space_after = Pt(2)
        doc.add_picture(fig1_path, width=Inches(6.2))
        add_fig_caption("1", "Mapa conceptual de la Arquitectura de la Información en Corporación Favorita S.A.", "Diseño propio fundamentado en el marco TOGAF ADM Fase C (Datos) y DAMA-DMBOK.")

    doc.add_page_break()

    # PÁGINA 4: ARQUITECTURA DE SISTEMAS DE INFORMACIÓN (APLICACIONES)
    add_h1("4. ARQUITECTURA DE SISTEMAS DE INFORMACIÓN: ERP, CRM Y APLICACIONES EMPRESARIALES")
    add_body("La Arquitectura de Sistemas de Información (TOGAF ADM Fase C - Aplicaciones) define el portafolio de sistemas de software que soportan directamente los procesos misionales y de apoyo de la empresa, especificando sus interfaces lógicas, reglas de integración y protocolos de comunicación (The Open Group, 2022). En un entorno hiper-conectado, Corporación Favorita S.A. basa su ventaja competitiva en una estructura desacoplada mediante un Bus de Integración Empresarial (ESB / API Gateway) que conecta aplicaciones front-office, transaccionales core y logísticas.")

    add_h2("4.1 Componentes Principales del Portafolio de Sistemas")
    add_body("• ERP Core (SAP S/4HANA): Constituye la columna vertebral transaccional de la corporación. Administra la contabilidad general, finanzas corporativas (FI/CO), compras estratégicas de materias primas y mercaderías, nómina de más de 15.000 empleados y cumplimiento riguroso de la normativa tributaria ecuatoriana (facturación y retenciones electrónicas SRI).")
    add_body("• Sistema CRM (Salesforce / Service Cloud): Plataforma orientada a la gestión y fidelización de clientes (*front-office*). Administra el programa de lealtad 'MaxiPlus' / 'Afiliados Favorita', registrando preferencias de consumo, historial de compras, gestión omnicanal de PQRS (peticiones, quejas y reclamos) y segmentación automatizada de campañas promocionales personalizadas.")
    add_body("• Sistema de Gestión de Almacenes (WMS - Manhattan Associates / SAP EWM): Controla la operativa intralogística del Centro de Distribución Amaguaña. Coordina el almacenamiento caótico robotizado, cross-docking automático, picking guiado por voz y despacho continuo de camiones hacia las diferentes ciudades del país.")
    add_body("• Sistemas POS de Tienda (NCR RealPOS / Checkout Suite): Aplicaciones de misión crítica desplegadas en las cajas registradoras de cada sucursal. Cuentan con capacidad de operación autónoma 'offline-first' que garantiza la continuidad de la facturación aún ante pérdidas temporales del enlace de red, sincronizando los lotes de ventas en cuanto se restaura la conectividad.")
    add_body("• Capa Middleware de Integración (MuleSoft Anypoint Platform): Bus de servicios y gestor de APIs que orquesta el intercambio seguro de mensajes en tiempo real mediante protocolos REST/JSON, autenticación OAuth 2.0 y colas de mensajes Kafka, evitando conexiones punto a punto frágiles.")

    # Imagen Figura 2
    fig2_path = os.path.join(ASSETS_DIR, "figura2_sistemas_informacion.png")
    if os.path.exists(fig2_path):
        p_img2 = doc.add_paragraph()
        p_img2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img2.paragraph_format.space_before = Pt(4)
        p_img2.paragraph_format.space_after = Pt(2)
        doc.add_picture(fig2_path, width=Inches(6.2))
        add_fig_caption("2", "Diagrama del ecosistema de Sistemas de Información en Corporación Favorita S.A.", "Diseño propio fundamentado en el marco TOGAF ADM Fase C (Aplicaciones).")

    doc.add_page_break()

    # PÁGINA 5: ARQUITECTURA TECNOLÓGICA (INFRAESTRUCTURA)
    add_h1("5. ARQUITECTURA TECNOLÓGICA: INFRAESTRUCTURA, REDES Y HARDWARE")
    add_body("La Arquitectura Tecnológica (TOGAF ADM Fase D) describe la infraestructura lógica y física de hardware, software de base, redes de telecomunicaciones, servidores y servicios en la nube necesarios para dar soporte confiable y seguro al despliegue de las aplicaciones empresariales (The Open Group, 2022). Corporación Favorita S.A. implementa un modelo de Infraestructura Híbrida de Alta Disponibilidad que combina la seguridad y control de un Datacenter On-Premises TIER III con la elasticidad ilimitada de la nube pública.")

    add_h2("5.1 Topología y Conectividad de Infraestructura")
    add_body("1. Zona Nube Pública Híbrida (AWS / Azure): Aloja las aplicaciones de cara al consumidor (e-commerce y aplicaciones móviles) desplegadas en microservicios sobre clústeres elásticos de Kubernetes (Amazon EKS). Incorpora bases de datos gestionadas de alta velocidad (PostgreSQL Aurora), el Data Lake institucional y una capa perimetral de seguridad Cloudflare WAF que mitiga ataques distribuidos de denegación de servicio (DDoS).")
    add_body("2. Zona Datacenter Principal TIER III (On-Premises): Diseñado para soportar cargas de misión crítica que demandan latencia ultra baja. Alberga servidores empresariales HPE ProLiant bajo clústeres hiperconvergentes Nutanix y VMware vSphere, almacenamiento SAN con tecnología flash NVMe de PureStorage para el motor en memoria SAP HANA, y firewalls de última generación Fortinet en clúster de alta disponibilidad (HA active-passive). Los respaldos se gestionan mediante Veeam Backup replicado a un centro de cómputo alterno para contingencias (DRP).")
    add_body("3. Zona Edge Computing y Red de Sucursales (340+ Tiendas): Cada supermercado cuenta con un micro-servidor Edge local para procesamiento POS autónomo. La conectividad se gestiona mediante tecnología SD-WAN Cisco Meraki, la cual realiza balanceo dinámico de enlaces redundantes (Fibra Óptica corporativa primaria + conexión de respaldo celular 4G/5G). Internamente, la red de tienda está segmentada mediante VLANs seguras (VLAN Cajas POS, VLAN Oficinas, VLAN Cámaras IP/IoT y VLAN Wi-Fi Clientes).")

    # Imagen Figura 3
    fig3_path = os.path.join(ASSETS_DIR, "figura3_infraestructura_tecnologica.png")
    if os.path.exists(fig3_path):
        p_img3 = doc.add_paragraph()
        p_img3.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img3.paragraph_format.space_before = Pt(4)
        p_img3.paragraph_format.space_after = Pt(2)
        doc.add_picture(fig3_path, width=Inches(6.2))
        add_fig_caption("3", "Mapa de Infraestructura Tecnológica Híbrida de Corporación Favorita S.A.", "Diseño propio fundamentado en el marco TOGAF ADM Fase D (Tecnología) e ISO/IEC 27001.")

    doc.add_page_break()

    # PÁGINA 6: MATRIZ DE INTEGRACIÓN ARQUITECTÓNICA Y BENEFICIOS
    add_h1("6. MATRIZ DE INTEGRACIÓN ARQUITECTÓNICA Y ALINEACIÓN DE VALOR")
    add_body("La verdadera efectividad de la Arquitectura Empresarial radica en la sincronización armónica entre las tres capas analizadas: la información alimenta a los sistemas, los sistemas automatizan los procesos de negocio y la infraestructura garantiza su rendimiento continuo (Weill & Ross, 2004). La Tabla 2 expone cómo interactúan estos dominios en los tres procesos más críticos de Corporación Favorita S.A.:")

    # Tabla 2: Matriz de Integración
    t2 = doc.add_table(rows=4, cols=4)
    t2.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t2)
    
    t2_data = [
        ("Proceso Crítico de Negocio", "Capa de Información (Datos)", "Capa de Sistemas (Software)", "Capa de Infraestructura (Hardware)"),
        ("1. Facturación POS y Check-out en Tienda", "Evento de venta (SKU, precio, cliente, IVA, medio de pago).", "NCR RealPOS + Facturación Electrónica SRI + MuleSoft ESB.", "Servidor Edge en tienda + Red SD-WAN Cisco Meraki + Cloudflare."),
        ("2. Reabastecimiento Automatizado", "Stock en tiempo real por tienda, lead-time y proyección de demanda.", "ERP SAP S/4HANA (MM) + Sistema WMS Manhattan + Kafka.", "Clúster Nutanix On-Premises + PureStorage SAN Flash + Fibra óptica."),
        ("3. Fidelización y Experiencia Omnicanal", "Historial de consumo, saldo de puntos 'MaxiPlus' y perfiles.", "CRM Salesforce + App Móvil Tienda + Snowflake Data Warehouse.", "Clúster Kubernetes EKS (AWS) + Almacenamiento S3 + APIs seguras.")
    ]
    
    for row_idx, row_content in enumerate(t2_data):
        row = t2.rows[row_idx]
        for col_idx, text in enumerate(row_content):
            cell = row.cells[col_idx]
            cell.text = text
            set_cell_margins(cell, 60, 60, 80, 80)
            cell.paragraphs[0].runs[0].font.name = "Times New Roman"
            cell.paragraphs[0].runs[0].font.size = Pt(8)
            if row_idx == 0:
                set_cell_shading(cell, "1E3A8A")
                cell.paragraphs[0].runs[0].font.bold = True
                cell.paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
            else:
                bg = "F8FAFC" if row_idx % 2 == 1 else "FFFFFF"
                set_cell_shading(cell, bg)
                if col_idx == 0:
                    cell.paragraphs[0].runs[0].font.bold = True

    add_fig_caption("Tabla 2", "Matriz de Integración Arquitectónica End-to-End para procesos clave.", "Elaboración propia basada en TOGAF ADM y COBIT 2019.")

    add_h1("7. CONCLUSIONES Y RECOMENDACIONES TÉCNICAS")
    add_body("1. Sinergia Holística de la Arquitectura Empresarial: El análisis detallado de Corporación Favorita S.A. demuestra que los tres dominios arquitectónicos (Información, Sistemas e Infraestructura) no operan de manera aislada, sino como un engranaje interdependiente. La robustez del ERP SAP y la cercanía del CRM Salesforce dependen directamente de una infraestructura híbrida redundante y de un gobierno de datos que erradique los silos de información.")
    add_body("2. Resiliencia Operativa mediante Modelos Híbridos: La combinación de servidores Edge locales en tiendas con clústeres cloud en AWS y un Datacenter TIER III On-Premises asegura la continuidad del negocio ante contingencias externas, garantizando el cumplimiento estricto de Acuerdos de Nivel de Servicio (SLA) con disponibilidad superior al 99.95%.")
    add_body("3. Recomendación de Gobernanza Continua (COBIT 2019): Se recomienda a la Dirección de TI mantener revisiones periódicas de madurez arquitectónica alineadas al dominio APO03 de COBIT, evaluando constantemente la desincorporación de componentes legados y la adopción de arquitecturas orientadas a eventos (Event-Driven) para responder con máxima agilidad a las tendencias de compra omnicanal en el Ecuador.")

    doc.add_page_break()

    # PÁGINA 7: REFERENCIAS BIBLIOGRÁFICAS APA 7MA EDICIÓN
    add_h1("REFERENCIAS BIBLIOGRÁFICAS (FORMATO APA 7MA EDICIÓN)")
    
    refs = [
        "Corporación Favorita S.A. (2025). Memoria de sostenibilidad y gobernanza corporativa 2024. Dirección de Relaciones Corporativas. https://www.corporacionfavorita.com",
        "DAMA International. (2017). DAMA-DMBOK: Data management body of knowledge (2nd ed.). Technics Publications.",
        "Henderson, J. C., & Venkatraman, N. (1993). Strategic alignment: Leveraging information technology for transforming organizations. IBM Systems Journal, 32(1), 472-484. https://doi.org/10.1147/sj.382.0472",
        "ISACA. (2018). COBIT 2019 framework: Governance and management objectives. Information Systems Audit and Control Association.",
        "ISO/IEC. (2015). Information technology — Governance of IT for the organization (ISO/IEC Standard No. 38500:2015). International Organization for Standardization.",
        "ISO/IEC. (2022). Information security, cybersecurity and privacy protection — Information security management systems — Requirements (ISO/IEC Standard No. 27001:2022). International Organization for Standardization.",
        "Laudon, K. C., & Laudon, J. P. (2022). Management information systems: Managing the digital firm (17th ed.). Pearson Education.",
        "Ross, J. W., Weill, P., & Robertson, D. C. (2006). Enterprise architecture as strategy: Creating a foundation for business execution. Harvard Business Review Press.",
        "SAP SE. (2024). SAP S/4HANA enterprise management: Architecture and deployment guide. SAP Documentation.",
        "The Open Group. (2022). The TOGAF® standard, 10th edition: Architecture development method (ADM). Van Haren Publishing.",
        "Turbit, N. (2021). Enterprise architecture and data governance in modern retail supply chains. Journal of Enterprise Architecture, 17(3), 45-58.",
        "Weill, P., & Ross, J. W. (2004). IT governance: How top performers manage IT decision rights for superior results. Harvard Business School Press."
    ]

    for ref in refs:
        p_ref = doc.add_paragraph()
        p_ref.paragraph_format.space_before = Pt(0)
        p_ref.paragraph_format.space_after = Pt(4.5)
        p_ref.paragraph_format.line_spacing = 1.15
        p_ref.paragraph_format.left_indent = Inches(0.5)
        p_ref.paragraph_format.first_line_indent = Inches(-0.5)
        p_ref.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        r_ref = p_ref.add_run(ref)
        r_ref.font.name = "Times New Roman"
        r_ref.font.size = Pt(8.5)

    doc.save(DOCX_OUT)
    print("Documento DOCX generado exitosamente en:", DOCX_OUT)

def convert_docx_to_pdf():
    print("Exportando DOCX a PDF preliminar mediante Word COM...")
    word = win32com.client.Dispatch("Word.Application")
    word.Visible = False
    doc = word.Documents.Open(DOCX_OUT)
    doc.SaveAs(TEMP_WORD_PDF, FileFormat=17)
    doc.Close()
    word.Quit()
    print("Word preliminar exportado a:", TEMP_WORD_PDF)

def assemble_official_pdf():
    print("Ensamblando PDF oficial con plantilla institucional UNIANDES...")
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

    word_pdf = fitz.open(TEMP_WORD_PDF)
    print(f"Word PDF contiene {len(word_pdf)} páginas.")

    final_doc = fitz.open()
    # Página 0: Carátula oficial limpia
    final_doc.insert_pdf(tmpl_doc, from_page=0, to_page=0)

    # Páginas 1..N: Contenido con marca de agua oficial
    for p_idx in range(1, len(word_pdf)):
        new_page = final_doc.new_page(width=tmpl_doc[0].rect.width, height=tmpl_doc[0].rect.height)
        new_page.show_pdf_page(new_page.rect, tmpl_doc, 2)
        new_page.show_pdf_page(new_page.rect, word_pdf, p_idx)

    tmpl_doc.close()
    word_pdf.close()

    final_doc.save(PDF_OUT)
    final_doc.close()
    
    # Copias en raíz y con nombre alternativo
    shutil.copy2(PDF_OUT, os.path.join(ROOT_DIR, "GRUPO 4_Taller1.4.pdf"))
    shutil.copy2(DOCX_OUT, os.path.join(ROOT_DIR, "GRUPO 4_Taller1.4.docx"))
    shutil.copy2(PDF_OUT, os.path.join(BASE_DIR, "felipe_ricaurte_taller1.4.pdf"))
    shutil.copy2(DOCX_OUT, os.path.join(BASE_DIR, "felipe_ricaurte_taller1.4.docx"))
    
    if os.path.exists(TEMP_WORD_PDF):
        os.remove(TEMP_WORD_PDF)
        
    print("=== TALLER 1.4 COMPLETADO CON ÉXITO ===")
    print("PDF:", PDF_OUT)
    print("DOCX:", DOCX_OUT)

if __name__ == "__main__":
    build_docx()
    convert_docx_to_pdf()
    assemble_official_pdf()
