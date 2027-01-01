import os
import requests

API_URL = "http://127.0.0.1:8000/api/scan"
DATASET_DIR = "test_dataset"

CATEGORY_KEYWORDS = {
    "ewaste": ["e-waste", "ewaste", "electronic", "gadget", "device"],
    "plastic": ["plastic", "polymer", "pet"],
    "metal": ["metal", "tin", "aluminum", "steel", "copper", "iron"],
    "paper": ["paper", "cardboard", "book", "newspaper"],
    "organic": ["organic", "wet", "kitchen", "food", "bio"],
}

total = 0
correct = 0
per_class = {}

for true_label, keywords in CATEGORY_KEYWORDS.items():
    folder = os.path.join(DATASET_DIR, true_label)
    if not os.path.isdir(folder):
        continue

    class_total = 0
    class_correct = 0

    for fname in os.listdir(folder):
        if not fname.lower().endswith((".jpg", ".jpeg", ".png", ".webp")):
            continue

        fpath = os.path.join(folder, fname)
        with open(fpath, "rb") as f:
            resp = requests.post(API_URL, files={"file": (fname, f, "image/jpeg")}, timeout=90)

        if resp.status_code != 200:
            print(f"[ERROR] {fname}: HTTP {resp.status_code}")
            continue

        data = resp.json()
        # Handle nested {"data": {...}} or flat JSON
        payload = data.get("data", data) if isinstance(data, dict) else {}
        pred_cat = (
            payload.get("waste_category")
            or payload.get("category")
            or payload.get("item_category")
            or payload.get("predicted_category")
            or str(payload)
        )
        pred_lower = str(pred_cat).lower()
        is_match = any(k in pred_lower for k in keywords)

        total += 1
        class_total += 1
        if is_match:
            correct += 1
            class_correct += 1

        status = "PASS" if is_match else "FAIL"
        print(f"[{status}] {true_label}/{fname} -> Predicted: {pred_cat}")

    if class_total > 0:
        per_class[true_label] = (class_correct, class_total)

print("\n--- Accuracy Summary ---")
for cls, (c, t) in per_class.items():
    print(f"{cls:10s}: {c}/{t} ({(c / t) * 100:.1f}%)")

if total > 0:
    print(f"\nOverall Accuracy: {correct}/{total} ({(correct / total) * 100:.2f}%)")
else:
    print("No test images found. Check your test_dataset/ folders.")
