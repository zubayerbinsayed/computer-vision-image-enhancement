from pathlib import Path
import cv2
import matplotlib.pyplot as plt

PROJECT_ROOT = Path(__file__).resolve().parent.parent

OUTPUT_DIR = PROJECT_ROOT / "results" / "comparisons"

IMAGE_FILES = [
    "image_01.png",
    "image_02.png",
    "image_03.png",
    "image_04.png",
]

METHODS = {
    "Original": PROJECT_ROOT / "results" / "reference",
    "Degraded": PROJECT_ROOT / "data" / "degraded",
    "Contrast Stretching": PROJECT_ROOT / "results" / "contrast_stretching",
    "Histogram Equalization": PROJECT_ROOT / "results" / "histogram_equalization",
    "Bilateral Filter": PROJECT_ROOT / "results" / "bilateral_filter",
}


def main():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    for filename in IMAGE_FILES:
        fig, axes = plt.subplots(
            1, 5, figsize=(18, 5),
            constrained_layout=True
        )

        for ax, (method, folder) in zip(axes, METHODS.items()):

            image = cv2.imread(str(folder / filename))

            if image is None:
                plt.close(fig)
                raise FileNotFoundError(folder / filename)

            # Convert OpenCV BGR to RGB for display
            image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

            ax.imshow(image_rgb)
            ax.set_title(method, fontsize=11)
            ax.axis("off")

        fig.suptitle(filename, fontsize=15)

        output_path = OUTPUT_DIR / (
            Path(filename).stem + "_comparison.png"
        )

        fig.savefig(output_path, dpi=200)
        plt.close(fig)

        print(f"Saved: {output_path}")

    print("\nAll visual comparisons completed!")


if __name__ == "__main__":
    main()