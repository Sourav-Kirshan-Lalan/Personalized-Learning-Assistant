import fitz
from pptx import Presentation
from PIL import Image
import pytesseract, io
from langchain.text_splitter import RecursiveCharacterTextSplitter

def extract_pages_and_images(pdf_path):
    doc = fitz.open(pdf_path)
    results = []
    for page_num in range(len(doc)):
        page = doc[page_num]
        text = page.get_text("text")
        images = []
        for img in page.get_images(full=True):
            xref = img[0]
            base = doc.extract_image(xref)
            pil = Image.open(io.BytesIO(base["image"])).convert("RGB")
            images.append({"image": pil, "page": page_num + 1})
        results.append({"page": page_num + 1, "text": text, "images": images})
    return results

def extract_slides_and_images(pptx_path):
    prs = Presentation(pptx_path)
    results = []
    for i, slide in enumerate(prs.slides, start=1):
        text = "\n".join(
            shape.text for shape in slide.shapes if hasattr(shape, "text")
        )
        images = []
        for shape in slide.shapes:
            if shape.shape_type == 13:
                img = Image.open(io.BytesIO(shape.image.blob)).convert("RGB")
                images.append({"image": img, "slide": i})
        results.append({"slide": i, "text": text, "images": images})
    return results

def chunk_extracted_text(docs, chunk_size=500, chunk_overlap=100):
    splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    all_chunks = []
    for item in docs:
        text = item["text"]
        if text.strip():
            chunks = splitter.split_text(text)
            for c in chunks:
                all_chunks.append({
                    "source": f"page_{item.get('page', item.get('slide'))}",
                    "text": c
                })
    return all_chunks
