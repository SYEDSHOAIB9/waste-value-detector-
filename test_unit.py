import io
from PIL import Image
from fastapi.testclient import TestClient

import config
import models
from main import app

client = TestClient(app)


def test_core_modules_import():
    """Verify core project modules load without syntax or import errors."""
    assert config is not None
    assert models is not None
    assert app is not None


def test_image_downscaling_and_rgb_conversion():
    """Verify PIL can normalize and resize an RGBA image to RGB."""
    img = Image.new("RGBA", (2000, 1500), color=(255, 0, 0, 255))
    rgb_img = img.convert("RGB")
    rgb_img.thumbnail((1024, 1024))
    assert rgb_img.mode == "RGB"
    assert rgb_img.width <= 1024 and rgb_img.height <= 1024


def test_pydantic_models_exist():
    """Verify required Pydantic schema classes are defined in models.py."""
    assert hasattr(models, "Step2AutoScan")
    assert hasattr(models, "ComponentValue")
    assert hasattr(models, "CombinedWasteReport")


def test_scan_endpoint_rejects_invalid_file():
    """TC-03: Sending a non-image file to /api/scan should return HTTP 400."""
    fake_file = io.BytesIO(b"this is not an image")
    response = client.post(
        "/api/scan",
        files={"file": ("bad.txt", fake_file, "text/plain")},
    )
    assert response.status_code in (400, 422)
