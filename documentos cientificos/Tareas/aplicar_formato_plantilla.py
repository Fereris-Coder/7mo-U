import docx
import os
import win32com.client
from docx.shared import Pt
from docx.enum.text import WD_BREAK, WD_ALIGN_PARAGRAPH

src_path = r"C:\Users\renat\OneDrive\UNI\7mo semestre\documentos cientificos\Tareas\Actividad_3_Taller_Practico_Redaccion_Cientifica.docx"
out_docx = r"C:\Users\renat\OneDrive\UNI\7mo semestre\documentos cientificos\Tareas\Taller_Redaccion_Cientifica_Formato_Oficial.docx"
out_pdf = r"C:\Users\renat\OneDrive\UNI\7mo semestre\documentos cientificos\Tareas\Taller_Redaccion_Cientifica_Formato_Oficial.pdf"

doc = docx.Document(src_path)

# Actualizar el nombre del estudiante en la tabla de datos institucionales (Tabla 0)
t0 = doc.tables[0]
for r in t0.rows:
    for c in r.cells:
        if "Completar" in c.text:
            c.text = "Felipe Renato Ricaurte Solis"

# Parrafo ancla inicial
ref = doc.paragraphs[0]

def add_p(text, bold=False, size=11, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=6, space_before=0, line_spacing=1.15):
    p = ref.insert_paragraph_before()
    p.alignment = align
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.line_spacing = line_spacing
    run = p.add_run(text)
    run.font.name = "Times New Roman"
    run.font.size = Pt(size)
    run.font.bold = bold
    return p

# Caratula exacta con el estilo de 'Base documento.docx' y 'documentos plantilla.pdf'
add_p("UNIVERSIDAD REGIONAL AUT\u00d3NOMA", bold=True, size=18, space_before=15, space_after=2)
add_p("DE LOS ANDES \u201cUNIANDES\u201d", bold=True, size=18, space_after=18)
add_p("", size=11, space_after=0)
add_p("FACULTAD DE SISTEMAS MERCANTILES", bold=False, size=11, space_after=4)
add_p("CARRERA DE SOFTWARE", bold=False, size=11, space_after=18)
add_p("MATERIA: CONSTRUCCI\u00d3N DE DOCUMENTOS CIENT\u00cdFICOS", bold=False, size=11, space_after=18)
add_p("TEMA: ACTIVIDAD 3: TALLER PR\u00c1CTICO DE REDACCI\u00d3N CIENT\u00cdFICA\n(EVIDENCIA PRINCIPAL DE APRENDIZAJE)", bold=True, size=11, space_after=28)
add_p("AUTOR: Felipe Renato Ricaurte Solis", bold=True, size=11, space_after=28, line_spacing=2.0)
add_p("DOCENTE:\nIng. Susana Arias Tapia, Msc.", bold=False, size=11, space_after=28)
add_p("S\u00c9PTIMO SEMESTRE \u2013 MODALIDAD EN L\u00cdNEA\nOCTUBRE 2026 \u2013 MARZO 2027", bold=False, size=10, space_after=32)
add_p("Ambato, Ecuador 2026", bold=False, size=11, space_after=10)

# Salto de pagina formal de caratula
p_br = ref.insert_paragraph_before()
p_br.add_run().add_break(WD_BREAK.PAGE)

# Limpiamos los parrafos de encabezado simple antes de la tabla 0
paras_to_remove = []
for p in doc.paragraphs:
    if p == p_br:
        continue
    if p.text.strip() in [
        "UNIVERSIDAD REGIONAL AUT\u00d3NOMA DE LOS ANDES",
        "\u201cUNIANDES\u201d",
        "FACULTAD DE SISTEMAS MERCANTILES",
        "CARRERA DE SOFTWARE",
        "ACTIVIDAD 3: TALLER PR\u00c1CTICO DE REDACCI\u00d3N CIENT\u00cdFICA\n(EVIDENCIA PRINCIPAL DE APRENDIZAJE)",
        ""
    ]:
        paras_to_remove.append(p)

for p in paras_to_remove[-6:]:
    p._element.getparent().remove(p._element)

doc.save(out_docx)
print("DOCX generado exitosamente:", out_docx)

# Conversion limpia a PDF mediante COM de Microsoft Word
word = win32com.client.Dispatch("Word.Application")
word.Visible = False
try:
    doc_word = word.Documents.Open(os.path.abspath(out_docx))
    doc_word.SaveAs(os.path.abspath(out_pdf), FileFormat=17) # 17 = wdFormatPDF
    doc_word.Close()
    print("PDF generado exitosamente:", out_pdf)
finally:
    word.Quit()
