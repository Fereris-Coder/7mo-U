import os
import io
from PIL import Image
import fitz

base_dir = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Aplicaicones Moviles\S1"
root_dir = r"C:\Users\renat\OneDrive\UNI\7mo semestre\Aplicaicones Moviles"
template_pdf = r"C:\Users\renat\OneDrive\UNI\7mo semestre\documentos plantilla.pdf"
infografia_img = os.path.join(base_dir, "infografia_linea_tiempo.png")

final_pdf_s1 = os.path.join(base_dir, "Tarea_1_Linea_de_Tiempo_Evolucion_Smartphone.pdf")
final_pdf_root = os.path.join(root_dir, "Tarea_1_Linea_de_Tiempo_Evolucion_Smartphone.pdf")

tmpl_doc = fitz.open(template_pdf)
out_doc = fitz.open()

# ==============================================================================
# PÁGINA 1: PORTADA INSTITUCIONAL OFICIAL UNIANDES
# ==============================================================================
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

insert_centered_text(cover_page, 416, "FACULTAD DE SISTEMAS MERCANTILES", fontname="times-bold", fontsize=13, color=(0, 0, 0))
insert_centered_text(cover_page, 444, "CARRERA DE SOFTWARE", fontname="times-bold", fontsize=12, color=(0, 0, 0))

insert_centered_text(cover_page, 488, "APLICACIONES MÓVILES\nSÉPTIMO SEMESTRE · MODALIDAD EN LÍNEA", fontname="times-roman", fontsize=11, color=(0.1, 0.1, 0.1))

insert_centered_text(cover_page, 555, "TAREA SEMANA 1: LÍNEA DE TIEMPO EVOLUCIÓN DEL SMARTPHONE\n(SEMANA 1 - ACTIVIDAD 4)", fontname="times-bold", fontsize=12, color=(0.05, 0.15, 0.35))

insert_centered_text(cover_page, 630, "AUTOR: Felipe Renato Ricaurte Solis", fontname="times-bold", fontsize=11.5, color=(0, 0, 0))

insert_centered_text(cover_page, 680, "DOCENTE: Ing. Fausto Alberto Viscaino Naranjo", fontname="times-roman", fontsize=11.5, color=(0, 0, 0))

insert_centered_text(cover_page, 750, "Ambato, Ecuador · 2026", fontname="times-bold", fontsize=11, color=(0.2, 0.2, 0.2))

# ==============================================================================
# PÁGINA 2: FONDO INSTITUCIONAL OFICIAL (PÁGINA 2 DE LA PLANTILLA) + SOLO LA ILUSTRACIÓN
# ==============================================================================
out_doc.insert_pdf(tmpl_doc, from_page=2, to_page=2)
timeline_page = out_doc[1]

# Insertamos la ilustración ocupando toda el área limpia entre el cabezal y el pie institucional
# rect x0=25, y0=35, x1=570, y1=760 deja espacio perfecto al logo "UNIVERSIDAD UNIANDES"
img_rect = fitz.Rect(25, 35, 570, 760)
timeline_page.insert_image(img_rect, filename=infografia_img, keep_proportion=True)

# Guardar documento final en ambas rutas
out_doc.save(final_pdf_s1)
out_doc.save(final_pdf_root)
print(f"PDF Oficial generado exitosamente con {len(out_doc)} páginas en:\n - {final_pdf_s1}\n - {final_pdf_root}")
