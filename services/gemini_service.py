import os
import time
from google import genai
from google.genai import types
import config

REQUEST_TIMEOUT_S = 35   # Timeout for a single Gemini call (leaves time for fallback)
TOTAL_BUDGET_S = 130     # Whole retry/fallback chain must finish before the frontend's limit
MAX_RETRIES = 2          # Keep low so fallback model still gets enough time
RETRYABLE_MARKERS = ("503", "UNAVAILABLE", "429")
FALLBACK_MODEL = "gemini-3.5-flash-lite"

class GeminiTimeout(Exception):
    """Raised when no model responds within the time budget."""

def get_gemini_client():
    key = os.environ.get("GEMINI_API_KEY", "").strip() or config.BACKGROUND_API_KEY
    if not key and os.path.exists("api_key.txt"):
        with open("api_key.txt", "r") as kf:
            key = kf.read().strip()
    if not key:
        raise ValueError("GEMINI_API_KEY is missing! Save it in api_key.txt or export it.")
    return genai.Client(
        api_key=key,
        http_options=types.HttpOptions(
            timeout=REQUEST_TIMEOUT_S * 1000,  # milliseconds
            retry_options=types.HttpRetryOptions(attempts=1),  # our code handles retries
        ),
    )

def _is_client_timeout(err):
    return "timed out" in str(err).lower()

def call_gemini_with_fallback(client, contents, gen_config):
    deadline = time.monotonic() + TOTAL_BUDGET_S
    models_to_try = [config.AI_MODEL]
    if FALLBACK_MODEL and FALLBACK_MODEL not in models_to_try:
        models_to_try.append(FALLBACK_MODEL)

    last_err = None
    for model in models_to_try:
        for attempt in range(MAX_RETRIES):
            if time.monotonic() >= deadline:
                break
            t0 = time.monotonic()
            print(f"[Gemini] Trying {model} (attempt {attempt + 1}/{MAX_RETRIES})...", flush=True)
            try:
                resp = client.models.generate_content(
                    model=model,
                    contents=contents,
                    config=gen_config,
                )
                print(f"[Gemini] {model} responded in {time.monotonic() - t0:.1f}s", flush=True)
                return resp
            except Exception as e:
                last_err = e
                elapsed = time.monotonic() - t0
                print(f"[Gemini] {model} failed after {elapsed:.1f}s: {e}", flush=True)
                if _is_client_timeout(e):
                    break
                if any(m in str(e) for m in RETRYABLE_MARKERS):
                    if attempt == MAX_RETRIES - 1:
                        break
                    wait = min(2.0 * (2 ** attempt), 15.0)
                    if time.monotonic() + wait >= deadline:
                        break
                    print(f"[Gemini] Waiting {wait:.1f}s before retry...", flush=True)
                    time.sleep(wait)
                    continue
                break

    if time.monotonic() >= deadline or (last_err and _is_client_timeout(last_err)):
        raise GeminiTimeout(f"Gemini time budget exhausted (limit {TOTAL_BUDGET_S}s). Last error: {last_err}")
    raise Exception(f"Gemini API error: {last_err}")
