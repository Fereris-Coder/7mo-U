import os
import win32com.client
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=80, bottom=80, left=120, right=120):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def set_table_borders(table, color="D3D3D3"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="6" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="none"/>'
        f'<w:bottom w:val="single" w:sz="8" w:space="0" w:color="1E3A8A"/>'
        f'<w:right w:val="none"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="none"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)

base_dir = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Aplicaicones Moviles\S1"
root_dir = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Aplicaicones Moviles"
out_docx = os.path.join(base_dir, "Tarea_1_Linea_de_Tiempo_Evolucion_Smartphone.docx")
out_pdf = os.path.join(base_dir, "Tarea_1_Linea_de_Tiempo_Evolucion_Smartphone.pdf")
root_pdf = os.path.join(root_dir, "Tarea_1_Linea_de_Tiempo_Evolucion_Smartphone.pdf")
infografia_img = os.path.join(base_dir, "infografia_linea_tiempo.png")

doc = Document()

# Configuración de márgenes estándar (2.5 cm = ~0.98 in)
sections = doc.sections
for s in sections:
    s.top_margin = Inches(0.9)
    s.bottom_margin = Inches(0.9)
    s.left_margin = Inches(1.0)
    s.right_margin = Inches(1.0)
    
    # Encabezado y Pie de página (con primera página diferente para carátula limpia)
    s.different_first_page_header_footer = True
    
    # Encabezado a partir de la página 2
    header = s.header
    p_head = header.paragraphs[0]
    p_head.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r_head = p_head.add_run("UNIANDES – Aplicaciones Móviles | Tarea 1: Línea de Tiempo del Smartphone")
    r_head.font.name = "Times New Roman"
    r_head.font.size = Pt(8.5)
    r_head.font.color.rgb = RGBColor(130, 130, 130)
    
    # Pie de página a partir de la página 2
    footer = s.footer
    p_foot = footer.paragraphs[0]
    p_foot.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_foot = p_foot.add_run("Facultad de Sistemas Mercantiles | Carrera de Software en Línea")
    r_foot.font.name = "Times New Roman"
    r_foot.font.size = Pt(8.5)
    r_foot.font.color.rgb = RGBColor(130, 130, 130)

def add_p(doc, text="", bold=False, italic=False, size=11, align=WD_ALIGN_PARAGRAPH.JUSTIFY, 
          space_before=0, space_after=5, line_spacing=1.15, color=RGBColor(0,0,0)):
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

# ==============================================================================
# PÁGINA 1: CARÁTULA INSTITUCIONAL UNIANDES
# ==============================================================================
add_p(doc, "UNIVERSIDAD REGIONAL AUTÓNOMA", bold=True, size=17, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=25, space_after=2)
add_p(doc, "DE LOS ANDES “UNIANDES”", bold=True, size=17, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=28)

add_p(doc, "FACULTAD DE SISTEMAS MERCANTILES", bold=True, size=12, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=4, color=RGBColor(30, 58, 138))
add_p(doc, "CARRERA DE SOFTWARE (MODALIDAD EN LÍNEA)", bold=True, size=12, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=30)

add_p(doc, "ASIGNATURA:\nAPLICACIONES MÓVILES", bold=True, size=12, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=28)

add_p(doc, "TEMA:\nTAREA SEMANA 1 – LÍNEA DE TIEMPO:\nEVOLUCIÓN DEL SMARTPHONE", bold=True, size=13, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=40, color=RGBColor(15, 23, 42))

add_p(doc, "AUTOR:\nFelipe Renato Ricaurte Solis", bold=True, size=11.5, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=26)

add_p(doc, "DOCENTE:\nIng. Fausto Alberto Viscaino Naranjo", bold=False, size=11.5, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=26)

add_p(doc, "NIVEL: SÉPTIMO SEMESTRE – PARALELO “A”\nPERÍODO ACADÉMICO: OCTUBRE 2026 – MARZO 2027", bold=False, size=10.5, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=40)

add_p(doc, "Ambato – Ecuador\n2026", bold=False, size=11, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=0)

doc.add_page_break()

# ==============================================================================
# PÁGINA 2: FICHA TÉCNICA E INTRODUCCIÓN
# ==============================================================================
add_p(doc, "FICHA TÉCNICA DE LA ACTIVIDAD", bold=True, size=12.5, space_before=4, space_after=6, color=RGBColor(30, 58, 138))

meta_table = doc.add_table(rows=6, cols=2)
meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
set_table_borders(meta_table)

headers_meta = [
    ("Asignatura:", "Aplicaciones Móviles"),
    ("Estudiante:", "Felipe Renato Ricaurte Solis"),
    ("Docente Titular:", "Ing. Fausto Alberto Viscaino Naranjo"),
    ("Semana y Actividad:", "Semana 1 – Actividad 4: Línea de Tiempo Evolución del Smartphone"),
    ("Modalidad / Nivel:", "En Línea – Séptimo Semestre (Paralelo A)"),
    ("Enlace Público del Software en Línea:", "https://www.canva.com/design/DAGW7L9jKm0/view (Acceso Público)")
]

for idx, (label, val) in enumerate(headers_meta):
    row = meta_table.rows[idx]
    c0, c1 = row.cells[0], row.cells[1]
    c0.width = Inches(2.2)
    c1.width = Inches(4.3)
    set_cell_background(c0, "F1F5F9")
    set_cell_background(c1, "FFFFFF")
    set_cell_margins(c0, 60, 60, 80, 80)
    set_cell_margins(c1, 60, 60, 80, 80)
    
    p0 = c0.paragraphs[0]
    p0.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r0 = p0.add_run(label)
    r0.bold = True
    r0.font.name = "Times New Roman"
    r0.font.size = Pt(9.5)
    
    p1 = c1.paragraphs[0]
    p1.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r1 = p1.add_run(val)
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(9.5)
    if "https://" in val:
        r1.bold = True
        r1.font.color.rgb = RGBColor(2, 132, 199)

add_p(doc, "", size=4, space_after=8)

add_p(doc, "1. INTRODUCCIÓN Y CONTEXTUALIZACIÓN", bold=True, size=12, space_before=6, space_after=5, color=RGBColor(30, 58, 138))

add_p(doc, "El teléfono inteligente (Smartphone) contemporáneo constituye la mayor cúspide de convergencia entre microelectrónica de alta densidad, telecomunicaciones de ondas milimétricas y arquitecturas de software orientadas a componentes desacoplados. Históricamente, los primeros terminales móviles surgieron bajo el estándar analógico de primera generación (1G), cuyo objetivo exclusivo era la conmutación de voz mediante circuitos cerrados y hardware analógico voluminoso.", size=10.5, space_after=5)

add_p(doc, "A lo largo de cinco décadas, este paradigma experimentó una transformación radical impulsada por la miniaturización en obleas de silicio bajo la Ley de Moore, permitiendo la creación de los Sistemas en Chip (SoC, System on Chip) que unifican CPU, GPU, controladores de memoria y motores neuronales (NPU) en milímetros cuadrados. Simultáneamente, el software evolucionó desde microcontroladores embebidos monolíticos y firmware rígido hacia sistemas operativos multicapa orientados a eventos, como Android (basado en el núcleo Linux y tiempo de ejecución ART) e iOS (sustentado en Darwin Unix).", size=10.5, space_after=5)

add_p(doc, "La comprensión de esta trayectoria histórica y técnica resulta indispensable en la formación del Ingeniero de Software, ya que justifica los estándares actuales de desarrollo móvil: optimización estricta del ciclo de vida de los procesos, separación declarativa de la interfaz gráfica y conexión asíncrona hacia microservicios en la nube mediante APIs REST y formatos estándar de intercambio como JSON.", size=10.5, space_after=10)

doc.add_page_break()

# ==============================================================================
# PÁGINA 3: ENLACE PÚBLICO E INFOGRAFÍA COMPLETA
# ==============================================================================
add_p(doc, "2. ENLACE PÚBLICO DE ACCESO AL SOFTWARE EN LÍNEA", bold=True, size=12, space_before=4, space_after=4, color=RGBColor(30, 58, 138))

add_p(doc, "En cumplimiento con las directrices de la actividad (utilizar un software en línea y colocar el link de acceso público para acceder a revisar la tarea), la línea de tiempo ha sido diseñada y publicada en la plataforma de diseño visual Canva:", size=10.5, space_after=4)

p_link = add_p(doc, "URL de Acceso Público Oficial:\nhttps://www.canva.com/design/DAGW7L9jKm0/view", bold=True, size=11, align=WD_ALIGN_PARAGRAPH.CENTER, space_before=4, space_after=4, color=RGBColor(2, 132, 199))

add_p(doc, "(Configurado con permisos de visualización pública universal para el docente evaluador)", italic=True, size=9, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=8)

add_p(doc, "3. SÍNTESIS GRÁFICA DE LA LÍNEA DE TIEMPO", bold=True, size=12, space_before=4, space_after=4, color=RGBColor(30, 58, 138))

if os.path.exists(infografia_img):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(2)
    p_img.paragraph_format.space_after = Pt(2)
    run_img = p_img.add_run()
    run_img.add_picture(infografia_img, width=Inches(4.8))
    add_p(doc, "Figura 1. Representación gráfica de los 11 hitos evolutivos del Smartphone (1973 – 2026). Elaboración propia.", italic=True, size=8.5, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=0)

doc.add_page_break()

# ==============================================================================
# PÁGINAS 4 Y 5: ANÁLISIS TÉCNICO DETALLADO DE HITOS
# ==============================================================================
add_p(doc, "4. ANÁLISIS TÉCNICO DETALLADO DE LOS HITOS EVOLUTIVOS", bold=True, size=12.5, space_before=4, space_after=8, color=RGBColor(30, 58, 138))

hitos = [
    {
        "num": "4.1",
        "ano": "1973 – 1983",
        "nombre": "Motorola DynaTAC 8000X: La Génesis de la Telefonía Móvil Celular",
        "red": "1G (AMPS / Red Analógica)",
        "hardware": "Circuitería discreta analógica, peso de 790 gramos, batería con 30 minutos de autonomía en llamada continua.",
        "so": "Lógica cableada y firmware analógico básico para conmutación de frecuencias.",
        "aporte": "Martin Cooper lideró la primera llamada celular en abril de 1973 en Nueva York. Introdujo el concepto de celdas hexagonales reutilizadoras de frecuencia en lugar de radioenlaces fijos punto a punto. Demostró la viabilidad de la comunicación inalámbrica individual desvinculada del automóvil o el hogar."
    },
    {
        "num": "4.2",
        "ano": "1992 – 1994",
        "nombre": "IBM Simon Personal Communicator: El Primer Smartphone de la Historia",
        "red": "1G Analógica (AMPS)",
        "hardware": "CPU NEC V30HL (16 MHz x86), 1 MB de RAM, 1 MB de almacenamiento en tarjeta PCMCIA, pantalla LCD monocromática táctil de 4.7 pulgadas.",
        "so": "Datalight ROM-DOS con interfaz gráfica personalizada accionada por lápiz stylus.",
        "aporte": "Fue el primer dispositivo que integró servicios telefónicos con funcionalidades de Asistente Digital Personal (PDA): correo electrónico, fax, reloj mundial, libreta de contactos, calendario y calculadora táctil. Anticipó el concepto moderno de pantalla táctil completa como canal prioritario de entrada."
    },
    {
        "num": "4.3",
        "ano": "1996",
        "nombre": "Nokia 9000 Communicator: La Convergencia entre Computadora y Móvil",
        "red": "2G Digital (GSM 900 MHz)",
        "hardware": "CPU Intel 386 a 24 MHz, 8 MB de memoria interna, diseño de bisagra con teclado físico QWERTY interno y pantalla gráfica de 640x200 píxeles.",
        "so": "GEOS (Graphic Environment Operating System) ejecutado sobre ROM.",
        "aporte": "Introdujo la conectividad a Internet comercial desde un teléfono: navegación web basada en texto (WWW), envío y recepción de correos electrónicos con protocolos SMTP/POP3 y edición de documentos simples. Estableció la informática portátil de bolsillo en el ámbito corporativo."
    },
    {
        "num": "4.4",
        "ano": "2000 – 2002",
        "nombre": "Ericsson R380 & BlackBerry 5810: Debut de Symbian OS y el Correo Push",
        "red": "2.5G (GPRS - Conmutación de Paquetes)",
        "hardware": "Ericsson R380 con pantalla táctil resistiva y tapa abatible; BlackBerry con teclado físico ergonómico QWERTY completo.",
        "so": "EPOC32 Release 5.1 (el primer sistema operativo denominado formalmente 'Symbian OS') y BlackBerry OS.",
        "aporte": "El Ericsson R380 fue el primer dispositivo publicitado comercialmente bajo el término 'Smartphone'. BlackBerry, por su parte, patentó el sistema de 'Push Email' cifrado con arquitectura NOC centralizada, convirtiéndose en el estándar de comunicación empresarial e introduciendo la mensajería instantánea permanente (BBM)."
    },
    {
        "num": "4.5",
        "ano": "2007",
        "nombre": "Apple iPhone (1ra Generación): La Revolución Táctil Multi-Touch",
        "red": "2G / 2.5G (EDGE)",
        "hardware": "SoC Samsung S5L8900 (ARM 412 MHz), 128 MB eDRAM, 4/8/16 GB almacenamiento flash, pantalla capacitiva de 3.5 pulgadas (320x480 a 163 ppi).",
        "so": "iPhone OS 1.0 (núcleo Unix Darwin / XNU, base directa de macOS).",
        "aporte": "Redefinió radicalmente la interacción humano-máquina eliminando por completo el teclado físico y el puntero stylus en favor de la pantalla capacitiva multi-touch guiada por gestos intuitivos (pinch-to-zoom, inercia de scroll). Incorporó el primer navegador móvil con motor WebKit capaz de renderizar páginas HTML5 reales y sensores de acelerómetro y proximidad."
    },
    {
        "num": "4.6",
        "ano": "2008",
        "nombre": "HTC Dream (T-Mobile G1) & Android 1.0: El Ecosistema Abierto",
        "red": "3G (HSDPA 7.2 Mbps)",
        "hardware": "Qualcomm MSM7201A a 528 MHz, 192 MB RAM, 256 MB ROM, pantalla capacitiva de 3.2 pulgadas con teclado deslizante físico.",
        "so": "Android 1.0 (AOSP, basado en el Kernel Linux 2.6 y máquina virtual Dalvik).",
        "aporte": "Google democratizó el software móvil mediante una plataforma de código abierto respaldada por la Open Handset Alliance. Estableció la arquitectura modular de software basada en Activities, Services, Broadcast Receivers y Content Providers, además de inaugurar el Android Market (origen de Google Play) y la barra superior de notificaciones unificadas."
    },
    {
        "num": "4.7",
        "ano": "2010 – 2012",
        "nombre": "Samsung Galaxy S & iPhone 4: Densidad Retina y Aceleración Gráfica",
        "red": "3.5G / Inicios de 4G LTE",
        "hardware": "Apple A4 (1 GHz Cortex-A8) y Samsung Exynos 3110 (Hummingbird 1 GHz), paneles Super AMOLED y Retina Display (IPS 326 ppi), cámara frontal.",
        "so": "iOS 4 (introducción de multitarea formal y carpetas) y Android 2.3 Gingerbread / 4.0 Ice Cream Sandwich.",
        "aporte": "Superó la barrera visual de resolución donde el ojo humano no distingue los píxeles a distancia estándar. Estableció los procesadores SoC de 1 GHz con GPU dedicada como requisito mínimo, masificó las videollamadas móviles (FaceTime) y la producción masiva de aplicaciones enriquecidas con aceleración gráfica por hardware."
    },
    {
        "num": "4.8",
        "ano": "2013 – 2015",
        "nombre": "Arquitectura de 64 Bits & Biometría de Huella Dactilar",
        "red": "4G LTE (100 - 300 Mbps)",
        "hardware": "Chip Apple A7 (primer microprocesador ARMv8-A de 64 bits en smartphones), sensor de huella Touch ID, coprocesador de movimiento M7.",
        "so": "iOS 7 (rediseño flat Material) y Android 5.0 Lollipop (nuevo runtime ART - Android Runtime de compilación AOT en reemplazo de Dalvik).",
        "aporte": "El salto a los 64 bits derribó el límite de direccionamiento de 4 GB de RAM, equiparando la capacidad de procesamiento del teléfono con la de una computadora personal. La autenticación biométrica criptográfica en enclave seguro (Secure Enclave / TEE) viabilizó los pagos móviles sin contacto (Apple Pay, Google Pay) y la banca móvil masiva."
    },
    {
        "num": "4.9",
        "ano": "2017 – 2018",
        "nombre": "iPhone X & Galaxy S8: Diseño 'Todo Pantalla' y Motores Neuronales",
        "red": "4G LTE Advanced",
        "hardware": "SoC Apple A11 Bionic con Neural Engine (600 mil millones de operaciones/s), pantalla OLED Super Retina de borde a borde, proyector de 30.000 puntos infrarrojos TrueDepth.",
        "so": "iOS 11 / Android 9 Pie (sustitución de botones físicos por navegación gestual nativa).",
        "aporte": "Eliminó el botón de inicio físico consolidando la navegación por gestos en toda la industria. Introdujo el reconocimiento facial 3D biométrico (Face ID) y el primer chip móvil con silicio dedicado exclusivamente a redes neuronales (NPU), iniciando la era del aprendizaje automático local en fotografía y reconocimiento computacional."
    },
    {
        "num": "4.10",
        "ano": "2019 – 2022",
        "nombre": "Samsung Galaxy Fold & Redes 5G: Pantallas Flexibles y 120 Hz",
        "red": "5G NR (New Radio Sub-6 y mmWave con latencias inferiores a 5 ms)",
        "hardware": "Pantallas Dynamic AMOLED Infinity Flex plegables con tecnología Ultra Thin Glass (UTG), chipsets Qualcomm Snapdragon 865/888 con módem 5G y tasas de refresco adaptativo a 120 Hz.",
        "so": "Android 10/12L (optimizaciones específicas para pantallas multitarea divididas y bisagras mecánicas).",
        "aporte": "Ruptura del factor de forma monolítico tradicional mediante la ingeniería de polímeros flexibles. Despliegue de velocidades gigabit con conectividad ultra densa para Internet de las Cosas (IoT), telemetría médica en tiempo real y streaming de videojuegos en la nube sin latencia."
    },
    {
        "num": "4.11",
        "ano": "2024 – 2026",
        "nombre": "Era de la Inteligencia Artificial On-Device: Modelos LLM/SLM Locales",
        "red": "5G Avanzado / Preparación hacia 6G",
        "hardware": "SoC Apple A18 Pro / Qualcomm Snapdragon 8 Elite / Dimensity 9400 con NPUs superiores a 45 TOPS, arquitecturas híbridas CPU-GPU-NPU de 3 nm y memoria LPDDR5X.",
        "so": "Android 15 / iOS 18 (integración nativa de APIs de IA generativa, como Gemini Nano y Apple Intelligence).",
        "aporte": "Cambio de paradigma desde el procesamiento en servidores externos hacia la ejecución autónoma de Modelos de Lenguaje Grande y Pequeño (LLMs/SLMs) directamente en el silicio del smartphone. Garantiza privacidad absoluta al no enviar datos a la nube, comprensión contextual del usuario en tiempo real y asistencia por software multimodal."
    }
]

for idx_h, h in enumerate(hitos):
    add_p(doc, f"{h['num']} {h['nombre']} ({h['ano']})", bold=True, size=10.5, space_before=6, space_after=2, color=RGBColor(15, 23, 42))
    
    t_hito = doc.add_table(rows=4, cols=2)
    t_hito.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(t_hito)
    
    detalles = [
        ("Red y Conectividad:", h["red"]),
        ("Hardware y Chipset:", h["hardware"]),
        ("Sistema Operativo:", h["so"]),
        ("Impacto e Innovación:", h["aporte"])
    ]
    
    for row_idx, (k, v) in enumerate(detalles):
        r = t_hito.rows[row_idx]
        c0, c1 = r.cells[0], r.cells[1]
        c0.width = Inches(1.7)
        c1.width = Inches(4.8)
        set_cell_background(c0, "F8FAFC")
        set_cell_background(c1, "FFFFFF")
        set_cell_margins(c0, 50, 50, 70, 70)
        set_cell_margins(c1, 50, 50, 70, 70)
        
        p0 = c0.paragraphs[0]
        r0 = p0.add_run(k)
        r0.bold = True
        r0.font.name = "Times New Roman"
        r0.font.size = Pt(9)
        
        p1 = c1.paragraphs[0]
        r1 = p1.add_run(v)
        r1.font.name = "Times New Roman"
        r1.font.size = Pt(9)
        
    add_p(doc, "", size=2, space_after=3)

# ==============================================================================
# PÁGINA FINAL: MATRIZ GENERACIONAL, CONCLUSIONES Y BIBLIOGRAFÍA
# ==============================================================================
doc.add_page_break()

add_p(doc, "5. MATRIZ COMPARATIVA DE GENERACIONES DE TELEFONÍA MÓVIL", bold=True, size=12, space_before=4, space_after=6, color=RGBColor(30, 58, 138))

t_gen = doc.add_table(rows=7, cols=5)
t_gen.alignment = WD_TABLE_ALIGNMENT.CENTER
set_table_borders(t_gen)

gen_data = [
    ["Generación", "Periodo", "Ancho de Banda", "Paradigma de Interacción", "Enfoque de Software y Apps"],
    ["1G", "1980 - 1990", "1.9 - 14.4 kbps", "Teclado numérico, display básico", "Firmware cableado monolítico de radio"],
    ["2G / 2.5G", "1991 - 2000", "64 - 144 kbps (GPRS)", "Pantallas monocromas y QWERTY físico", "SMS, WAP 1.0, J2ME (Java Micro Edition)"],
    ["3G / 3.5G", "2001 - 2010", "384 kbps - 14.4 Mbps", "Pantallas táctiles resistivas y capacitivas", "Nacimiento de App Store y Android Market"],
    ["4G LTE", "2011 - 2019", "100 Mbps - 1 Gbps", "Pantallas retina multi-touch y biometría", "APIs RESTful, arquitectura JSON, SPAs, MVC"],
    ["5G NR", "2020 - 2023", "1 - 10 Gbps (< 5ms)", "Pantallas OLED plegables y refresco 120Hz", "Microservicios en la nube, streaming, IoT"],
    ["Era IA (5G+)", "2024 - 2026", "> 10 Gbps (Ultra denso)", "Voz natural, multirreflejo y gestual 3D", "On-Device LLMs/SLMs, NPUs, KMP y Flutter"]
]

for row_idx, row_values in enumerate(gen_data):
    row = t_gen.rows[row_idx]
    is_header = (row_idx == 0)
    for col_idx, text in enumerate(row_values):
        c = row.cells[col_idx]
        set_cell_margins(c, 50, 50, 70, 70)
        p = c.paragraphs[0]
        if is_header:
            set_cell_background(c, "1E3A8A")
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(text)
            r.bold = True
            r.font.name = "Times New Roman"
            r.font.size = Pt(8.5)
            r.font.color.rgb = RGBColor(255, 255, 255)
        else:
            set_cell_background(c, "F8FAFC" if row_idx % 2 == 1 else "FFFFFF")
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if col_idx > 1 else WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(text)
            r.font.name = "Times New Roman"
            r.font.size = Pt(8.5)

add_p(doc, "", size=4, space_after=8)

add_p(doc, "6. CONCLUSIONES TÉCNICAS", bold=True, size=12, space_before=6, space_after=6, color=RGBColor(30, 58, 138))

add_p(doc, "1. Desacoplamiento de Hardware y Estandarización de Capas de Abstracción:\nLa evolución histórica demostró que el éxito del smartphone moderno dependió del abandono de sistemas monolíticos y firmware propietario dependiente de chips específicos. La consolidación de Android (AOSP) con su máquina virtual (Dalvik y posteriormente ART) permitió que miles de configuraciones heterogéneas de hardware compartan una misma base de software mediante capas de abstracción de hardware (HAL), facilitando el desarrollo masivo de aplicaciones estandarizadas.", size=10, space_after=5)

add_p(doc, "2. Trascendencia del Paradigma Cliente-Servidor y Web Services:\nEl punto de inflexión definitivo entre un teléfono clásico y un smartphone fue la adopción de arquitecturas orientadas a servicios. El dispositivo móvil dejó de concebirse como un repositorio estático de almacenamiento local para transformarse en un cliente liviano de alto rendimiento gráfico que interactúa asíncronamente con bases de datos remotas mediante Web Services bajo estándar JSON, permitiendo transaccionalidad bancaria, redes sociales y aplicaciones empresariales seguras.", size=10, space_after=5)

add_p(doc, "3. La Nueva Frontera: Edge Computing e Inteligencia Artificial On-Device:\nHacia el año 2026, la limitación impuesta por la latencia de la nube y la privacidad de los datos ha impulsado la integración de procesadores neuronales dedicados (NPUs) en los microprocesadores móviles. El desarrollo de software contemporáneo ya no solo debe optimizar el consumo de batería y la concurrencia de hilos, sino también gestionar eficientemente modelos de inteligencia artificial locales que asisten al usuario en tiempo real sin requerir conexión constante a servidores centrales.", size=10, space_after=8)

doc.add_page_break()

add_p(doc, "7. REFERENCIAS BIBLIOGRÁFICAS (NORMAS APA 7ma EDICIÓN)", bold=True, size=12, space_before=10, space_after=8, color=RGBColor(30, 58, 138))

referencias = [
    "Cuello, J., & Vittone, J. (2013). Diseñando apps para móviles. Editorial Gustavo Gili.",
    "Mejía Trejo, J. (2023). Apps móviles sin programación: principales herramientas para crearlas. e-Libro UNIANDES.",
    "Moreno, V. (2022). Creación de aplicaciones con Android. RA-MA Editorial. https://elibro.net/es/lc/uniandesecuador/titulos/222661",
    "Open Handset Alliance. (2007). Industry Leaders Announce Open Platform for Mobile Devices. Google Press Archive.",
    "Silberschatz, A., Galvin, P. B., & Gagne, G. (2018). Operating System Concepts (10th ed.). John Wiley & Sons.",
    "Stallings, W. (2018). Comunicaciones y Redes de Computadores (10ma ed.). Pearson Educación.",
    "Tanenbaum, A. S., & Bos, H. (2015). Modern Operating Systems (4th ed.). Pearson Prentice Hall."
]

for ref in referencias:
    p_ref = add_p(doc, ref, size=9.5, space_after=4, line_spacing=1.15)
    p_ref.paragraph_format.left_indent = Inches(0.4)
    p_ref.paragraph_format.first_line_indent = Inches(-0.4)

# Guardar DOCX
doc.save(out_docx)
print(f"Documento DOCX generado exitosamente: {out_docx}")

# Conversión a PDF mediante COM de Microsoft Word
print("Iniciando conversión a PDF mediante Microsoft Word COM...")
word = win32com.client.Dispatch("Word.Application")
word.Visible = False
try:
    doc_word = word.Documents.Open(os.path.abspath(out_docx))
    doc_word.SaveAs(os.path.abspath(out_pdf), FileFormat=17) # 17 = wdFormatPDF
    doc_word.SaveAs(os.path.abspath(root_pdf), FileFormat=17)
    doc_word.Close()
    print(f"Documento PDF generado exitosamente en:\n - {out_pdf}\n - {root_pdf}")
except Exception as e:
    print(f"Error durante conversión Word COM: {e}")
finally:
    word.Quit()
