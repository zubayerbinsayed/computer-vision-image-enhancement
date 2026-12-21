
from pathlib import Path

import cv2
import numpy as np


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
ORIGINAL_DIR = PROJECT_ROOT / "data" / "original"
DEGRADED_DIR = PROJECT_ROOT / "data" / "degraded"
REFERENCE_DIR = PROJECT_ROOT / "results" / "reference"

IMAGE_FILES = [
    "image_01.jpg",
    "image_02.jpg",
    "image_03.jpg",
    "image_04.jpg",
]

# Fixed experimental parameters
SEED = 42
MAX_DIMENSION = 1600
CONTRAST_FACTOR = 0.65
NOISE_STD = 5.0
MIDPOINT = 127.5


def resize_image(image, max_dimension):
    """Resize while preserving the original aspect ratio."""
    height, width = image.shape[:2]

    scale = min(1.0, max_dimension / max(height, width))

    if scale < 1.0:
        new_width = int(width * scale)
        new_height = int(height * scale)

        image = cv2.resize(
            image,
            (new_width, new_height),
            interpolation=cv2.INTER_AREA,
        )

    return image


def create_degraded_image(image, rng):
    """Reduce contrast and add reproducible Gaussian noise."""
    image_float = image.astype(np.float32)

    low_contrast = (
        CONTRAST_FACTOR * (image_float - MIDPOINT) + MIDPOINT
    )

    noise = rng.normal(
        loc=0.0,
        scale=NOISE_STD,
        size=image.shape,
    ).astype(np.float32)

    degraded = low_contrast + noise

    degraded = np.clip(degraded, 0, 255)
    return degraded.astype(np.uint8)


def main():
    DEGRADED_DIR.mkdir(parents=True, exist_ok=True)
    REFERENCE_DIR.mkdir(parents=True, exist_ok=True)

    print("\nCREATING DEGRADED DATASET")
    print("-" * 45)

    for index, filename in enumerate(IMAGE_FILES):
        original_path = ORIGINAL_DIR / filename

        image = cv2.imread(str(original_path))

        if image is None:
            print(f"[ERROR] Cannot read {filename}")
            continue

        # Create a smaller working copy
        reference = resize_image(image, MAX_DIMENSION)

        # A separate deterministic seed for each image
        rng = np.random.default_rng(SEED + index)

        degraded = create_degraded_image(reference, rng)

        output_name = Path(filename).stem + ".png"

        reference_path = REFERENCE_DIR / output_name
        degraded_path = DEGRADED_DIR / output_name

        cv2.imwrite(str(reference_path), reference)
        cv2.imwrite(str(degraded_path), degraded)

        height, width = reference.shape[:2]

        print(f"\nImage: {filename}")
        print(f"Working resolution: {width} x {height}")
        print(f"Reference saved: {reference_path.name}")
        print(f"Degraded saved: {degraded_path.name}")
        print("Status: OK")

    print("\nDegraded dataset creation completed!")


if __name__ == "__main__":
    main()
