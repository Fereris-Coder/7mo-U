import fitz
from PIL import Image
import io

template_pdf_path = r"C:\Users\renat\OneDrive\UNI\7mo semestre\documentos plantilla.pdf"
body_pdf_path = r"C:\Users\renat\OneDrive\UNI\7mo semestre\documentos cientificos\Tareas\temp_s4_body.pdf"
output_pdf_path = r"C:\Users\renat\OneDrive\UNI\7mo semestre\documentos cientificos\Tareas\Actividad_04_Semana4_Introduccion_Problema_Justificacion_Objetivos_UNIANDES_Oficial.pdf"

tmpl_doc = fitz.open(template_pdf_path)
body_doc = fitz.open(body_pdf_path)
out_doc = fitz.open()

print("Body pages count:", len(body_doc))

# ==========================================================
# 1. PÁGINA 1: PORTADA OFICIAL UNIANDES (FONDO CONTINUO Y LOGOS ORIGINALES)
# ==========================================================
out_doc.insert_pdf(tmpl_doc, from_page=0, to_page=0)
cover_page = out_doc[0]

# Extraemos la imagen de fondo limpia de la plantilla (Image 10)
img10_data = tmpl_doc.extract_image(10)["image"]
im10 = Image.open(io.BytesIO(img10_data))

# Coordenadas exactas en puntos de la portada para tapar los textos genéricos con puntos
lines_to_patch = [
    (100, 405, 495, 431), # FACULTAD
    (100, 433, 495, 459), # CARRERA
    (100, 484, 495, 510), # PROYECTO
    (100, 557, 495, 583), # TEMA
    (100, 629, 495, 655), # AUTOR
    (100, 678, 495, 704), # TUTOR
    (200, 743, 400, 765), # CIUDAD
]

sx = 1240.0 / 594.96
sy = 1754.0 / 842.04

for (x0, y0, x1, y1) in lines_to_patch:
    px0 = int(x0 * sx)
    py0 = int(y0 * sy)
    px1 = int(x1 * sx)
    py1 = int(y1 * sy)
    cropped = im10.crop((px0, py0, px1, py1))
    
    buf = io.BytesIO()
    cropped.save(buf, format="JPEG", quality=98)
    buf.seek(0)
    cover_page.insert_image(fitz.Rect(x0, y0, x1, y1), stream=buf.getvalue())

# Función para centrar texto tipográfico sobre el fondo
def insert_centered_text(page, y_center, text, fontname="times-bold", fontsize=11, color=(0, 0, 0)):
    page_width = page.rect.width
    lines = text.split("\n")
    line_height = fontsize * 1.35
    total_height = len(lines) * line_height
    start_y = y_center - (total_height / 2.0) + (fontsize * 0.85)
    
    for i, line in enumerate(lines):
        text_w = fitz.get_text_length(line, fontname=fontname, fontsize=fontsize)
        x = (page_width - text_w) / 2.0
        y = start_y + (i * line_height)
        page.insert_text(fitz.Point(x, y), line, fontname=fontname, fontsize=fontsize, color=color)

# Datos de la portada oficial para Grupo 4 (Semana 4)
insert_centered_text(cover_page, 417, "FACULTAD DE SISTEMAS MERCANTILES", fontname="times-bold", fontsize=12)
insert_centered_text(cover_page, 445, "CARRERA DE SOFTWARE", fontname="times-bold", fontsize=12)
insert_centered_text(cover_page, 496, "PROYECTO INTEGRADOR DE SABERES (PIS) - SÉPTIMO SEMESTRE", fontname="times-bold", fontsize=10.5)

tema_text = "APLICACIÓN MÓVIL MULTIPLATAFORMA PARA EL MONITOREO FITOSANITARIO,\nGEOLOCALIZACIÓN DE FOCOS Y CONTROL DE PLAGAS EN CULTIVOS FLORÍCOLAS\nDE LA EMPRESA “VALENTROSES” EN LA CIUDAD DE TABACUNDO"
insert_centered_text(cover_page, 570, tema_text, fontname="times-bold", fontsize=9.5)

autores_text = "Angel Stalin Aucancela Tamay\nFelipe Renato Ricaurte Solis\nGuido Fernando Rea Valverde"
insert_centered_text(cover_page, 642, autores_text, fontname="times-bold", fontsize=9.5)

insert_centered_text(cover_page, 691, "Ph.D. Susana Alexandra Arias Tapia, Msc.", fontname="times-bold", fontsize=10.5)
insert_centered_text(cover_page, 754, "AMBATO - ECUADOR\n2026", fontname="times-bold", fontsize=10)

# ==========================================================
# 2. PÁGINAS DE CONTENIDO (CON MEMBRETES Y PIE DE PÁGINA UNIANDES)
# ==========================================================
# Extraemos elementos visuales de la página 1 de la plantilla (encabezado y pie institucional)
tmpl_page1 = tmpl_doc[1]

header_rect = fitz.Rect(0, 0, 595, 75)
footer_rect = fitz.Rect(0, 770, 595, 842)

for i in range(len(body_doc)):
    body_page = body_doc[i]
    new_page = out_doc.new_page(width=body_page.rect.width, height=body_page.rect.height)
    
    # 1. Insertamos el contenido del cuerpo generado por Word
    new_page.show_pdf_page(new_page.rect, body_doc, i)
    
    # 2. Sobreponemos el encabezado institucional oficial UNIANDES
    new_page.show_pdf_page(header_rect, tmpl_doc, 1, clip=header_rect)
    
    # 3. Sobreponemos el pie de página institucional UNIANDES
    new_page.show_pdf_page(footer_rect, tmpl_doc, 1, clip=footer_rect)

out_doc.save(output_pdf_path)
out_doc.close()
body_doc.close()
tmpl_doc.close()

print("Final PDF generated successfully at:", output_pdf_path)
