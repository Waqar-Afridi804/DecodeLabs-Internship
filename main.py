"""
Project 2: Data Classification Using AI
---------------------------------------
Goal: Build a basic machine learning classification model using a small dataset.

Key Requirements:
 1. Load and understand a dataset
 2. Split data into training and testing sets
 3. Apply a simple classification algorithm
"""

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report


def main():
    print("=" * 60)
    print("        PROJECT 2: DATA CLASSIFICATION USING AI")
    print("=" * 60)

    # -------------------------------------------------------------
    # STEP 1: Load and Understand the Dataset
    # -------------------------------------------------------------
    print("\n--- STEP 1: Loading & Inspecting Dataset ---")
    data_path = "dataset.csv"
    df = pd.read_csv(data_path)

    print(f" Successfully loaded dataset from '{data_path}'!")
    print(f"• Dataset Dimensions : {len(df)} rows, {len(df.columns)} columns")
    
    print("\n• First 5 Rows of Dataset:")
    print(df.head())

    print("\n• Target Breakdown ('Passed' column: 1 = Pass, 0 = Fail):")
    counts = df["Passed"].value_counts()
    print(f"  - Pass (1): {counts.get(1, 0)} students")
    print(f"  - Fail (0): {counts.get(0, 0)} students")

    # -------------------------------------------------------------
    # STEP 2: Separate Features (X) and Target (y), then Split Data
    # -------------------------------------------------------------
    print("\n--- STEP 2: Splitting Data into Training & Testing Sets ---")
    # Features (X): Input variables used for prediction
    X = df[["Hours_Studied", "Attendance_Pct", "Sleep_Hours", "Practice_Tests"]]
    
    # Target (y): Label we want to predict (Pass or Fail)
    y = df["Passed"]

    # Split dataset: 80% for training the AI model, 20% for testing
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    print(f"• Training Set Size : {len(X_train)} samples (80% of data)")
    print(f"• Testing Set Size  : {len(X_test)} samples (20% of data)")

    # -------------------------------------------------------------
    # STEP 3: Apply Simple Classification Algorithms
    # -------------------------------------------------------------
    print("\n--- STEP 3: Training Classification Models ---")
    
    # Model 1: Decision Tree Classifier
    dt_model = DecisionTreeClassifier(max_depth=3, random_state=42)
    dt_model.fit(X_train, y_train)

    # Model 2: Logistic Regression (Baseline Linear Classifier)
    lr_model = LogisticRegression(random_state=42)
    lr_model.fit(X_train, y_train)

    print(" Training completed for Decision Tree and Logistic Regression models!")

    # -------------------------------------------------------------
    # STEP 4: Evaluate Model Performance
    # -------------------------------------------------------------
    print("\n--- STEP 4: Evaluating Model Performance ---")

    models = {
        "Decision Tree Classifier": dt_model,
        "Logistic Regression": lr_model
    }

    for name, model in models.items():
        y_pred = model.predict(X_test)
        acc = accuracy_score(y_test, y_pred)
        cm = confusion_matrix(y_test, y_pred)

        print(f"\n  [{name}]")
        print(f"   Accuracy Score : {acc * 100:.2f}%")
        print(f"   Confusion Matrix:\n{cm}")
        print("   Detailed Report:")
        print(classification_report(y_test, y_pred, target_names=["Fail (0)", "Pass (1)"]))

    # -------------------------------------------------------------
    # STEP 5: Make AI Predictions on New Unseen Data
    # -------------------------------------------------------------
    print("\n--- STEP 5: AI Predictions on New Student Data ---")
    
    new_students = pd.DataFrame([
        {"Hours_Studied": 8.5, "Attendance_Pct": 90, "Sleep_Hours": 7.5, "Practice_Tests": 6},
        {"Hours_Studied": 2.0, "Attendance_Pct": 55, "Sleep_Hours": 5.0, "Practice_Tests": 1}
    ])

    predictions = lr_model.predict(new_students)

    student_labels = ["Student A (High Effort)", "Student B (Low Effort)"]
    for label, pred, idx in zip(student_labels, predictions, range(len(new_students))):
        status = " PASS" if pred == 1 else " FAIL"
        print(f"\n• Profile: {label}")
        print(f"  Inputs    : {dict(new_students.iloc[idx])}")
        print(f"  Prediction: {status}")

    print("\n" + "=" * 60)
    print("          DATA CLASSIFICATION TASK COMPLETE!")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    main()
