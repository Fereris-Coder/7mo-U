# -*- coding: utf-8 -*-
with open(r'C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI\Tareas\build_perfect_official_pdf.py', 'r', encoding='utf-8') as f:
    text = f.read()

# 1. Quitar encabezado redundante de 4 lineas en pagina 2
old_h = '''elements.append(Paragraph("UNIVERSIDAD REGIONAL AUTÓNOMA DE LOS ANDES", p2_univ))
    elements.append(Paragraph("“UNIANDES”", p2_sub))
    elements.append(Paragraph("FACULTAD DE SISTEMAS MERCANTILES", p2_fac))
    elements.append(Paragraph("CARRERA DE SOFTWARE", p2_car))'''

if old_h in text:
    text = text.replace(old_h, '# Encabezado institucional textual superior omitido para dejar solo la tabla de metadatos oficial')
    print("Replaced old header on page 2")
else:
    print("Warning: old_h not found")

# 2. Corregir redacción para no dejar fondos blancos
old_r = '''cover_page.add_redact_annot(fitz.Rect(90, 395, 500, 720), fill=None)
    cover_page.add_redact_annot(fitz.Rect(180, 740, 420, 775), fill=None)
    cover_page.apply_redactions()'''

new_r = '''for b in cover_page.get_text("blocks"):
        if b[4].strip() and not b[4].strip().startswith("UNIVERSIDAD"):
            cover_page.add_redact_annot(fitz.Rect(b[0], b[1], b[2], b[3]))
    cover_page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE)'''

if old_r in text:
    text = text.replace(old_r, new_r)
    print("Replaced old redaction logic with exact text-only redaction")
else:
    print("Warning: old_r not found")

with open(r'C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI\Tareas\build_perfect_official_pdf.py', 'w', encoding='utf-8') as f:
    f.write(text)

print("Patch complete!")
