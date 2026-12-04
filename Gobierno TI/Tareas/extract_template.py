import fitz
import os

pdf_path = r'C:\Users\renat\OneDrive\UNI\7mo semestre\documentos plantilla.pdf'
out_dir = r'C:\Users\renat\OneDrive\UNI\7mo semestre\Gobierno TI\Tareas\template_assets'
os.makedirs(out_dir, exist_ok=True)

doc = fitz.open(pdf_path)
print('Total pages in template:', len(doc))

for i, page in enumerate(doc):
    print(f'--- Page {i+1} ---')
    print('Text:', page.get_text()[:200])
    imgs = page.get_images()
    print(f'Images: {len(imgs)}')
    for j, img in enumerate(imgs):
        xref = img[0]
        bi = doc.extract_image(xref)
        ext = bi['ext']
        fname = f'page_{i+1}_img_{j}.{ext}'
        path = os.path.join(out_dir, fname)
        with open(path, 'wb') as f:
            f.write(bi['image'])
        print(f'  Saved {fname}: {bi["width"]}x{bi["height"]} ({len(bi["image"])} bytes)')
