import fitz  # PyMuPDF
import os
import json

def extract_pdf_data(pdf_path, output_dir):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    images_dir = os.path.join(output_dir, "images")
    if not os.path.exists(images_dir):
        os.makedirs(images_dir)
        
    doc = fitz.open(pdf_path)
    extraction_report = []

    for page_index in range(len(doc)):
        page = doc[page_index]
        page_num = page_index + 1
        text = page.get_text()
        
        page_data = {
            "page": page_num,
            "text": text,
            "images": []
        }
        
        image_list = page.get_images(full=True)
        
        for img_index, img in enumerate(image_list):
            xref = img[0]
            base_image = doc.extract_image(xref)
            image_bytes = base_image["image"]
            image_ext = base_image["ext"]
            
            image_filename = f"pag_{page_num}_img_{img_index + 1}.{image_ext}"
            image_path = os.path.join(images_dir, image_filename)
            
            with open(image_path, "wb") as f:
                f.write(image_bytes)
            
            page_data["images"].append({
                "filename": image_filename,
                "xref": xref,
                "format": image_ext,
                "size": len(image_bytes)
            })
            
        extraction_report.append(page_data)
        
    # Guardar reporte en JSON
    report_path = os.path.join(output_dir, "referencia_mapeo.json")
    with open(report_path, "w", encoding="utf-8") as f:
        json.dump(extraction_report, f, ensure_ascii=False, indent=2)
        
    # Guardar resumen en Markdown para fácil lectura
    md_path = os.path.join(output_dir, "resumen_extraccion.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(f"# Resumen de Extracción: {os.path.basename(pdf_path)}\n\n")
        for p in extraction_report:
            f.write(f"## Página {p['page']}\n")
            if p['images']:
                f.write("### Imágenes detectadas:\n")
                for img in p['images']:
                    f.write(f"- ![{img['filename']}](images/{img['filename']})\n")
            f.write("\n### Texto extraído:\n")
            f.write("```text\n")
            f.write(p['text'])
            f.write("\n```\n\n---\n\n")

    return report_path

if __name__ == "__main__":
    pdf_file = r"c:\Poemario_digital\contenido_fuente_original_manuscrita\Poemas parte 1.pdf"
    output_folder = r"c:\Poemario_digital\assets\extraccion_poemas_p1"
    print(f"Iniciando extracción de: {pdf_file}")
    report = extract_pdf_data(pdf_file, output_folder)
    print(f"Extracción completada. Reporte generado en: {report}")
