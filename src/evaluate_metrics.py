from pathlib import Path
import csv
import cv2

from skimage.metrics import peak_signal_noise_ratio
from skimage.metrics import structural_similarity


PROJECT_ROOT = Path(__file__).resolve().parent.parent

REFERENCE_DIR = PROJECT_ROOT / "results" / "reference"
OUTPUT_FILE = PROJECT_ROOT / "results" / "metrics.csv"

IMAGE_FILES = [
    "image_01.png",
    "image_02.png",
    "image_03.png",
    "image_04.png",
]

METHODS = {
    "Baseline": PROJECT_ROOT / "data" / "degraded",
    "Contrast Stretching": PROJECT_ROOT / "results" / "contrast_stretching",
    "Histogram Equalization": PROJECT_ROOT / "results" / "histogram_equalization",
    "Bilateral Filter": PROJECT_ROOT / "results" / "bilateral_filter",
}


def main():
    rows = []

    for filename in IMAGE_FILES:
        reference = cv2.imread(str(REFERENCE_DIR / filename))

        if reference is None:
            raise FileNotFoundError(REFERENCE_DIR / filename)

        print(f"\nImage: {filename}")
        print("-" * 60)

        for method, folder in METHODS.items():

            image = cv2.imread(str(folder / filename))

            if image is None:
                raise FileNotFoundError(folder / filename)

            if reference.shape != image.shape:
                raise ValueError(f"Image size mismatch: {filename}, {method}")

            # Calculate PSNR
            psnr = peak_signal_noise_ratio(
                reference, image, data_range=255
            )

            # Calculate SSIM for color images
            ssim = structural_similarity(
                reference,
                image,
                data_range=255,
                channel_axis=-1
            )

            rows.append([
                filename,
                method,
                round(psnr, 4),
                round(ssim, 4)
            ])

            print(f"{method:25} PSNR: {psnr:.2f} dB | SSIM: {ssim:.4f}")

    # Save experimental results as CSV
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Image", "Method", "PSNR_dB", "SSIM"])
        writer.writerows(rows)

    print(f"\nMetrics saved to: {OUTPUT_FILE}")
    print(f"Total evaluations: {len(rows)}")
    print("Evaluation completed successfully!")


if __name__ == "__main__":
    main()