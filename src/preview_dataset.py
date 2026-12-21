
from pathlib import Path

import cv2
import matplotlib.pyplot as plt


PROJECT_ROOT = Path(__file__).resolve().parent.parent
REFERENCE_DIR = PROJECT_ROOT / "results" / "reference"
DEGRADED_DIR = PROJECT_ROOT / "data" / "degraded"
OUTPUT_DIR = PROJECT_ROOT / "results" / "comparisons"

IMAGE_FILES = [
    "image_01.png",
    "image_02.png",
    "image_03.png",
    "image_04.png",
]


fig, axes = plt.subplots(4, 2, figsize=(10, 16))

for index, filename in enumerate(IMAGE_FILES):
    reference = cv2.imread(str(REFERENCE_DIR / filename))
    degraded = cv2.imread(str(DEGRADED_DIR / filename))

    if reference is None or degraded is None:
        print(f"[ERROR] Could not load {filename}")
        continue

    reference = cv2.cvtColor(reference, cv2.COLOR_BGR2RGB)
    degraded = cv2.cvtColor(degraded, cv2.COLOR_BGR2RGB)

    axes[index, 0].imshow(reference)
    axes[index, 0].set_title(f"{filename} - Clean reference")

    axes[index, 1].imshow(degraded)
    axes[index, 1].set_title(f"{filename} - Degraded")

    axes[index, 0].axis("off")
    axes[index, 1].axis("off")

plt.tight_layout()

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

output_path = OUTPUT_DIR / "dataset_preview.png"
plt.savefig(output_path, dpi=150, bbox_inches="tight")
plt.show()

print(f"\nPreview saved to: {output_path}")
