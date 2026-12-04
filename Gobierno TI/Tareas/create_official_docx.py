import docx
import os

doc = docx.Document()
style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = docx.shared.Pt(12)

# Configurar margenes de 1 pulgada (2.54 cm)
for s in doc.sections:
    s.top_margin = docx.shared.Inches(1)
    s.bottom_margin = docx.shared.Inches(1)
    s.left_margin = docx.shared.Inches(1)
    s.right_margin = docx.shared.Inches(1)

def add_p(text, bold=False, size=11, align=docx.enum.text.WD_ALIGN_PARAGRAPH.CENTER, space_after=6, space_before=0, line_spacing=1.15):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_after = docx.shared.Pt(space_after)
    p.paragraph_format.space_before = docx.shared.Pt(space_before)
    p.paragraph_format.line_spacing = line_spacing
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.font.size = docx.shared.Pt(size)
    run.font.bold = bold
    return p

# 1. CARÁTULA OFICIAL (ESTILO EXACTO plantilla institucional UNIANDES)
add_p("UNIVERSIDAD REGIONAL AUTÓNOMA", bold=True, size=18, space_before=15, space_after=2)
add_p("DE LOS ANDES “UNIANDES”", bold=True, size=18, space_after=18)
add_p("", size=11, space_after=0)
add_p("FACULTAD DE SISTEMAS MERCANTILES", bold=False, size=11, space_after=4)
add_p("CARRERA DE SOFTWARE", bold=False, size=11, space_after=18)
add_p("MATERIA: GOBIERNO DE LAS TECNOLOGÍAS DE LA INFORMACIÓN", bold=False, size=11, space_after=18)
add_p("TEMA: TALLER 1.4: ARQUITECTURA DE LA INFORMACIÓN, DE LOS SISTEMAS DE INFORMACIÓN Y TECNOLÓGICA DE VALENT ROSES\n(FRECUENTE 2 - PARCIAL 2)", bold=True, size=11, space_after=28)
add_p("AUTORES (GRUPO 4):\nAngel Stalin Aucancela Tamay\nFelipe Renato Ricaurte Solis\nGuido Fernando Rea Valverde", bold=True, size=11, space_after=28, line_spacing=1.3)
add_p("DOCENTE:\nIng. Enrique Villalta, MSc.", bold=False, size=11, space_after=28)
add_p("SÉPTIMO SEMESTRE – MODALIDAD HÍBRIDA\nOCTUBRE 2026 – MARZO 2027", bold=False, size=10, space_after=32)
add_p("Ambato, Ecuador 2026", bold=False, size=11, space_after=10)

# Salto de página
p_br = doc.add_paragraph()
p_br.add_run().add_break(docx.enum.text.WD_BREAK.PAGE)

# 2. ENCABEZADO INSTITUCIONAL PÁGINA 2
add_p("UNIVERSIDAD REGIONAL AUTÓNOMA DE LOS ANDES", bold=True, size=14, space_after=2)
add_p("“UNIANDES”", bold=True, size=13, space_after=2)
add_p("FACULTAD DE SISTEMAS MERCANTILES", bold=True, size=12, space_after=2)
add_p("CARRERA DE SOFTWARE", bold=True, size=12, space_after=12)

# TABLA DE METADATOS INSTITUCIONALES (6-7 filas x 2 columnas con bordes Table Grid)
t0 = doc.add_table(rows=7, cols=2)
t0.style = 'Table Grid'
t0.alignment = docx.enum.table.WD_TABLE_ALIGNMENT.CENTER

meta_data = [
    ("Asignatura:", "Gobierno de las Tecnologías de la Información · Unidad 2"),
    ("Docente Tutor:", "Ing. Enrique Villalta, MSc."),
    ("Nivel / Semestre:", "Séptimo Semestre (Período Académico VII: Octubre 2026 – Marzo 2027)"),
    ("Modalidad:", "Híbrida — Matriz Ambato"),
    ("Grupo de Trabajo:", "Grupo N° 4"),
    ("Estudiante(s):", "Angel Stalin Aucancela Tamay\nFelipe Renato Ricaurte Solis\nGuido Fernando Rea Valverde"),
    ("Fecha de entrega:", "23 de noviembre de 2026")
]

for idx, (label, val) in enumerate(meta_data):
    row = t0.rows[idx]
    row.cells[0].width = docx.shared.Inches(2.0)
    row.cells[1].width = docx.shared.Inches(4.5)
    
    p0 = row.cells[0].paragraphs[0]
    p0.paragraph_format.space_before = docx.shared.Pt(2)
    p0.paragraph_format.space_after = docx.shared.Pt(2)
    r0 = p0.add_run(label)
    r0.font.name = 'Times New Roman'
    r0.font.size = docx.shared.Pt(11)
    r0.font.bold = True
    
    p1 = row.cells[1].paragraphs[0]
    p1.paragraph_format.space_before = docx.shared.Pt(2)
    p1.paragraph_format.space_after = docx.shared.Pt(2)
    r1 = p1.add_run(val)
    r1.font.name = 'Times New Roman'
    r1.font.size = docx.shared.Pt(11)

p_space = doc.add_paragraph()
p_space.paragraph_format.space_after = docx.shared.Pt(12)

def add_h1(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = docx.shared.Pt(14)
    p.paragraph_format.space_after = docx.shared.Pt(6)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.name = 'Times New Roman'
    r.font.size = docx.shared.Pt(12)
    r.font.bold = True
    return p

def add_h2(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = docx.shared.Pt(10)
    p.paragraph_format.space_after = docx.shared.Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.name = 'Times New Roman'
    r.font.size = docx.shared.Pt(11.5)
    r.font.bold = True
    return p

def add_body(text):
    p = doc.add_paragraph()
    p.alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_after = docx.shared.Pt(6)
    p.paragraph_format.line_spacing = 1.15
    r = p.add_run(text)
    r.font.name = 'Times New Roman'
    r.font.size = docx.shared.Pt(11)
    return p

def add_caption(text):
    p = doc.add_paragraph()
    p.alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = docx.shared.Pt(3)
    p.paragraph_format.space_after = docx.shared.Pt(8)
    r = p.add_run(text)
    r.font.name = 'Times New Roman'
    r.font.size = docx.shared.Pt(9.5)
    r.font.italic = True
    return p

# OBJETIVO GENERAL
add_h1("Objetivo de la Actividad")
add_body(
    "Proporcionar una comprensión detallada sobre los elementos fundamentales de la arquitectura empresarial, "
    "incluyendo la arquitectura de la información, la arquitectura de los sistemas de información y la arquitectura "
    "tecnológica, aplicándolos al caso de la florícola Valent Roses."
)

# INTRODUCCIÓN
add_h1("Introducción")
add_body(
    "Hablar de arquitectura empresarial suele sonar a algo reservado para grandes corporaciones, "
    "pero en realidad cualquier empresa que dependa de datos para producir ya tiene una, aunque no la haya "
    "dibujado nunca. Lo que cambia es si esa arquitectura está pensada o si simplemente fue creciendo según "
    "las urgencias. Marcos como TOGAF la dividen en capas: negocio, información (datos), sistemas de información "
    "(aplicaciones) y tecnología (The Open Group, 2022). Este taller trabaja las tres últimas usando un caso que conocemos de cerca."
)
add_body(
    "Elegimos Valent Roses, una florícola ecuatoriana dedicada al cultivo y exportación de rosas, porque es "
    "la misma organización de nuestro proyecto integrador y porque en ella se está implementando un sistema propio "
    "de monitoreo de plagas (web, aplicación Android y API en .NET). Eso nos permite describir con bastante precisión "
    "una parte de la arquitectura y, al mismo tiempo, mirar con ojo crítico las partes que todavía dependen de hojas "
    "de cálculo o de sistemas aislados."
)

# LA EMPRESA EN POCAS LÍNEAS
add_h2("La empresa en pocas líneas")
add_body(
    "El negocio de una florícola gira alrededor de un ciclo bastante exigente: el cultivo en invernaderos organizados "
    "por bloques, naves y camas; la cosecha diaria; la postcosecha, donde se clasifican, empacan y etiquetan los tallos; "
    "y la exportación, que depende de pedidos de clientes en el exterior, de agencias de carga y de certificados fitosanitarios "
    "emitidos por Agrocalidad. Una plaga que no se detecta a tiempo en una cama puede terminar en una caja rechazada en destino, "
    "así que la información de campo tiene un impacto económico directo. Por eso, en este caso, la arquitectura de la información "
    "no es un tema administrativo: está pegada a la calidad del producto."
)

# TABLA 1: ÁREAS CLAVE
t1 = doc.add_table(rows=6, cols=2)
t1.style = 'Table Grid'
t1.alignment = docx.enum.table.WD_TABLE_ALIGNMENT.CENTER
t1_rows = [
    ("Área", "Qué información produce o necesita"),
    ("Producción / cultivo", "Estructura de bloques, naves, camas y cuadros; variedades sembradas; labores culturales; aplicaciones fitosanitarias."),
    ("Monitoreo fitosanitario", "Registros de plagas y enfermedades por cama y cuadro, niveles de incidencia, fotos, fecha y monitoreador responsable."),
    ("Postcosecha", "Tallos cosechados, clasificación por grado y longitud, cajas armadas, rechazos."),
    ("Ventas y exportación", "Clientes, pedidos, disponibilidad, guías aéreas, certificados fitosanitarios, facturación."),
    ("Administración y talento humano", "Personal, asistencia, nómina, costos, contabilidad.")
]
for idx, (c0, c1) in enumerate(t1_rows):
    row = t1.rows[idx]
    row.cells[0].width = docx.shared.Inches(2.0)
    row.cells[1].width = docx.shared.Inches(4.5)
    for c_i, text in enumerate([c0, c1]):
        p = row.cells[c_i].paragraphs[0]
        p.paragraph_format.space_before = docx.shared.Pt(2)
        p.paragraph_format.space_after = docx.shared.Pt(2)
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = docx.shared.Pt(9.5)
        if idx == 0 or c_i == 0:
            r.font.bold = True

add_caption("Tabla 1. Áreas clave de Valent Roses y requerimientos de información. Elaboración propia.")

# 1. ARQUITECTURA DE LA INFORMACIÓN
add_h1("1. Arquitectura de la información")
add_body(
    "La arquitectura de la información define qué datos tiene la empresa, de dónde salen, dónde se guardan, "
    "quién responde por ellos y cómo llegan a quien toma decisiones. Bliznak et al. (2024) explican que la gobernanza "
    "de datos busca justamente eso: que la organización trate sus datos como un activo, con responsables, reglas de "
    "calidad y un ciclo de vida definido. El siguiente mapa conceptual resume cómo se ve eso en Valent Roses."
)

# FIGURA 1
assets_dir = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI\Tareas\valent_assets"
fig1 = os.path.join(assets_dir, "figura1_mapa_conceptual.png")
if os.path.exists(fig1):
    doc.add_picture(fig1, width=docx.shared.Inches(6.2))
    doc.paragraphs[-1].alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.CENTER
add_caption("Figura 1. Mapa conceptual de la arquitectura de la información de Valent Roses. Elaboración propia.")

add_h2("1.1 Cómo se gestionan los datos")
add_body(
    "El dato más valioso, y también el más delicado, es el que nace en el invernadero. Un monitoreador recorre "
    "las camas y registra qué plaga encontró, en qué cuadro y con qué nivel de incidencia. Antes esto se anotaba en papel "
    "y alguien lo pasaba a Excel al final del día, con todos los errores de transcripción que eso implica. Con el sistema "
    "de monitoreo propio, el registro se hace directamente en una aplicación Android que funciona sin conexión: los datos "
    "se guardan en el teléfono y se sincronizan con el servidor cuando hay red, algo clave porque la señal dentro de los "
    "invernaderos no es confiable."
)
add_body(
    "Para que esa información sirva, la empresa necesita un modelo de datos común. La estructura física de la finca "
    "(bloque, nave, cama y cuadro) funciona como la columna vertebral: casi todo dato operativo se puede ubicar en ella. "
    "Sobre esa estructura se cuelgan catálogos que deben ser únicos para toda la organización, como el listado de plagas y "
    "enfermedades o el de variedades. Si cada área tuviera su propia lista, los reportes dejarían de cuadrar, que es justamente "
    "el problema típico de los \"silos de información\" que describen Laudon y Laudon (2024)."
)

# TABLA 2: DOMINIOS DE DATOS
t2 = doc.add_table(rows=7, cols=4)
t2.style = 'Table Grid'
t2.alignment = docx.enum.table.WD_TABLE_ALIGNMENT.CENTER
t2_rows = [
    ("Dominio de datos", "Dónde se origina", "Dónde se almacena", "Responsable (dueño del dato)"),
    ("Estructura de finca", "Jefatura de producción", "SQL Server (catálogo)", "Jefe de producción"),
    ("Monitoreo de plagas", "App Android en campo", "Base local → SQL Server", "Responsable fitosanitario"),
    ("Cosecha y postcosecha", "Salas de postcosecha", "Sistema de postcosecha / hojas de cálculo", "Jefe de postcosecha"),
    ("Clientes y pedidos", "Área comercial", "ERP / módulo comercial", "Gerencia comercial"),
    ("Facturación y contabilidad", "Administración", "ERP + SRI (comprobantes electrónicos)", "Contador general"),
    ("Personal y nómina", "Talento humano", "Sistema de nómina", "Jefe de talento humano")
]
for idx, r_data in enumerate(t2_rows):
    row = t2.rows[idx]
    for c_i, text in enumerate(r_data):
        p = row.cells[c_i].paragraphs[0]
        p.paragraph_format.space_before = docx.shared.Pt(2)
        p.paragraph_format.space_after = docx.shared.Pt(2)
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = docx.shared.Pt(9)
        if idx == 0 or c_i == 0:
            r.font.bold = True

add_caption("Tabla 2. Dominios de datos, ciclo de origen, almacenamiento y responsabilidad. Elaboración propia.")

add_h2("1.2 Flujo de la información dentro de la organización")
add_body(
    "El flujo no es lineal sino un ciclo: lo que se observa en campo se convierte en una decisión que vuelve al campo "
    "como una labor (por ejemplo, una aplicación fitosanitaria en un bloque específico). La Figura 2 muestra ese recorrido "
    "para el caso del monitoreo de plagas, que es el proceso mejor sistematizado de la empresa."
)

# FIGURA 2
fig2 = os.path.join(assets_dir, "figura2_ciclo_flujo.png")
if os.path.exists(fig2):
    doc.add_picture(fig2, width=docx.shared.Inches(6.2))
    doc.paragraphs[-1].alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.CENTER
add_caption("Figura 2. Ciclo del flujo de información en el proceso de monitoreo de plagas. Elaboración propia.")

add_body(
    "En las áreas comercial y administrativa el flujo es distinto: el pedido del cliente entra por el área de ventas, "
    "se cruza con la disponibilidad que reporta postcosecha, se arma la carga y finalmente se emite la factura electrónica, "
    "que el SRI autoriza en línea. Aquí todavía hay pasos manuales entre sistemas, como copiar la disponibilidad desde una "
    "hoja de cálculo, y ese es uno de los puntos que retomamos en el análisis."
)

# 2. ARQUITECTURA DE LOS SISTEMAS DE INFORMACIÓN
add_h1("2. Arquitectura de los sistemas de información")
add_body(
    "La capa de aplicaciones responde a la pregunta de qué software soporta cada proceso y cómo se comunican esos "
    "programas entre sí. Syamfithriani et al. (2024) señalan que la arquitectura empresarial aporta valor en la transformación "
    "digital cuando logra que sistemas y procesos funcionen de forma coherente, no por la cantidad de software que se tenga. "
    "En Valent Roses conviven un sistema desarrollado a medida y sistemas de tipo empaquetado para la parte administrativa."
)

# FIGURA 3
fig3 = os.path.join(assets_dir, "figura3_sistemas_informacion.png")
if os.path.exists(fig3):
    doc.add_picture(fig3, width=docx.shared.Inches(6.2))
    doc.paragraphs[-1].alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.CENTER
add_caption("Figura 3. Sistemas de información principales de Valent Roses y sus relaciones. Elaboración propia.")

add_h2("2.1 Descripción de los sistemas")

# TABLA 3: DESCRIPCIÓN DE SISTEMAS
t3 = doc.add_table(rows=7, cols=3)
t3.style = 'Table Grid'
t3.alignment = docx.enum.table.WD_TABLE_ALIGNMENT.CENTER
t3_rows = [
    ("Sistema", "Tipo", "Función y procesos que soporta"),
    ("Sistema de Monitoreo de Plagas", "Desarrollo propio (Android, Angular, .NET, SQL Server)", "Registro de plagas y enfermedades por cama y cuadro, gestión de catálogos de la finca, control de usuarios por rol y reportes gráficos de incidencia para la toma de decisiones fitosanitarias."),
    ("ERP administrativo-financiero", "Software empaquetado", "Contabilidad, compras de insumos (químicos, cartón, material de empaque), inventario y emisión de comprobantes electrónicos autorizados por el SRI."),
    ("Gestión comercial (CRM)", "Módulo del ERP u hojas de cálculo", "Registro de clientes, pedidos fijos y pedidos de temporada (San Valentín, Día de la Madre), seguimiento de reclamos."),
    ("Producción y postcosecha", "Mixto (planillas y sistema de etiquetado)", "Registro de tallos cosechados, clasificación por grado, armado de cajas y etiquetas de exportación."),
    ("Nómina y talento humano", "Software empaquetado", "Fichas de personal, asistencia, roles de pago y obligaciones con el IESS."),
    ("Sistema gestor de base de datos", "Microsoft SQL Server", "Almacena los datos del sistema de monitoreo; centraliza catálogos y registros históricos.")
]
for idx, r_data in enumerate(t3_rows):
    row = t3.rows[idx]
    for c_i, text in enumerate(r_data):
        p = row.cells[c_i].paragraphs[0]
        p.paragraph_format.space_before = docx.shared.Pt(2)
        p.paragraph_format.space_after = docx.shared.Pt(2)
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = docx.shared.Pt(9)
        if idx == 0 or c_i == 0:
            r.font.bold = True

add_caption("Tabla 3. Portafolio de aplicaciones de información y procesos soportados. Elaboración propia.")

add_h2("2.2 Cómo se relacionan")
add_body(
    "El sistema de monitoreo tiene una arquitectura en capas bien separada: los clientes (app y web) nunca tocan la base "
    "de datos directamente, sino que pasan por una API que valida al usuario y aplica las reglas de negocio. Esa decisión "
    "facilita mantener el sistema y agregar después otros clientes, por ejemplo un canal de mensajería, sin rehacer la lógica."
)
add_body(
    "El resto de sistemas, en cambio, se comunica sobre todo de forma manual. Ventas consulta la disponibilidad en una "
    "planilla de postcosecha, y talento humano carga en la nómina información que viene de registros de asistencia. En el "
    "diagrama esas conexiones aparecen en rojo punteado. No es algo raro en empresas medianas del sector, pero sí es donde "
    "aparecen los errores y los retrasos. Brée y Karger (2022) ubican la falta de alineación entre negocio y TI entre los retos "
    "más repetidos de la gestión de arquitectura empresarial: cada sistema funciona bien por separado, pero el proceso completo "
    "depende de personas que hacen de \"puente\"."
)

# 3. ARQUITECTURA TECNOLÓGICA (INFRAESTRUCTURA)
add_h1("3. Arquitectura tecnológica (infraestructura)")
add_body(
    "La capa tecnológica es el soporte físico y lógico de todo lo anterior: servidores, red, bases de datos, dispositivos "
    "y servicios de nube. En una florícola tiene una particularidad: buena parte de los usuarios trabaja dentro de invernaderos, "
    "lejos de las oficinas y con conectividad irregular, por lo que la red de campo pesa tanto como el centro de datos."
)

# FIGURA 4
fig4 = os.path.join(assets_dir, "figura4_infraestructura_tecnologica.png")
if os.path.exists(fig4):
    doc.add_picture(fig4, width=docx.shared.Inches(6.2))
    doc.paragraphs[-1].alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.CENTER
add_caption("Figura 4. Infraestructura tecnológica de Valent Roses y sus conexiones. Elaboración propia.")

add_h2("3.1 Componentes clave")

# TABLA 4: COMPONENTES
t4 = doc.add_table(rows=8, cols=2)
t4.style = 'Table Grid'
t4.alignment = docx.enum.table.WD_TABLE_ALIGNMENT.CENTER
t4_rows = [
    ("Componente", "Rol dentro de la operación"),
    ("Firewall / router", "Única puerta entre internet y la finca. Separa la DMZ de la red interna, publica solo el puerto HTTPS del servidor web y permite VPN para soporte remoto."),
    ("Servidor web (IIS)", "Aloja la API en .NET y el portal en Angular del sistema de monitoreo. Expone el servicio bajo un dominio propio con certificado SSL."),
    ("Servidor de base de datos", "SQL Server con la información de monitoreo. No se publica a internet; solo el servidor web y los equipos autorizados pueden conectarse."),
    ("Servidor de aplicaciones", "Ejecuta el ERP y el sistema de nómina, que se usan desde las PCs de oficina dentro de la LAN."),
    ("Red de campo", "Puntos de acceso exteriores y datos móviles. Como la cobertura es irregular, la aplicación móvil está diseñada para trabajar sin conexión."),
    ("Dispositivos", "Teléfonos o tablets Android en campo; PCs e impresoras de etiquetas en oficinas y postcosecha."),
    ("Respaldo y energía", "Copias diarias en un NAS y una copia fuera de la finca; UPS para evitar cortes en servidores durante fallas eléctricas, frecuentes en zonas rurales.")
]
for idx, (c0, c1) in enumerate(t4_rows):
    row = t4.rows[idx]
    row.cells[0].width = docx.shared.Inches(2.0)
    row.cells[1].width = docx.shared.Inches(4.5)
    for c_i, text in enumerate([c0, c1]):
        p = row.cells[c_i].paragraphs[0]
        p.paragraph_format.space_before = docx.shared.Pt(2)
        p.paragraph_format.space_after = docx.shared.Pt(2)
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = docx.shared.Pt(9.5)
        if idx == 0 or c_i == 0:
            r.font.bold = True

add_caption("Tabla 4. Componentes de infraestructura tecnológica y roles operativos. Elaboración propia.")

add_h2("3.2 Cómo se conectan para respaldar la operación")
add_body(
    "Seguimos un registro de punta a punta. El monitoreador guarda el dato en su teléfono dentro del invernadero. "
    "Cuando consigue señal, ya sea por un punto de acceso de la finca o por 4G, la aplicación envía los registros pendientes "
    "por HTTPS al dominio del sistema. La petición llega al firewall, que solo deja pasar ese tráfico hacia el servidor web "
    "en la DMZ. La API valida el token del usuario, revisa que la cama y la plaga existan en los catálogos y escribe en SQL "
    "Server, que está en la red interna y no es visible desde afuera. Desde las oficinas, el jefe técnico abre el portal "
    "web y ve la información actualizada en las gráficas."
)
add_body(
    "Esta separación por zonas responde a un principio básico de seguridad: si el servidor expuesto a internet fuera "
    "comprometido, el atacante todavía tendría que atravesar otra barrera para llegar a los datos. Es el tipo de control "
    "que la norma ISO/IEC 27001 pide documentar y que el NIST Cybersecurity Framework 2.0 agrupa dentro de la función "
    "Proteger (International Organization for Standardization, 2022; Pascoe et al., 2024)."
)

# 4. ANÁLISIS CRÍTICO
add_h1("4. Análisis crítico")
add_body(
    "Mirando las tres capas juntas, se nota que la arquitectura de Valent Roses está madura en un punto y fragmentada "
    "en el resto. El monitoreo de plagas tiene modelo de datos propio, separación en capas, control de acceso por roles "
    "y un diseño pensado para la realidad del campo. Lo demás todavía funciona como islas unidas por archivos de Excel "
    "y por la memoria de las personas. Khairina et al. (2024) recuerdan que una arquitectura empresarial se evalúa por cuánto "
    "ayuda a alinear la estrategia del negocio con la de TI, no por sus piezas aisladas, y aquí esa alineación todavía es parcial."
)

# TABLA 5: FORTALEZAS Y DEBILIDADES
t5 = doc.add_table(rows=2, cols=2)
t5.style = 'Table Grid'
t5.alignment = docx.enum.table.WD_TABLE_ALIGNMENT.CENTER
t5_rows = [
    ("Fortalezas", "Debilidades y riesgos"),
    ("• Captura del dato en el origen, sin transcripción en papel.\n• Diseño offline que se adapta a la falta de señal en invernaderos.\n• API como única vía de acceso a la base de datos.\n• Base de datos no expuesta a internet.\n• Estructura de finca usada como modelo común de ubicación.",
     "• Integración manual entre postcosecha, ventas y ERP.\n• Catálogos duplicados (variedades, clientes) en varios sistemas.\n• Dependencia de pocas personas que conocen el sistema propio.\n• Sin dueños del dato formalmente designados.\n• Los respaldos existen, pero no hay pruebas periódicas de restauración.")
]
for idx, (c0, c1) in enumerate(t5_rows):
    row = t5.rows[idx]
    row.cells[0].width = docx.shared.Inches(3.25)
    row.cells[1].width = docx.shared.Inches(3.25)
    for c_i, text in enumerate([c0, c1]):
        p = row.cells[c_i].paragraphs[0]
        p.paragraph_format.space_before = docx.shared.Pt(2)
        p.paragraph_format.space_after = docx.shared.Pt(2)
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = docx.shared.Pt(9.5)
        if idx == 0:
            r.font.bold = True

add_caption("Tabla 5. Matriz de fortalezas y debilidades de la arquitectura de Valent Roses. Elaboración propia.")

add_h2("4.1 Propuestas de mejora")
add_body(
    "Definir dueños del dato y un catálogo maestro. Que la estructura de finca, las variedades y los clientes "
    "tengan un solo origen oficial, del que los demás sistemas lean. Es una decisión más organizativa que técnica "
    "y es lo que más reduciría los reportes que no cuadran (Bernardo et al., 2024)."
)
add_body(
    "Integrar postcosecha con ventas mediante la API existente. Ya hay una API funcionando, así que extenderla "
    "para publicar la disponibilidad diaria de tallos evitaría que ventas trabaje con una planilla del día anterior."
)
add_body(
    "Documentar la arquitectura. Mantener actualizados los diagramas de este taller en un repositorio compartido, "
    "junto con el manual de despliegue del servidor IIS. Así el conocimiento no depende de una sola persona."
)
add_body(
    "Probar los respaldos. Restaurar al menos una vez al mes la base de datos en un ambiente de pruebas. "
    "Un respaldo que nunca se probó no es una garantía."
)
add_body(
    "Medir. Definir dos o tres indicadores simples (porcentaje de camas monitoreadas a tiempo, tiempo entre "
    "detección y aplicación, disponibilidad del servidor) para que TI pueda demostrar su aporte al negocio, como recomiendan "
    "los modelos de evaluación de arquitectura empresarial (Khairina et al., 2024)."
)

# 5. CONCLUSIONES
add_h1("5. Conclusiones")
add_body(
    "Separar la arquitectura en información, sistemas y tecnología nos obligó a ver cosas que en el día a día pasan "
    "desapercibidas. La más clara es que el problema principal de la empresa no es la falta de tecnología, sino la "
    "falta de integración: hay buenos componentes, pero el dato no siempre circula solo entre ellos."
)
add_body(
    "El sistema de monitoreo de plagas sirve como modelo de lo que se puede replicar en otras áreas: capturar el "
    "dato donde ocurre, centralizarlo detrás de una API y exponerlo en reportes útiles para quien decide. Extender "
    "ese patrón a postcosecha y ventas, junto con reglas claras sobre quién es dueño de cada dato, sería el siguiente "
    "paso natural para que la arquitectura de Valent Roses deje de crecer por partes y empiece a responder a una visión de conjunto."
)

# REFERENCIAS BIBLIOGRÁFICAS
add_h1("Referencias bibliográficas")

def add_bib(text):
    p = doc.add_paragraph()
    p.alignment = docx.enum.text.WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_after = docx.shared.Pt(5)
    p.paragraph_format.left_indent = docx.shared.Pt(22)
    p.paragraph_format.first_line_indent = docx.shared.Pt(-22)
    r = p.add_run(text)
    r.font.name = 'Times New Roman'
    r.font.size = docx.shared.Pt(10)
    return p

add_bib("Bernardo, B. M. V., São Mamede, H., Barroso, J. M. P., & Santos, V. M. P. D. (2024). Data governance & quality management—Innovation and breakthroughs across different fields. Journal of Innovation & Knowledge, 9(4), Artículo 100598. https://doi.org/10.1016/j.jik.2024.100598")
add_bib("Bliznak, K., Munk, M., & Pilkova, A. (2024). A systematic review of recent literature on data governance (2017–2023). IEEE Access, 12, 149875–149888. https://doi.org/10.1109/ACCESS.2024.3476373")
add_bib("Brée, T., & Karger, E. (2022). Challenges in enterprise architecture management: Overview and future research. Journal of Governance and Regulation, 11(2), 355–367. https://doi.org/10.22495/jgrv11i2siart15")
add_bib("International Organization for Standardization. (2022). Information security, cybersecurity and privacy protection — Information security management systems — Requirements (ISO/IEC 27001:2022). ISO.")
add_bib("Khairina, D. M., Purwanto, P., & Nugraheni, D. M. K. (2024). Systematic literature review on evaluation models and methods in enterprise architecture research. Bulletin of Electrical Engineering and Informatics, 13(4), 2851–2864. https://doi.org/10.11591/eei.v13i4.6943")
add_bib("Laudon, K. C., & Laudon, J. P. (2024). Management information systems: Managing the digital firm (17.ª ed., edición global). Pearson.")
add_bib("Pascoe, C., Quinn, S., & Scarfone, K. (2024). The NIST Cybersecurity Framework (CSF) 2.0 (NIST CSWP 29). National Institute of Standards and Technology. https://doi.org/10.6028/NIST.CSWP.29")
add_bib("Syamfithriani, T. S., Wibisono, Y., Munir, M., Wibowo, L. A., & Rahayu, A. (2024). Systematic literature review: The role of enterprise architecture in digital transformation in the era of the fourth industrial revolution. En Proceedings of the 8th Global Conference on Business, Management, and Entrepreneurship (GCBME 2023) (pp. 418–425). Atlantis Press. https://doi.org/10.2991/978-94-6463-443-3_55")
add_bib("The Open Group. (2022). The TOGAF standard (10.ª ed.). The Open Group.")

out_docx_path = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI\Tareas\felipe_ricaurte_taller1.4.docx"
doc.save(out_docx_path)
print("DOCX successfully saved at:", out_docx_path)
