# Image & Handwritten Character Recognition System

A Python-based machine learning project that performs **Image and Handwritten Digit/Character Recognition** using standard pre-trained classifiers, Pillow image processing, and Matplotlib visual analytics.

---

## 📌 Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [Machine Learning Architecture](#machine-learning-architecture)
- [Image Preprocessing Pipeline](#image-preprocessing-pipeline)
- [Project Directory Structure](#project-directory-structure)
- [Prerequisites & Installation](#prerequisites--installation)
- [Usage Instructions](#usage-instructions)
- [Sample Outputs & Results](#sample-outputs--results)
- [License](#license)

---

## 🌟 Overview

The primary goal of this project is to build an accessible, accurate, and self-contained **Image Recognition System** in Python. The system takes image inputs (PNG/JPG), automatically converts and rescales them into numerical feature matrices, feeds them through an **Ensemble Machine Learning Classifier**, and outputs predicted digit/character labels along with prediction confidence scores and visual analysis plots.

---

## ✨ Key Features

- **Pre-trained Machine Learning Model**: Uses a high-performing Soft-Voting Ensemble model combining:
  1. **Multi-Layer Perceptron (MLP)** Neural Network.
  2. **Calibrated Support Vector Classifier (SVC)**.
  3. **Random Forest Classifier**.
- **Automated Image Preprocessing**:
  - Automatic grayscale conversion & background inversion (handling both dark-on-light and light-on-dark images).
  - Dynamic bounding-box detection & square padding.
  - Lanczos resampling to $8 \times 8$ feature matrix format.
  - Intensity normalization ($0-16$ scale matching ML benchmark datasets).
- **Clear Terminal & Visual Output**:
  - Console ASCII matrix preview of the preprocessed image.
  - Predicted class label and confidence percentage.
  - Side-by-side plot saved to `output/prediction_results.png` showing original image, feature grid, and probability distribution bar chart.
- **Out-of-the-Box Executable**: Includes a sample generator (`generate_samples.py`) to create test input images instantly.

---

## 🧠 Machine Learning Architecture

The recognition model is trained on standard optical handwritten character datasets (1,797 samples across 10 digit classes `0-9`). 

```
┌─────────────────┐       ┌───────────────────────┐       ┌──────────────────────┐
│  Input Image    │ ───►  │ Image Preprocessing   │ ───►  │ 64-Element Feature   │
│  (PNG / JPG)    │       │ (Crop, Resize, Scale) │       │ Vector (8x8 Grid)    │
└─────────────────┘       └───────────────────────┘       └──────────┬───────────┘
                                                                     │
                                                                     ▼
                                                          ┌──────────────────────┐
                                                          │ Soft Voting Ensemble │
                                                          │  • MLP Neural Net    │
                                                          │  • Calibrated SVM    │
                                                          │  • Random Forest     │
                                                          └──────────┬───────────┘
                                                                     │
                                                                     ▼
                                                          ┌──────────────────────┐
                                                          │ Predicted Label &    │
                                                          │ Confidence Score     │
                                                          └──────────────────────┘
```

- **Test Accuracy**: `98.61%`
- **Model Persistence**: Trained model weights are saved to `models/digit_recognizer_model.joblib` for instant loading without retraining.

---

## 🔄 Image Preprocessing Pipeline

1. **Grayscale Conversion**: Converts RGB inputs to 8-bit grayscale (`L` mode).
2. **Background Auto-Inversion**: Automatically detects light backgrounds and inverts pixel values so character strokes represent high intensity values ($> 0$).
3. **Bounding-Box Center Crop**: Crops surrounding white space and adds 15% proportional padding around the digit.
4. **Resampling**: Downsamples image to $8 \times 8$ pixels using Lanczos interpolation.
5. **Scaling**: Scales array values to range $0-16.0$ matching standard benchmark inputs.

---

## 📁 Project Directory Structure

```text
project 4/
│
├── main.py                   # Main application script & CLI entry point
├── recognizer.py             # Core ImageRecognizer model & preprocessing class
├── generate_samples.py       # Helper script to create sample test digit images
├── requirements.txt          # Required Python dependencies
├── README.md                 # Project documentation
│
├── sample_inputs/            # Directory containing test input PNG images
│   ├── sample_digit_0.png
│   ├── sample_digit_3.png
│   ├── sample_digit_5.png
│   ├── sample_digit_7.png
│   └── sample_digit_8.png
│
├── models/                   # Saved machine learning model weights
│   └── digit_recognizer_model.joblib
│
└── output/                   # Directory where output visualization plots are saved
    └── prediction_results.png
```

---

## ⚙️ Prerequisites & Installation

### Requirements
- **Python 3.8+**
- Standard Python libraries (`scikit-learn`, `numpy`, `pillow`, `matplotlib`, `joblib`)

### Installation Steps

1. **Clone or Download Project Repository** to your local machine.
2. **Install Python Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

---

## 🚀 Usage Instructions

### 1. Run Standard Recognition Pipeline (Default Samples)
Processes all sample images in `sample_inputs/` and generates the output plot:
```bash
python main.py
```

### 2. Perform Recognition on a Custom Image
Pass any image file path using the `--image` flag:
```bash
python main.py --image path/to/your_image.png
```

### 3. Force Retrain the Model
To retrain the ensemble model from scratch:
```bash
python main.py --retrain
```

### 4. Regenerate Sample Images
To create fresh sample test images:
```bash
python generate_samples.py
```

---

## 📊 Sample Outputs & Results

### Console Terminal Output Example

```text
=================================================================
       IMAGE & HANDWRITTEN DIGIT RECOGNITION SYSTEM
=================================================================
[+] Loading existing pre-trained model from 'models\digit_recognizer_model.joblib'...
[OK] Model loaded successfully! (Saved Test Accuracy: 98.61%)

[+] Running recognition on 5 image(s)...

-------------------------------------------------------
Sample #1: sample_digit_0.png
-------------------------------------------------------
    8x8 Processed Pixel Feature Matrix:
    +----------------+
    |      ....      |
    |    ::####::    |
    |    ##..  ##..  |
    |  ..##    ##..  |
    |  ..##    ##..  |
    |    ##..  ##..  |
    |    ::######    |
    |      ::::      |
    +----------------+
    >> Predicted Label : 0
    >> Confidence Score: 80.96%
    >> Status           : SUCCESS

-------------------------------------------------------
Sample #4: sample_digit_7.png
-------------------------------------------------------
    8x8 Processed Pixel Feature Matrix:
    +----------------+
    |    ........    |
    |  ..########..  |
    |        ::::    |
    |      ..##      |
    |      ##::      |
    |      ##..      |
    |    ..##        |
    |    ....        |
    +----------------+
    >> Predicted Label : 7
    >> Confidence Score: 66.19%
    >> Status           : SUCCESS
```

### Graphical Output (`output/prediction_results.png`)

The system generates a side-by-side visual analysis image saved in `output/prediction_results.png` displaying:
1. **Original Input Image**.
2. **Preprocessed 8x8 Pixel Grid**.
3. **Class Probability Bar Chart** with the top prediction highlighted in green.

---

## 📜 License

This project is created for educational and internship demonstration purposes.
