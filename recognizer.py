"""
Image & Digit Recognizer Core Module
====================================
This module provides the ImageRecognizer class which:
1. Trains or loads an ensemble pre-trained machine learning model (MLP Neural Network + Calibrated Support Vector Machine + Random Forest).
2. Preprocesses custom input images (grayscale conversion, bounding-box crop, resize to 8x8, intensity scaling).
3. Performs prediction with confidence probability scores.
"""

import os
import numpy as np
from PIL import Image, ImageOps
import joblib
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
from sklearn.svm import SVC
from sklearn.calibration import CalibratedClassifierCV
from sklearn.ensemble import RandomForestClassifier, VotingClassifier
from sklearn.metrics import accuracy_score


class ImageRecognizer:
    """
    Image Recognizer for Handwritten Digits using an Ensemble Machine Learning Classifier.
    """

    def __init__(self, model_dir: str = "models"):
        self.model_dir = model_dir
        self.model_path = os.path.join(self.model_dir, "digit_recognizer_model.joblib")
        self.model = None
        self.accuracy = 0.0
        
        # Ensure model directory exists
        os.makedirs(self.model_dir, exist_ok=True)

    def train_or_load_model(self, force_retrain: bool = False):
        """
        Loads an existing trained model from disk, or trains a new ensemble model if none exists.
        
        Returns:
            accuracy (float): Test set accuracy of the model.
        """
        if os.path.exists(self.model_path) and not force_retrain:
            print(f"[+] Loading existing pre-trained model from '{self.model_path}'...")
            saved_data = joblib.load(self.model_path)
            self.model = saved_data["model"]
            self.accuracy = saved_data.get("accuracy", 0.986)
            print(f"[OK] Model loaded successfully! (Saved Test Accuracy: {self.accuracy * 100:.2f}%)")
            return self.accuracy

        print("[+] Training Ensemble Model (MLP Neural Net + Support Vector Machine + Random Forest)...")
        digits = load_digits()
        X, y = digits.data, digits.target

        # Split into training (80%) and testing (20%) datasets
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )

        # 1. Multi-Layer Perceptron (Neural Network)
        mlp = MLPClassifier(hidden_layer_sizes=(128, 64), max_iter=500, random_state=42)
        
        # 2. Calibrated Support Vector Classifier (SVM)
        base_svc = SVC(C=10.0, gamma=0.001, random_state=42)
        svc = CalibratedClassifierCV(base_svc)
        
        # 3. Random Forest Classifier
        rf = RandomForestClassifier(n_estimators=100, random_state=42)

        # Ensemble Soft Voting Classifier
        self.model = VotingClassifier(
            estimators=[('mlp', mlp), ('svc', svc), ('rf', rf)],
            voting='soft'
        )
        self.model.fit(X_train, y_train)

        # Evaluate performance
        y_pred = self.model.predict(X_test)
        self.accuracy = accuracy_score(y_test, y_pred)
        print(f"[OK] Training complete! Test Accuracy: {self.accuracy * 100:.2f}%")

        # Save trained model to disk
        joblib.dump({"model": self.model, "accuracy": self.accuracy}, self.model_path)
        print(f"[+] Saved trained model to '{self.model_path}'")
        return self.accuracy

    def preprocess_image(self, image_path: str):
        """
        Preprocesses an input image file to fit the model's required input format (8x8 pixel vector, 0-16 scale).
        
        Args:
            image_path (str): Path to the input image file.
            
        Returns:
            tuple: (processed_feature_vector, 8x8_matrix, PIL_original_image)
        """
        if not os.path.exists(image_path):
            raise FileNotFoundError(f"Image file not found at: '{image_path}'")

        # 1. Open image
        orig_img = Image.open(image_path)
        
        # 2. Convert to Grayscale
        gray_img = orig_img.convert('L')
        img_np = np.array(gray_img)

        # 3. Check if image has light background with dark stroke, and invert if needed
        # In sklearn digits dataset, background is dark (0) and stroke is high intensity (up to 16)
        if np.mean(img_np) > 127:
            gray_img = ImageOps.invert(gray_img)

        # 4. Find bounding box around digit content and crop to center
        bbox = gray_img.getbbox()
        if bbox:
            left, upper, right, lower = bbox
            width, height = right - left, lower - upper
            max_dim = max(width, height)
            
            # Make square box with padding
            pad = int(max_dim * 0.15)
            cx, cy = (left + right) // 2, (upper + lower) // 2
            half_size = max_dim // 2 + pad
            
            crop_box = (
                max(0, cx - half_size),
                max(0, cy - half_size),
                min(gray_img.width, cx + half_size),
                min(gray_img.height, cy + half_size)
            )
            cropped_img = gray_img.crop(crop_box)
        else:
            cropped_img = gray_img

        # 5. Resize to 8x8 pixels using Lanczos resampling
        resized_img = cropped_img.resize((8, 8), Image.Resampling.LANCZOS)

        # 6. Convert to numpy array and scale intensities to 0 - 16 range
        arr = np.array(resized_img, dtype=np.float32)
        
        # Normalize min-max scaling to 0..16 range
        if arr.max() > arr.min():
            arr = (arr - arr.min()) / (arr.max() - arr.min()) * 16.0
        else:
            arr = np.zeros((8, 8), dtype=np.float32)

        # Flatten 8x8 matrix into a 1D vector of 64 features
        feature_vector = arr.reshape(1, -1)
        
        return feature_vector, arr, orig_img

    def predict(self, image_path: str) -> dict:
        """
        Performs recognition on an input image.
        
        Args:
            image_path (str): Path to the target image file.
            
        Returns:
            dict containing predicted_label, confidence, probabilities, matrix_8x8, original_image.
        """
        if self.model is None:
            self.train_or_load_model()

        feature_vector, matrix_8x8, orig_img = self.preprocess_image(image_path)
        
        # Predict class label and probabilities
        pred_label = int(self.model.predict(feature_vector)[0])
        probabilities = self.model.predict_proba(feature_vector)[0]
        confidence = float(probabilities[pred_label])

        return {
            "image_path": image_path,
            "predicted_label": pred_label,
            "confidence": confidence,
            "probabilities": probabilities,
            "matrix_8x8": matrix_8x8,
            "original_image": orig_img
        }


if __name__ == "__main__":
    import glob
    from generate_samples import create_sample_digit_images

    print("=" * 65)
    print("      IMAGE RECOGNIZER MODULE - DIRECT EXECUTION DEMO")
    print("=" * 65)

    rec = ImageRecognizer()
    rec.train_or_load_model()

    samples = sorted(glob.glob("sample_inputs/*.png"))
    if not samples:
        print("[+] Creating sample images...")
        samples = create_sample_digit_images()

    print(f"\n[+] Processing {len(samples)} sample image(s):\n")
    for s_path in samples:
        res = rec.predict(s_path)
        fname = os.path.basename(s_path)
        print(f"  • Image: {fname:<22} -> Predicted Digit: {res['predicted_label']}  (Confidence: {res['confidence']*100:.2f}%)")

    print("\n" + "=" * 65)

