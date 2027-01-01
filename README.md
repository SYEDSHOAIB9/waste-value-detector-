# AI WasteValue v2 (Waste Value Detector)

An AI-powered waste identification, valuation, and disposal assistant built with **FastAPI**, **Streamlit**, **Google Gemini Vision**, and **Tesseract OCR**. Users upload a photo of a waste item to detect its category and condition, estimate scrap value in **INR**, get recycling/disposal guidance, and connect with local scrap buyers and e-waste collection centers in Mysuru.

## Key Features
- **AI Vision + OCR Scanning (`/api/scan`):** Combines Gemini Vision (`gemini-3.5-flash` with automatic timeout/overload fallback to `gemini-3.5-flash-lite`) and local Tesseract OCR to identify objects, read visible labels, classify waste categories, assess condition, and estimate weight.
- **Valuation & Disposal Analysis:** Generates INR scrap value estimates and actionable reuse, recycling, or safe disposal instructions.
- **Local Mysuru Recycling Network:** Integrates local scrap buyer contacts, e-waste center listings, Google Maps location lookup, and WhatsApp doorstep pickup links.
- **Accessibility & Hardware Helpers:** Includes browser voice readout (`voice_speaker.py`) and Bluetooth helper components (`bluetooth_helper.py`).

## Tech Stack
| Layer | Technology |
| :--- | :--- |
| **Frontend** | Streamlit |
| **Backend API** | FastAPI + Uvicorn |
| **Vision AI** | Google GenAI SDK (`gemini-3.5-flash`, fallback `gemini-3.5-flash-lite`) |
| **Local OCR** | Tesseract OCR + Pillow |

## Project Structure
```text
ai-wastevalue-v2/
├── main.py                     # FastAPI entry point & API key bootstrap
├── frontend.py                 # Streamlit dashboard entry point
├── config.py                   # Model names, category/condition options, Mysuru contacts
├── models.py                   # Pydantic schemas for structured Gemini responses
├── routers/
│   ├── scan_router.py          # POST /api/scan (image downscaling, OCR, Gemini Vision)
│   └── analyze_router.py       # Valuation and disposal analysis endpoint
├── services/
│   ├── gemini_service.py       # Gemini client with timeout budgets, retries & fallback
│   └── ocr_service.py          # Local Tesseract OCR extraction
├── components/                 # Modular Streamlit UI (steps 1–3, maps, WhatsApp, voice, sidebar)
├── eval_accuracy.py            # Batch dataset accuracy evaluator against /api/scan
├── test_unit.py                # Unit tests
└── requirements.txt            # Python dependencies
```

## Setup & Installation

### 1. Prerequisites
- Python 3.10+
- Tesseract OCR installed on your system:
  ```bash
  sudo apt update && sudo apt install -y tesseract-ocr
  ```

### 2. Clone and Install Dependencies
```bash
git clone [https://github.com/SYEDSHOAIB9/waste-value-detector-.git](https://github.com/SYEDSHOAIB9/waste-value-detector-.git)
cd waste-value-detector-
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 3. Configure Your Gemini API Key
Set the `GEMINI_API_KEY` environment variable (recommended):
```bash
export GEMINI_API_KEY="your_api_key_here"
```
Or save the key inside a local `api_key.txt` file in the project root. Both `.env` and `api_key.txt` are excluded via `.gitignore`.

## Running the App

Start the FastAPI backend in **Terminal 1**:
```bash
source venv/bin/activate
uvicorn main:app --port 8000
```

Start the Streamlit frontend in **Terminal 2**:
```bash
source venv/bin/activate
streamlit run frontend.py
```

Open **`http://localhost:8501`** in your browser. Interactive API docs are available at **`http://127.0.0.1:8000/docs`**.

## Running Accuracy Evaluation
Place labeled test images inside `test_dataset/<category>/` (`ewaste`, `plastic`, `metal`, `paper`, `organic`), ensure Uvicorn is running on port `8000`, and run:
```bash
python3 -u eval_accuracy.py
```
