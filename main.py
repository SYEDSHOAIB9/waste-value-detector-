import os
from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers.scan_router import router as scan_router
from routers.analyze_router import router as analyze_router

# Load the Gemini key from the environment, or from api_key.txt.
# No interactive prompt, so startup can't hang waiting for input.
if not os.environ.get("GEMINI_API_KEY"):
    key_file = Path(__file__).parent / "api_key.txt"
    if key_file.exists():
        os.environ["GEMINI_API_KEY"] = key_file.read_text().strip()
    else:
        raise RuntimeError(
            "GEMINI_API_KEY is not set and api_key.txt was not found. "
            "Set the environment variable or create api_key.txt next to main.py."
        )

app = FastAPI(title="AI WasteValue v2 Backend", version="2.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(scan_router)
app.include_router(analyze_router)

@app.get("/")
def health_check():
    return {"status": "ok", "service": "AI WasteValue v2 FastAPI Backend"}
