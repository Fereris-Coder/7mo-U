import docx
import os
import win32com.client
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK

src_path = r"C:\Users\renat\OneDrive\UNI\7mo semestre\documentos cientificos\Tareas\Actividad_3_Taller_Practico_Redaccion_Cientifica.docx"
out_docx = r"C:\Users\renat\OneDrive\UNI\7mo semestre\documentos cientificos\Tareas\Actividad_3_Taller_Practico_Redaccion_Cientifica_Entrega.docx"
out_pdf = r"C:\Users\renat\OneDrive\UNI\7mo semestre\documentos cientificos\Tareas\Actividad_3_Taller_Practico_Redaccion_Cientifica_Entrega.pdf"

doc = docx.Document(src_path)

# Referencia al primer parrafo
ref = doc.paragraphs[0]

def add_p(text, bold=False, size=12, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=6, space_before=0):
    p = ref.insert_paragraph_before()
    p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.line_spacing = 1.15
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(size)
    run.font.bold = bold
    return p

# Portada institucional UNIANDES
add_p("UNIVERSIDAD REGIONAL AUT\u00d3NOMA DE LOS ANDES", bold=True, size=16, space_after=2, space_before=15)
add_p("\u201cUNIANDES\u201d", bold=True, size=15, space_after=20)

add_p("FACULTAD DE SISTEMAS MERCANTILES", bold=True, size=13, space_after=4)
add_p("CARRERA DE SOFTWARE", bold=True, size=13, space_after=40)

add_p("ASIGNATURA:", bold=True, size=11, space_after=2)
add_p("CONSTRUCCI\u00d3N DE DOCUMENTOS CIENT\u00cdFICOS", bold=False, size=12, space_after=22)

add_p("TEMA:", bold=True, size=11, space_after=2)
add_p("ACTIVIDAD 3: TALLER PR\u00c1CTICO DE REDACCI\u00d3N CIENT\u00cdFICA\n(EVIDENCIA PRINCIPAL DE APRENDIZAJE)", bold=True, size=12, space_after=35)

add_p("AUTOR:", bold=True, size=11, space_after=2)
add_p("Felipe Renato Ricaurte Solis", bold=False, size=12, space_after=22)

add_p("DOCENTE:", bold=True, size=11, space_after=2)
add_p("Ing. Susana Arias Tapia, Msc.", bold=False, size=12, space_after=22)

add_p("NIVEL:", bold=True, size=11, space_after=2)
add_p("S\u00e9ptimo Semestre \u2013 Modalidad En L\u00ednea\nPer\u00edodo Acad\u00e9mico: Octubre 2026 \u2013 Marzo 2027", bold=False, size=11, space_after=45)

add_p("Ambato \u2013 Ecuador\n2026", bold=True, size=11, space_after=12)

# Salto de pagina para la portada
p_br = ref.insert_paragraph_before()
p_br.add_run().add_break(WD_BREAK.PAGE)

# Eliminamos los 7 parrafos antiguos de encabezado simple sin formato
# (para que la seccion 1 comience limpia en la pagina 2 con su encabezado)
target_remove = []
for p in doc.paragraphs:
    if p.text.strip().startswith("1. INTRODUCCI"):
        break
    # Solo eliminar parrafos viejos (que estan despues del salto de pagina)
    # Una forma segura es remover los parrafos que coinciden con los textos antiguos:
    if p.text.strip() in [
        "UNIVERSIDAD REGIONAL AUT\u00d3NOMA DE LOS ANDES",
        "\u201cUNIANDES\u201d",
        "FACULTAD DE SISTEMAS MERCANTILES",
        "CARRERA DE SOFTWARE",
        "ACTIVIDAD 3: TALLER PR\u00c1CTICO DE REDACCI\u00d3N CIENT\u00cdFICA\n(EVIDENCIA PRINCIPAL DE APRENDIZAJE)",
        ""
    ] and p != p_br:
        target_remove.append(p)

# Solo los ultimos 7 antes del texto 1. INTRODUCCION
for p in target_remove[-7:]:
    p._element.getparent().remove(p._element)

doc.save(out_docx)
print("DOCX generado:", out_docx)

# Conversion limpia a PDF mediante Microsoft Word
word = win32com.client.Dispatch("Word.Application")
word.Visible = False
try:
    doc_word = word.Documents.Open(os.path.abspath(out_docx))
    doc_word.SaveAs(os.path.abspath(out_pdf), FileFormat=17) # 17 = wdFormatPDF
    doc_word.Close()
    print("PDF generado exitosamente:", out_pdf)
finally:
    word.Quit()
