from pathlib import Path

import cv2
import numpy as np


# Project directories
PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_DIR = PROJECT_ROOT / "data" / "degraded"
OUTPUT_DIR = PROJECT_ROOT / "results" / "contrast_stretching"

IMAGE_FILES = [
    "image_01.png",
    "image_02.png",
    "image_03.png",
    "image_04.png",
]


def contrast_stretch(image):
    """
    Apply percentile-based contrast stretching
    to the L channel in Lab colour space.
    """

    # Convert BGR image to Lab
    lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)

    # Extract lightness channel
    lightness = lab[:, :, 0].astype(np.float32)

    # Calculate 1st and 99th percentiles
    p1 = np.percentile(lightness, 1)
    p99 = np.percentile(lightness, 99)

    # Prevent division by zero
    if p99 <= p1:
        return image.copy()

    # Stretch intensity values
    stretched = (lightness - p1) * 255.0 / (p99 - p1)

    # Clip values to valid range
    lab[:, :, 0] = np.clip(stretched, 0, 255).astype(np.uint8)

    # Convert Lab back to BGR
    enhanced = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)

    return enhanced


def main():

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print("\nLINEAR CONTRAST STRETCHING")
    print("-" * 40)

    for filename in IMAGE_FILES:

        input_path = INPUT_DIR / filename

        image = cv2.imread(str(input_path))

        if image is None:
            print(f"[ERROR] Cannot read {filename}")
            continue

        enhanced = contrast_stretch(image)

        output_path = OUTPUT_DIR / filename

        cv2.imwrite(str(output_path), enhanced)

        print(f"Processed: {filename}")
        print(f"Saved: {output_path}")
        print("Status: OK")

    print("\nContrast stretching completed!")


if __name__ == "__main__":
    main()