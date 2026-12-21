from pathlib import Path
import cv2

# Project directories
PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_DIR = PROJECT_ROOT / "data" / "degraded"
OUTPUT_DIR = PROJECT_ROOT / "results" / "bilateral_filter"

IMAGE_FILES = [
    "image_01.png",
    "image_02.png",
    "image_03.png",
    "image_04.png",
]


def bilateral_filter(image):
    # Reduce noise while preserving edges
    return cv2.bilateralFilter(
        image,
        d=9,
        sigmaColor=50,
        sigmaSpace=50
    )


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    for filename in IMAGE_FILES:
        input_path = INPUT_DIR / filename
        image = cv2.imread(str(input_path))

        if image is None:
            print(f"[ERROR] Cannot read {filename}")
            continue

        enhanced = bilateral_filter(image)

        output_path = OUTPUT_DIR / filename

        if cv2.imwrite(str(output_path), enhanced):
            print(f"Processed: {filename}")
            print(f"Saved: {output_path}")
            print("Status: OK")
        else:
            print(f"[ERROR] Cannot save {filename}")

    print("\nBilateral filtering completed!")


if __name__ == "__main__":
    main()