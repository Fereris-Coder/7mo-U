import os
import win32com.client
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

src_path = r"C:\Users\renat\OneDrive\UNI\7mo semestre\documentos cientificos\Tareas\Taller3_Citas_Referencias_APA_Plagio_Cuaderno_S2_DocumentosCientificos.docx"
out_docx = r"C:\Users\renat\OneDrive\UNI\7mo semestre\documentos cientificos\Tareas\Taller3_Citas_Referencias_APA_Plagio_Resuelto.docx"
out_pdf = r"C:\Users\renat\OneDrive\UNI\7mo semestre\documentos cientificos\Tareas\Taller3_Citas_Referencias_APA_Plagio_Resuelto.pdf"

doc = Document(src_path)

# 1. Datos del estudiante en la Tabla 1
t1 = doc.tables[1]
t1.rows[0].cells[1].text = "Felipe Renato Ricaurte Solis"
t1.rows[1].cells[1].text = "9 de noviembre de 2026"

for row in t1.rows:
    for cell in row.cells:
        for p in cell.paragraphs:
            for r in p.runs:
                r.font.name = "Calibri"
                r.font.size = Pt(11)

# Diccionario con el contenido académico exacto
mapping = {
    # PARTE A
    (19, range(20, 23)): (
        "De acuerdo con los estándares de calidad del software, «las pruebas automatizadas reducen los errores repetitivos en el desarrollo de software, facilitan la detección temprana de fallos en la integración continua y liberan tiempo del equipo para tareas de diseño y análisis» (López, 2022, p. 14)."
    ),
    (26, range(27, 30)): (
        "Al respecto, Ramírez (2021) sostiene que «la documentación técnica clara ayuda al equipo a mantener la trazabilidad de requisitos, decisiones y cambios durante todo el ciclo de vida del producto, y reduce la dependencia de las personas que conocen el sistema» (p. 33)."
    ),
    (33, range(34, 37)): (
        "La incorporación de principios de experiencia de usuario en entornos virtuales formativos optimiza la asimilación de los contenidos y minimiza las barreras cognitivas, fomentando la continuidad y fidelización de los estudiantes en la plataforma (Gómez, 2020)."
    ),
    (40, range(41, 44)): (
        "• Forma narrativa:\n"
        "Torres y Medina (2023) argumentan que la implementación de metodologías ágiles agiliza la adaptación frente a variaciones en los requisitos del proyecto, consolida la comunicación directa con los clientes e incrementa la visibilidad temprana de los obstáculos en cada ciclo iterativo.\n\n"
        "• Forma parentética:\n"
        "La adopción de metodologías ágiles agiliza la capacidad de adaptación ante cambios en los requerimientos, potencia la comunicación bidireccional entre el cliente y el equipo de ingeniería y visibiliza oportunamente las desviaciones en cada entrega iterativa (Torres y Medina, 2023)."
    ),
    (47, range(48, 51)): (
        "Rivera et al. (2021) destacan que la revisión de código entre pares viabiliza la detección de inconsistencias algorítmicas no advertidas en pruebas automatizadas, optimiza la legibilidad del código fuente y promueve la unificación de estándares de desarrollo en el equipo."
    ),
    (54, range(55, 60)): (
        "En relación con las directrices de ciberseguridad en arquitecturas web, el Instituto Tecnológico de Software (ITS, 2024) manifiesta lo siguiente:\n\n"
        "    La seguridad en aplicaciones web exige validar las entradas, proteger las credenciales y monitorear los eventos sospechosos para reducir las vulnerabilidades explotables. Además, el equipo debe revisar los permisos, registrar los incidentes y actualizar las dependencias con frecuencia para disminuir la superficie de ataque en producción. (p. 9)"
    ),

    # PARTE B
    (64, range(65, 67)): (
        "Cisneros Estupiñán, M. y Olave Arias, G. (2019). Redacción y publicación de artículos científicos. Ecoe Ediciones.\n\n"
        "• Parte en cursiva: El título del libro (Redacción y publicación de artículos científicos)."
    ),
    (69, range(70, 72)): (
        "Brooks, F. P., Jr. (1987). No silver bullet: Essence and accidents of software engineering. Computer, 20(4), 10–19. https://doi.org/10.1109/MC.1987.1663532\n\n"
        "• Partes en cursiva: El nombre de la revista (Computer) y el número de volumen (20)."
    ),
    (74, range(75, 77)): (
        "Association for Computing Machinery. (2018). ACM Code of Ethics and Professional Conduct. https://www.acm.org/code-of-ethics\n\n"
        "• Parte en cursiva: El título del documento o portal web (ACM Code of Ethics and Professional Conduct)."
    ),
    (79, range(80, 82)): (
        "FREDDCOSMOS. (2022, 17 de noviembre). ÉTICA en la INDAGACIÓN CIENTÍFICA ¿CUÁLES son sus APLICACIONES - CyT [Video]. YouTube. https://www.youtube.com/watch?v=Vi3ZwsLRDAY\n\n"
        "• Parte en cursiva: El título del video (ÉTICA en la INDAGACIÓN CIENTÍFICA ¿CUÁLES son sus APLICACIONES - CyT)."
    ),
    (84, range(85, 87)): (
        "American Psychological Association. (2020). Publication manual of the American Psychological Association (7.ª ed.). https://doi.org/10.1037/0000165-000\n\n"
        "• Parte en cursiva: El título del manual (Publication manual of the American Psychological Association)."
    ),
    (88, range(89, 98)): (
        "American Psychological Association. (2020). Publication manual of the American Psychological Association (7.ª ed.). https://doi.org/10.1037/0000165-000\n\n"
        "Association for Computing Machinery. (2018). ACM Code of Ethics and Professional Conduct. https://www.acm.org/code-of-ethics\n\n"
        "Brooks, F. P., Jr. (1987). No silver bullet: Essence and accidents of software engineering. Computer, 20(4), 10–19. https://doi.org/10.1109/MC.1987.1663532\n\n"
        "Cisneros Estupiñán, M. y Olave Arias, G. (2019). Redacción y publicación de artículos científicos. Ecoe Ediciones.\n\n"
        "FREDDCOSMOS. (2022, 17 de noviembre). ÉTICA en la INDAGACIÓN CIENTÍFICA ¿CUÁLES son sus APLICACIONES - CyT [Video]. YouTube. https://www.youtube.com/watch?v=Vi3ZwsLRDAY"
    ),

    # PARTE D
    (140, range(141, 144)): (
        "En el marco de la ingeniería de software contemporánea, la adopción de la integración continua resulta fundamental, pues la automatización de pruebas ante cada actualización del código facilita la identificación prematura de defectos, abate los sobrecostos de corrección y aporta mayor certidumbre al progreso global del proyecto (Salazar, 2024)."
    ),
    (145, range(146, 149)): (
        "Salazar (2024) explica que la integración continua «permite detectar errores de forma temprana porque ejecuta pruebas automáticas en cada cambio del código» (p. 62)."
    ),
    (150, range(151, 158)): (
        "a) ¿Quiénes deben figurar como autores y por qué?\n"
        "Deben figurar Andrea, Bruno y Carla. De acuerdo con las normas internacionales de integridad científica (ICMJE y APA 7.ª ed.), para ostentar la condición de autor se exige haber realizado contribuciones intelectuales sustanciales al diseño de la investigación, a la obtención o análisis de datos, o a la redacción y revisión crítica del manuscrito. Andrea diseñó el estudio y redactó la introducción; Bruno programó el prototipo tecnológico y redactó la sección de resultados; y Carla analizó los datos empíricos. La exclusión de Bruno es éticamente inadmisible, pues su contribución técnica y redaccional es medular para la existencia del trabajo.\n\n"
        "b) ¿Qué faltas éticas hay en el caso?\n"
        "1. Autoría fantasma (Ghost authorship) contra Bruno: Consiste en omitir intencionalmente del listado de autores a un colaborador que realizó un aporte intelectual y práctico determinante en el desarrollo del prototipo y en la redacción del artículo.\n"
        "2. Autoría honoraria, regalada o de cortesía (Gift / Guest / Honorary authorship) al Ing. Díaz: Consiste en incluir como coautor al jefe de laboratorio únicamente por su jerarquía administrativa o por facilitar computadoras, sin haber participado en la concepción intelectual ni en la redacción o aprobación del manuscrito.\n\n"
        "c) ¿Cómo se reconoce adecuadamente el apoyo del ingeniero Díaz?\n"
        "La facilitación de equipamiento y espacios físicos no confiere derechos de autoría científica. Por ende, el apoyo del Ing. Díaz debe reconocerse formalmente en la sección de Agradecimientos (Acknowledgments) al final del artículo, indicando por ejemplo:\n"
        "«Los autores expresan su agradecimiento al Ing. Díaz y al personal del Laboratorio por facilitar la infraestructura informática y los equipos utilizados para la ejecución de este proyecto»."
    )
}

# Aplicar las respuestas del mapeo
for (target_idx, blank_range), ans_text in mapping.items():
    p = doc.paragraphs[target_idx]
    p.text = ans_text
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    for r in p.runs:
        r.font.name = "Calibri"
        r.font.size = Pt(10.5)
        r.font.color.rgb = RGBColor(15, 23, 42)
    for b_idx in blank_range:
        doc.paragraphs[b_idx].text = ""

# Casos C1 a C6
casos_c = {
    (104, 106, 107): {
        "check": "☑ Sí   ☐ No",
        "tipo": "Plagio directo / Clonación (copia literal no atribuida)",
        "just": "El estudiante reproduce textualmente el párrafo completo de Salazar (2024) y lo presenta como redacción propia tras una frase introductoria, sin utilizar comillas ni incorporar la cita del autor, año o número de página."
    },
    (110, 112, 113): {
        "check": "☑ Sí   ☐ No",
        "tipo": "Paráfrasis no citada (plagio de ideas / paráfrasis cosmética)",
        "just": "Se sustituyen términos por sinónimos («ayuda a encontrar errores pronto», «gasta menos»), pero se replica con exactitud la estructura argumental y la idea original de Salazar (2024) sin otorgar el debido crédito bibliográfico ni citar al autor."
    },
    (116, 118, 119): {
        "check": "☑ Sí   ☐ No",
        "tipo": "Plagio mosaico (parcheado) y atribución indebida",
        "just": "Se intercalan fragmentos textuales de la fuente original («permite detectar errores de forma temprana», «el equipo corrige fallos antes de que lleguen a producción») con expresiones personales («según nuestra experiencia»), simulando que son hallazgos del propio equipo sin citar la fuente."
    },
    (122, 124, 125): {
        "check": "☑ Sí   ☐ No",
        "tipo": "Cita textual incompleta / Infracción de citación (omisión de página)",
        "just": "Aunque el autor está acreditado y el texto se encuentra entre comillas, se omitió el número de página (p. 62). Según las normas APA 7.ª edición, toda cita directa requiere de forma obligatoria la indicación de la página para posibilitar la verificación exacta de la fuente."
    },
    (128, 130, 131): {
        "check": "☐ Sí   ☑ No",
        "tipo": "Ninguno (Paráfrasis legítima y correctamente atribuida)",
        "just": "El estudiante reformuló adecuadamente la idea original con vocabulario y sintaxis propios, reconociendo de forma explícita y formal la autoría mediante una cita narrativa de acuerdo a la norma APA 7 («Según Salazar (2024)...»)."
    },
    (134, 136, 137): {
        "check": "☑ Sí   ☐ No",
        "tipo": "Plagio de código fuente / Infracción de licencia de software",
        "just": "El código fuente es una obra intelectual protegida por derechos de autor y licencias de software (open source). Copiar código de forma íntegra sin declarar su origen, autor ni términos de licencia constituye plagio directo en el ejercicio ético de la ingeniería de software."
    }
}

for (p_check_idx, p_just_idx, p_empty_idx), c_info in casos_c.items():
    p_chk = doc.paragraphs[p_check_idx]
    p_chk.text = ""
    r1 = p_chk.add_run("¿Hay plagio?  ")
    r1.bold = True
    r2 = p_chk.add_run(f"{c_info['check']}      ")
    r2.bold = True
    r2.font.color.rgb = RGBColor(30, 58, 138)
    r3 = p_chk.add_run("Tipo: ")
    r3.bold = True
    r4 = p_chk.add_run(c_info['tipo'])
    r4.font.bold = True
    r4.font.color.rgb = RGBColor(15, 23, 42)
    
    p_j = doc.paragraphs[p_just_idx]
    p_j.text = c_info['just']
    p_j.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    for r in p_j.runs:
        r.font.name = "Calibri"
        r.font.size = Pt(10.5)
        r.font.color.rgb = RGBColor(15, 23, 42)
        
    doc.paragraphs[p_empty_idx].text = ""

# Guardar DOCX
doc.save(out_docx)
print("DOCX perfectamente resuelto guardado en:", out_docx)

# Conversión a PDF mediante Microsoft Word COM
word = win32com.client.Dispatch("Word.Application")
word.Visible = False
try:
    doc_word = word.Documents.Open(os.path.abspath(out_docx))
    doc_word.SaveAs(os.path.abspath(out_pdf), FileFormat=17) # 17 = wdFormatPDF
    doc_word.Close()
    print("PDF perfectamente resuelto guardado en:", out_pdf)
except Exception as e:
    print("Error convirtiendo a PDF:", e)
finally:
    word.Quit()
