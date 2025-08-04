import os
import zipfile
import io
from PIL import Image
import pytesseract
import fitz  # PyMuPDF

# ✅ Set up Tesseract path if needed
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

def ocr_image(image: Image.Image):
    try:
        return pytesseract.image_to_string(image)
    except Exception as e:
        return f"❌ OCR failed: {e}"

# ✅ 1. OCR for scanned PDFs
def ocr_from_pdf(pdf_path):
    print(f"📄 Processing PDF: {pdf_path}")
    text = ""
    try:
        doc = fitz.open(pdf_path)
        for i, page in enumerate(doc):
            pix = page.get_pixmap(dpi=300)
            img = Image.open(io.BytesIO(pix.tobytes("png")))
            page_text = ocr_image(img)
            text += f"\n\n--- Page {i+1} ---\n{page_text}"
        doc.close()
        return text
    except Exception as e:
        return f"❌ Failed to process {pdf_path}: {e}"

# ✅ 2. OCR from DOCX embedded images
def ocr_from_docx(docx_path):
    print(f"📝 Processing DOCX: {docx_path}")
    text = ""
    try:
        with zipfile.ZipFile(docx_path, 'r') as zip_ref:
            image_files = [f for f in zip_ref.namelist() if f.startswith('word/media/')]
            for image_file in image_files:
                data = zip_ref.read(image_file)
                img = Image.open(io.BytesIO(data))
                page_text = ocr_image(img)
                text += f"\n\n--- {image_file} ---\n{page_text}"
    except Exception as e:
        text += f"\n❌ Error reading {docx_path}: {e}"
    return text

# ✅ 3. OCR from PPTX embedded images
def ocr_from_pptx(pptx_path):
    print(f"📊 Processing PPTX: {pptx_path}")
    text = ""
    try:
        with zipfile.ZipFile(pptx_path, 'r') as zip_ref:
            image_files = [f for f in zip_ref.namelist() if f.startswith('ppt/media/')]
            for image_file in image_files:
                data = zip_ref.read(image_file)
                img = Image.open(io.BytesIO(data))
                page_text = ocr_image(img)
                text += f"\n\n--- {image_file} ---\n{page_text}"
    except Exception as e:
        text += f"\n❌ Error reading {pptx_path}: {e}"
    return text

# ✅ 4. Main runner
def convert_all_with_ocr(folder_path="newdata", output_path="newconverted_ocr"):
    os.makedirs(output_path, exist_ok=True)
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)
        name, ext = os.path.splitext(filename.lower())

        if ext == ".pdf":
            content = ocr_from_pdf(file_path)
        elif ext == ".docx":
            content = ocr_from_docx(file_path)
        elif ext == ".pptx":
            content = ocr_from_pptx(file_path)
        else:
            print(f"⏩ Skipping unsupported file: {filename}")
            continue

        with open(os.path.join(output_path, name + ".txt"), "w", encoding="utf-8") as f:
            f.write(content)
        print(f"✅ Saved: {name}.txt")

# ✅ Run it
if __name__ == "__main__":
    convert_all_with_ocr("newdata", "newconverted_ocr")
