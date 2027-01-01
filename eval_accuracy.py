import mimetypes
import os
import time
import requests

API_URL = "http://127.0.0.1:8000/api/scan"
DATASET_DIR = "test_dataset"

CATEGORY_KEYWORDS = {
    "ewaste": ["e-waste", "ewaste", "electronic"],
    "plastic": ["plastic"],
    "metal": ["metal", "aluminum", "aluminium", "steel", "copper", "iron"],
    "paper": ["paper", "cardboard"],
    "organic": ["organic", "wet", "food", "bio"],
}

total = 0
correct = 0
errors = 0
per_class = {}

for true_label, keywords in CATEGORY_KEYWORDS.items():
    folder = os.path.join(DATASET_DIR, true_label)
    if not os.path.isdir(folder):
        continue

    class_total = 0
    class_correct = 0

    for fname in sorted(os.listdir(folder)):
        if not fname.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
            continue

        fpath = os.path.join(folder, fname)
        mime = mimetypes.guess_type(fpath)[0] or "application/octet-stream"
        print(f"Scanning {true_label}/{fname}...", flush=True)
        t0 = time.monotonic()

        try:
            with open(fpath, "rb") as f:
                resp = requests.post(
                    API_URL,
                    files={"file": (fname, f, mime)},
                    timeout=150,
                )
        except requests.RequestException as e:
            errors += 1
            print(f"[ERROR] {true_label}/{fname} -> {e}", flush=True)
            time.sleep(3)
            continue

        elapsed = time.monotonic() - t0
        if resp.status_code != 200:
            errors += 1
            print(f"[ERROR] {true_label}/{fname} -> HTTP {resp.status_code}: {resp.text[:300]} ({elapsed:.1f}s)", flush=True)
            time.sleep(3)
            continue

        data = resp.json()
        pred_cat = data.get("detected_category", "")
        pred_obj = data.get("detected_object_name", "")
        is_match = any(k in str(pred_cat).lower() for k in keywords)

        total += 1
        class_total += 1
        if is_match:
            correct += 1
            class_correct += 1

        status = "PASS" if is_match else "FAIL"
        display_cat = pred_cat if pred_cat else str(data)
        print(f"[{status}] {true_label}/{fname} -> Category: {display_cat} | Item: {pred_obj} ({elapsed:.1f}s)", flush=True)
        time.sleep(3)

    if class_total > 0:
        per_class[true_label] = (class_correct, class_total)

print("\n--- Accuracy Summary ---")
for cls, (c, t) in per_class.items():
    print(f"{cls:10s}: {c}/{t} ({(c / t) * 100:.1f}%)")

if total > 0:
    print(f"\nOverall Accuracy: {correct}/{total} ({(correct / total) * 100:.2f}%)")
else:
    print("\nNo images scored. Check the [ERROR] lines above.")

if errors > 0:
    print(f"Errors/Skipped: {errors}")
