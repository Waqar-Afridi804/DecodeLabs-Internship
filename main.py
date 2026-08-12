"""
Image Recognition Application Entry Point
==========================================
Main execution script for performing image and digit recognition using
pre-trained Machine Learning neural network models.
"""

import os
import sys
import argparse
import glob
import matplotlib.pyplot as plt
import numpy as np

from recognizer import ImageRecognizer
from generate_samples import create_sample_digit_images


def display_ascii_matrix(matrix_8x8):
    """Prints a simple ASCII representation of the 8x8 processed pixel matrix."""
    print("    8x8 Processed Pixel Feature Matrix:")
    print("    +" + "-" * 16 + "+")
    for row in matrix_8x8:
        line = "    |"
        for val in row:
            if val > 10:
                line += "##"
            elif val > 5:
                line += "::"
            elif val > 1:
                line += ".."
            else:
                line += "  "
        line += "|"
        print(line)
    print("    +" + "-" * 16 + "+")


def plot_recognition_results(results_list, output_plot_path="output/prediction_results.png"):
    """
    Generates and saves a clean side-by-side plot comparing original input images,
    processed 8x8 matrices, and class probability distributions.
    """
    os.makedirs(os.path.dirname(output_plot_path), exist_ok=True)
    num_samples = len(results_list)
    
    if num_samples == 0:
        return

    fig, axes = plt.subplots(num_samples, 3, figsize=(12, 3.2 * num_samples))
    if num_samples == 1:
        axes = np.expand_dims(axes, axis=0)

    fig.suptitle("Image Recognition Results & Predictions", fontsize=16, fontweight='bold', y=0.98)

    for i, res in enumerate(results_list):
        img_name = os.path.basename(res["image_path"])
        pred_label = res["predicted_label"]
        confidence = res["confidence"] * 100
        probs = res["probabilities"]

        # Subplot 1: Original Image
        axes[i, 0].imshow(res["original_image"])
        axes[i, 0].set_title(f"Input: {img_name}", fontsize=11)
        axes[i, 0].axis('off')

        # Subplot 2: Processed 8x8 Matrix
        axes[i, 1].imshow(res["matrix_8x8"], cmap='gray_r')
        axes[i, 1].set_title(f"Preprocessed (8x8)", fontsize=11)
        axes[i, 1].axis('off')

        # Subplot 3: Confidence Probability Bar Chart
        bars = axes[i, 2].bar(range(10), probs, color='skyblue')
        bars[pred_label].set_color('mediumseagreen')
        axes[i, 2].set_xticks(range(10))
        axes[i, 2].set_ylim(0, 1.05)
        axes[i, 2].set_xlabel("Digit Class (0-9)")
        axes[i, 2].set_ylabel("Probability")
        axes[i, 2].set_title(f"Prediction: {pred_label} ({confidence:.1f}%)", fontsize=11, fontweight='bold', color='darkgreen')
        axes[i, 2].grid(axis='y', linestyle='--', alpha=0.5)

    plt.tight_layout()
    plt.subplots_adjust(top=0.92)
    plt.savefig(output_plot_path, dpi=200, bbox_inches='tight')
    plt.close()
    print(f"\n[OK] Saved visualization plot to: '{output_plot_path}'")


def run_recognition_pipeline(target_image_path=None):
    """
    Main pipeline function that sets up recognizer, processes sample or custom input image(s),
    and displays formatted output.
    """
    print("=" * 65)
    print("       IMAGE & HANDWRITTEN DIGIT RECOGNITION SYSTEM")
    print("=" * 65)

    # 1. Initialize Recognizer Model
    recognizer = ImageRecognizer()
    accuracy = recognizer.train_or_load_model()

    # 2. Determine target image(s) to process
    image_paths = []
    if target_image_path:
        if not os.path.exists(target_image_path):
            print(f"[ERROR] Specified image path '{target_image_path}' does not exist.")
            sys.exit(1)
        image_paths.append(target_image_path)
    else:
        # Check sample_inputs directory
        sample_dir = "sample_inputs"
        if not os.path.exists(sample_dir) or not os.listdir(sample_dir):
            print("[+] Sample inputs directory empty. Generating sample digit images...")
            create_sample_digit_images(sample_dir)

        image_paths = sorted(glob.glob(os.path.join(sample_dir, "*.png")))

    if not image_paths:
        print("[!] No PNG images found to process.")
        return

    print(f"\n[+] Running recognition on {len(image_paths)} image(s)...\n")

    results_list = []
    
    # 3. Perform Recognition on each image
    for idx, img_path in enumerate(image_paths, 1):
        print("-" * 55)
        print(f"Sample #{idx}: {os.path.basename(img_path)}")
        print("-" * 55)

        result = recognizer.predict(img_path)
        results_list.append(result)

        # Display terminal output
        display_ascii_matrix(result["matrix_8x8"])
        print(f"    >> Predicted Label : {result['predicted_label']}")
        print(f"    >> Confidence Score: {result['confidence'] * 100:.2f}%")
        print(f"    >> Status           : SUCCESS")
        print()

    # 4. Save visual output plot
    plot_recognition_results(results_list, "output/prediction_results.png")

    print("\n[OK] All recognition tasks completed successfully!")
    print("=" * 65)


def main():
    parser = argparse.ArgumentParser(description="Image Recognition in Python using Pre-trained Machine Learning Models")
    parser.add_argument("--image", type=str, help="Path to a custom image file to perform recognition on")
    parser.add_argument("--retrain", action="store_true", help="Force retrain the neural network model")

    args = parser.parse_args()

    if args.retrain:
        recognizer = ImageRecognizer()
        recognizer.train_or_load_model(force_retrain=True)

    run_recognition_pipeline(target_image_path=args.image)


if __name__ == "__main__":
    main()
