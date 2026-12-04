import fitz
from PIL import Image
import io

template_pdf_path = r"C:\Users\renat\OneDrive\UNI\6to semestre\documentos plantilla.pdf"
body_pdf_path = r"C:\Users\renat\OneDrive\UNI\7mo semestre\documentos cientificos\Tareas\temp_clean_body_a4.pdf"
output_pdf_path = r"C:\Users\renat\OneDrive\UNI\7mo semestre\documentos cientificos\Tareas\Taller_Redaccion_Cientifica_UNIANDES_Oficial.pdf"

# Abrir documentos
tmpl_doc = fitz.open(template_pdf_path)
body_doc = fitz.open(body_pdf_path)
out_doc = fitz.open()

# ==========================================================
# 1. PÁGINA 1: PORTADA OFICIAL UNIANDES (CON FONDO CONTINUO PERFECTO)
# ==========================================================
out_doc.insert_pdf(tmpl_doc, from_page=0, to_page=0)
cover_page = out_doc[0]

# Extraemos la imagen de fondo limpia de la plantilla (Image 10)
img10_data = tmpl_doc.extract_image(10)["image"]
im10 = Image.open(io.BytesIO(img10_data))

# Líneas donde estaba el texto genérico con puntos que se deben sustituir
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

# Función para centrar texto tipográfico sobre el fondo transparente
def insert_centered_text(page, y_center, text, fontname="times-bold", fontsize=11, color=(0, 0, 0)):
    page_width = page.rect.width
    lines = text.split("\n")
    line_height = fontsize * 1.35
    total_height = len(lines) * line_height
    start_y = y_center - (total_height / 2) + fontsize
    
    for i, line in enumerate(lines):
        line_y = start_y + (i * line_height)
        line_width = fitz.get_text_length(line, fontname=fontname, fontsize=fontsize)
        start_x = (page_width - line_width) / 2
        page.insert_text(fitz.Point(start_x, line_y), line, fontname=fontname, fontsize=fontsize, color=color)

# Escribir los textos de la portada directamente sobre el fondo institucional
insert_centered_text(cover_page, 416, "FACULTAD DE SISTEMAS MERCANTILES", fontname="times-bold", fontsize=13, color=(0, 0, 0))
insert_centered_text(cover_page, 444, "CARRERA DE SOFTWARE", fontname="times-bold", fontsize=12, color=(0, 0, 0))

insert_centered_text(cover_page, 488, "CONSTRUCCI\u00d3N DE DOCUMENTOS CIENT\u00cdFICOS\nS\u00c9PTIMO SEMESTRE \u2013 MODALIDAD EN L\u00cdNEA", fontname="times-roman", fontsize=11, color=(0.1, 0.1, 0.1))

insert_centered_text(cover_page, 555, "ACTIVIDAD 3: TALLER PR\u00c1CTICO DE REDACCI\u00d3N CIENT\u00cdFICA\n(EVIDENCIA PRINCIPAL DE APRENDIZAJE)", fontname="times-bold", fontsize=12, color=(0.05, 0.15, 0.35))

insert_centered_text(cover_page, 630, "AUTOR: Felipe Renato Ricaurte Solis", fontname="times-bold", fontsize=11.5, color=(0, 0, 0))

insert_centered_text(cover_page, 680, "DOCENTE: Ing. Susana Arias Tapia, Msc.", fontname="times-roman", fontsize=11.5, color=(0, 0, 0))

insert_centered_text(cover_page, 750, "Ambato, Ecuador \u2013 2026", fontname="times-bold", fontsize=11, color=(0.2, 0.2, 0.2))

# ==========================================================
# 2. PÁGINAS 2 A N: CUERPO DEL TALLER CON FONDO INSTITUCIONAL Y PIE DE PÁGINA
# ==========================================================
for page_idx in range(len(body_doc)):
    # 1. Copiar la página de fondo institucional (marca de agua + logo pie de página)
    out_doc.insert_pdf(tmpl_doc, from_page=2, to_page=2)
    new_page = out_doc[-1]
    
    # 2. Superponer encima el contenido del taller
    new_page.show_pdf_page(new_page.rect, body_doc, page_idx)

out_doc.save(output_pdf_path)
print("PDF final ensamblado con exito:", output_pdf_path)
