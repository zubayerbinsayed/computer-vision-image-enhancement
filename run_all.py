from pathlib import Path
import subprocess
import sys

PROJECT_ROOT = Path(__file__).resolve().parent

SCRIPTS = [
    "create_degraded.py",
    "contrast_stretching.py",
    "histogram_equalization.py",
    "bilateral_filter.py",
    "compare_results.py",
    "evaluate_metrics.py",
]


def main():
    for script in SCRIPTS:
        print(f"\nRunning: {script}", flush=True)

        subprocess.run(
            [sys.executable, str(PROJECT_ROOT / "src" / script)],
            cwd=PROJECT_ROOT,
            check=True
        )

    print("\nComplete image enhancement pipeline finished successfully!")


if __name__ == "__main__":
    main()