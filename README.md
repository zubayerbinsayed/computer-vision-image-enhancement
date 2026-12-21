# Computer Vision - Homework 1: Image Enhancement

## Objective

This project implements and compares classical image enhancement
methods for images affected by low contrast, non-uniform illumination,
and Gaussian noise.

## Dataset

Four real color photographs are used:

| File | Scene | Photographer |
|---|---|---|
| image_01.jpg | Green leaves | Annie Spratt |
| image_02.jpg | Night city | Zac Ong |
| image_03.jpg | Foggy forest | Inggrid Koe |
| image_04.jpg | Dark room | Omer Gulcu |

All photographs were downloaded from Unsplash.

Sources:
- https://images.unsplash.com/photo-1533038023143-de7a62a9d779
- https://images.unsplash.com/photo-1506606401543-2e73709cebb4
- https://images.unsplash.com/photo-1486707471592-8e7eb7e36f78
- https://images.unsplash.com/photo-1674501679769-a56d5450df58

Image license: https://unsplash.com/license

## Experimental Parameters

- Maximum image dimension: 1600 pixels
- Contrast reduction factor: 0.65
- Gaussian noise mean: 0
- Gaussian noise standard deviation: 5.0
- Base random seed: 42
- Intensity midpoint: 127.5

A deterministic seed equal to 42 plus the image index is used
for each image. Resized originals serve as reference images.

## Methods

1. Baseline: degraded image without additional processing.
2. Linear contrast stretching: 1st and 99th percentile stretching
   applied to the L channel in CIE Lab color space.
3. Histogram equalization: global histogram equalization applied
   to the L channel in CIE Lab color space.
4. Bilateral filtering: diameter 9, sigmaColor 50, sigmaSpace 50.

## Evaluation

PSNR and SSIM are calculated between each processed image and
its corresponding resized reference image.

The results are saved in results/metrics.csv.

## Requirements

- Python 3.10.5
- OpenCV
- NumPy
- Matplotlib
- scikit-image

Exact package versions are listed in requirements.txt.

## Installation

Create and activate a Python virtual environment (recommended).

Install the dependencies:

    python -m pip install -r requirements.txt

## Run the Experiment

From the project root directory, execute:

    python run_all.py

This command generates reference and degraded images, applies
all enhancement methods, creates comparison figures, and
calculates the evaluation metrics.

## Project Structure

    data/
        original/
        degraded/
    src/
        create_degraded.py
        contrast_stretching.py
        histogram_equalization.py
        bilateral_filter.py
        compare_results.py
        evaluate_metrics.py
    results/
        reference/
        contrast_stretching/
        histogram_equalization/
        bilateral_filter/
        comparisons/
        metrics.csv
    report/
    requirements.txt
    run_all.py
    README.md

## Limitations

Bilateral filtering reduces noise but does not restore contrast
directly. Contrast stretching can amplify noise and produce
excessively dark shadows. Histogram equalization may cause
unnatural brightness and visible noise.

The original reference images are available for this synthetic
degradation experiment, but clean reference images may not
be available in real-world applications.