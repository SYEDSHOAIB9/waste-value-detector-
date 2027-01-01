import os
import glob

def find_latest_bluetooth_image():
    search_paths = []
    for u in glob.glob("/mnt/c/Users/*"):
        if os.path.basename(u) not in ["Public", "Default", "Default User", "All Users"]:
            search_paths.extend([
                os.path.join(u, "Documents", "Bluetooth Exchange Folder"),
                os.path.join(u, "Documents"),
                os.path.join(u, "Downloads"),
                os.path.join(u, "Pictures"),
            ])
    image_files = []
    for folder in search_paths:
        if os.path.exists(folder):
            for ext in ("*.jpg", "*.jpeg", "*.png", "*.webp", "*.JPG", "*.JPEG", "*.PNG"):
                image_files.extend(glob.glob(os.path.join(folder, ext)))
    return max(image_files, key=os.path.getmtime) if image_files else None
