from PIL import Image
import pytesseract
import subprocess

def extract_ocr_text(image: Image.Image) -> str:
    try:
        subprocess.run(["tesseract", "--version"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=2)
        return pytesseract.image_to_string(image).strip()
    except Exception:
        return ""

