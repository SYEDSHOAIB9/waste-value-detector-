import os
import time
from google import genai
from google.genai import types
import config

REQUEST_TIMEOUT_S = 80   # Timeout for a single Gemini call
TOTAL_BUDGET_S = 130     # Whole retry/fallback chain must finish before the frontend's limit
MAX_RETRIES = 4          # Attempts per model for overload errors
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
    # Our own HTTP client gave up waiting. Retrying would only wait again.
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
            try:
                return client.models.generate_content(
                    model=model,
                    contents=contents,
                    config=gen_config,
                )
            except Exception as e:
                last_err = e
                if _is_client_timeout(e):
                    raise GeminiTimeout(f"Gemini did not respond within {REQUEST_TIMEOUT_S}s: {e}") from e
                if any(m in str(e) for m in RETRYABLE_MARKERS):
                    wait = min(2.0 * (2 ** attempt), 15.0)  # 2s, 4s, 8s, ...
                    if time.monotonic() + wait >= deadline:
                        break
                    time.sleep(wait)
                    continue
                # Gemini-side deadline (504), bad model name, etc.: try the next model
                break

    if time.monotonic() >= deadline:
        raise GeminiTimeout(f"Gemini time budget of {TOTAL_BUDGET_S}s exhausted. Last error: {last_err}")
    raise Exception(f"Gemini API error: {last_err}")
