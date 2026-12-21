
from pathlib import Path
import cv2
import matplotlib.pyplot as plt

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DEGRADED_DIR = PROJECT_ROOT / "data" / "degraded"
ENHANCED_DIR = PROJECT_ROOT / "results" / "contrast_stretching"
OUTPUT_DIR = PROJECT_ROOT / "results" / "comparisons"

IMAGE_FILES = [
    "image_01.png",
    "image_02.png",
    "image_03.png",
    "image_04.png",
]

fig, axes = plt.subplots(4, 2, figsize=(10, 16))

for index, filename in enumerate(IMAGE_FILES):
    degraded = cv2.imread(str(DEGRADED_DIR / filename))
    enhanced = cv2.imread(str(ENHANCED_DIR / filename))

    if degraded is None or enhanced is None:
        print(f"[ERROR] Could not load {filename}")
        continue

    degraded = cv2.cvtColor(degraded, cv2.COLOR_BGR2RGB)
    enhanced = cv2.cvtColor(enhanced, cv2.COLOR_BGR2RGB)

    axes[index, 0].imshow(degraded)
    axes[index, 0].set_title(f"{filename} - Degraded")

    axes[index, 1].imshow(enhanced)
    axes[index, 1].set_title(f"{filename} - Contrast stretching")

    axes[index, 0].axis("off")
    axes[index, 1].axis("off")

plt.tight_layout()

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

plt.savefig(
    OUTPUT_DIR / "contrast_comparison.png",
    dpi=150,
    bbox_inches="tight"
)

plt.show()

print("Contrast comparison completed!")