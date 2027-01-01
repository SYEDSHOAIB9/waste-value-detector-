
def _safe_parse_json(raw_text: str) -> dict:
    import json, re
    cleaned = (raw_text or "").strip()
    cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"\s*```$", "", cleaned)
    start, end = cleaned.find("{"), cleaned.rfind("}")
    if start != -1 and end != -1 and end > start:
        cleaned = cleaned[start:end + 1]
    try:
        return json.loads(cleaned, strict=False)
    except json.JSONDecodeError:
        cleaned = re.sub(r'(?<!\\)\r\n|(?<!\\)\n|(?<!\\)\r', r'\\n', cleaned)
        cleaned = re.sub(r'(?<!\\)\t', r'\\t', cleaned)
        return json.loads(cleaned, strict=False)

import io
import json
import asyncio
from fastapi import APIRouter, UploadFile, File, HTTPException
from PIL import Image
from google.genai import types
from config import CAT_OPTIONS, COND_OPTIONS
from models import Step2AutoScan
from services.ocr_service import extract_ocr_text
from services.gemini_service import get_gemini_client, call_gemini_with_fallback, GeminiTimeout

router = APIRouter()


@router.post("/api/scan")
async def scan_item(file: UploadFile = File(...)):
    contents = await file.read()
    try:
        image = Image.open(io.BytesIO(contents))
        if image.mode != "RGB":
            image = image.convert("RGB")
        image.thumbnail((800, 800))  # Smaller image = faster upload and processing
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid image file.")

    try:
        client = get_gemini_client()
    except ValueError as e:
        raise HTTPException(status_code=500, detail=str(e))

    # OCR is CPU-bound, so run it in a worker thread
    tess_text = await asyncio.to_thread(extract_ocr_text, image)

    scan_prompt = f"Look carefully at this uploaded waste image and identify the exact object(s). Local OCR text: {tess_text}. 1. detected_object_name: Specific name. 2. detected_category: Closest match from {CAT_OPTIONS}. 3. detected_condition: Closest match from {COND_OPTIONS}. 4. estimated_weight_kg: Weight in kg (0.1 to 50.0). 5. ai_read_labels_or_text: Visible brand names or text."

    try:
        resp = await asyncio.to_thread(
            call_gemini_with_fallback,
            client,
            [image, scan_prompt],
            types.GenerateContentConfig(
                response_mime_type="application/json",
                response_schema=Step2AutoScan,
                temperature=0.1,
                max_output_tokens=1024,
            ),
        )
    except GeminiTimeout as e:
        raise HTTPException(status_code=504, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Gemini error: {e}")

    try:
        return _safe_parse_json(resp.text)
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Could not parse model response as JSON: {e}")
