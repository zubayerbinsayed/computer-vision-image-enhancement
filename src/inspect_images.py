
from pathlib import Path
import cv2

PROJECT_ROOT = Path(__file__).resolve().parent.parent
IMAGE_DIR = PROJECT_ROOT / "data" / "original"

IMAGE_FILES = [
    "image_01.jpg",
    "image_02.jpg",
    "image_03.jpg",
    "image_04.jpg",
]

print("\nIMAGE DATASET VERIFICATION")
print("-" * 40)

for filename in IMAGE_FILES:
    path = IMAGE_DIR / filename

    if not path.exists():
        print(f"[MISSING] {filename}")
        continue

    image = cv2.imread(str(path))

    if image is None:
        print(f"[ERROR] Cannot read {filename}")
        continue

    height, width, channels = image.shape

    print(f"\nImage: {filename}")
    print(f"Resolution: {width} x {height}")
    print(f"Channels: {channels}")
    print("Status: OK")

print("\nVerification completed!")
