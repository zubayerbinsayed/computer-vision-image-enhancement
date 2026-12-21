
from pathlib import Path
import cv2

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_DIR = PROJECT_ROOT / "data" / "degraded"
OUTPUT_DIR = PROJECT_ROOT / "results" / "histogram_equalization"

IMAGE_FILES = [
    "image_01.png",
    "image_02.png",
    "image_03.png",
    "image_04.png",
]


def histogram_equalization(image):
    # Convert BGR image to LAB color space
    lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)

    # Separate luminance and color channels
    l_channel, a_channel, b_channel = cv2.split(lab)

    # Apply histogram equalization to luminance only
    equalized_l = cv2.equalizeHist(l_channel)

    # Merge the channels
    enhanced_lab = cv2.merge((equalized_l, a_channel, b_channel))

    # Convert back to BGR
    enhanced = cv2.cvtColor(enhanced_lab, cv2.COLOR_LAB2BGR)

    return enhanced


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    print("\nHISTOGRAM EQUALIZATION")
    print("-" * 40)

    for filename in IMAGE_FILES:
        input_path = INPUT_DIR / filename

        if not input_path.exists():
            print(f"[MISSING] {filename}")
            continue

        image = cv2.imread(str(input_path))

        if image is None:
            print(f"[ERROR] Cannot read {filename}")
            continue

        enhanced = histogram_equalization(image)

        output_path = OUTPUT_DIR / filename
        cv2.imwrite(str(output_path), enhanced)

        print(f"Processed: {filename}")
        print(f"Saved: {output_path}")
        print("Status: OK")

    print("\nHistogram equalization completed!")


if __name__ == "__main__":
    main()