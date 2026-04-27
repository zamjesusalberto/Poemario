import fitz  # PyMuPDF
import os

pdf_path = r"c:\Poemario_digital\contenido_fuente_original_manuscrita\poemas parte 2 final.pdf"
output_dir = r"c:\Poemario_digital\assets\extraccion_poemas_p2\images"

if not os.path.exists(output_dir):
    os.makedirs(output_dir)

doc = fitz.open(pdf_path)

for page_index in range(len(doc)):
    page = doc.load_page(page_index)
    pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))  # Super-resolution for better OCR/transcription
    output_filename = f"pag_{page_index + 1}_img_1.jpeg"
    output_path = os.path.join(output_dir, output_filename)
    pix.save(output_path)
    print(f"Página {page_index + 1} extraída en {output_path}")

doc.close()
