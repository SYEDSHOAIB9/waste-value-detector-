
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
from typing import Optional
from fastapi import APIRouter, UploadFile, File, Form, HTTPException
from PIL import Image
from google.genai import types
from services.gemini_service import get_gemini_client, call_gemini_with_fallback, GeminiTimeout

router = APIRouter()

# Every key the Streamlit frontend reads, with a safe default
DEFAULTS = {
    "object_name": "Scanned Item",
    "item_description": "",
    "waste_type": "Mixed Waste",
    "disposal_category": "Household / Mixed Municipal Waste",
    "environmental_hazard_level": "Low",
    "recommended_action": "Sell to scrap buyer",
    "why_this_action": "",
    "recyclability_percentage": 0,
    "value_score_out_of_100": 0,
    "scrap_value_inr": 0,
    "repair_resale_value_inr": 0,
    "primary_materials": [],
    "recovery_steps": [],
    "reusable_components": [],
}

NUMERIC_KEYS = {"recyclability_percentage", "value_score_out_of_100", "scrap_value_inr", "repair_resale_value_inr"}
LIST_KEYS = {"primary_materials", "recovery_steps", "reusable_components"}


def _to_number(value, default=0):
    try:
        return round(float(value), 2)
    except (TypeError, ValueError):
        return default


def _normalize(data: dict, weight: float) -> dict:
    result = {}
    for key, default in DEFAULTS.items():
        value = data.get(key, default)
        if key in NUMERIC_KEYS:
            value = _to_number(value, default)
        elif key in LIST_KEYS:
            value = value if isinstance(value, list) else default
        elif value is None or value == "":
            value = default
        result[key] = value

    cleaned_parts = []
    for part in result["reusable_components"]:
        if isinstance(part, dict):
            cleaned_parts.append({
                "part_name": str(part.get("part_name", "Component")),
                "material": str(part.get("material", "Mixed")),
                "estimated_value_inr": _to_number(part.get("estimated_value_inr", 0)),
                "condition_note": str(part.get("condition_note", "")),
            })
    result["reusable_components"] = cleaned_parts
    result["primary_materials"] = [str(m) for m in result["primary_materials"]]
    result["recovery_steps"] = [str(s) for s in result["recovery_steps"]]
    return result


def _parse_json(raw_text):
    raw_text = raw_text.strip()
    if "```json" in raw_text:
        raw_text = raw_text.split("```json", 1)[1].split("```", 1)[0].strip()
    elif "```" in raw_text:
        raw_text = raw_text.split("```", 1)[1].split("```", 1)[0].strip()
    return json.loads(raw_text)


@router.post("/api/analyze")
async def analyze_item(
    file: UploadFile = File(...),
    object_name: str = Form("Scanned Item"),
    category: str = Form("Household / Mixed Municipal Waste"),
    condition: str = Form("Mixed / Needs Sorting or Repair"),
    weight: float = Form(1.0),
    ocr_text: Optional[str] = Form("")
):
    contents = await file.read()
    try:
        image = Image.open(io.BytesIO(contents))
        if image.mode != "RGB":
            image = image.convert("RGB")
        image.thumbnail((800, 800))
    except Exception:
        raise HTTPException(status_code=400, detail="Invalid image file.")

    try:
        client = get_gemini_client()
    except ValueError as e:
        raise HTTPException(status_code=500, detail=str(e))

    prompt = f"""Analyze this waste image for AI WasteValue in Mysuru, Karnataka, India.
Item: {object_name}. Category: {category}. Condition: {condition}. Weight: {weight} kg. OCR: {ocr_text}.

Return ONE valid JSON object with exactly these keys:
{{
  "object_name": "specific item name",
  "item_description": "short description of the item",
  "waste_type": "e.g. Plastic, Metal, E-Waste, Paper",
  "disposal_category": "correct bin or disposal route",
  "environmental_hazard_level": "Low, Medium or High",
  "recommended_action": "Repair, Resell, Recycle or Dispose",
  "why_this_action": "one or two sentences",
  "recyclability_percentage": 0,
  "value_score_out_of_100": 0,
  "scrap_value_inr": 0,
  "repair_resale_value_inr": 0,
  "primary_materials": ["material"],
  "recovery_steps": ["step"],
  "reusable_components": [
    {{"part_name": "name", "material": "material", "estimated_value_inr": 0, "condition_note": "note"}}
  ]
}}
All money values are in INR (numbers only). Keep text short. Output the JSON only."""

    try:
        response = await asyncio.to_thread(
            call_gemini_with_fallback,
            client,
            [image, prompt],
            types.GenerateContentConfig(temperature=0.1, max_output_tokens=2048, response_mime_type="application/json"),
        )
    except GeminiTimeout as e:
        raise HTTPException(status_code=504, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Gemini error: {e}")

    try:
        parsed = _safe_parse_json(response.text)
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"Could not parse model response as JSON: {e}")

    return _normalize(parsed, weight)
