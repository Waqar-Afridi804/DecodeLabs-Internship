# Project 2: Data Classification Using AI

A simple, clean, beginner-friendly Machine Learning project that demonstrates **Data Classification** step-by-step in a single Python script.

---

## 📁 Project Structure

```text
project 2/
├── dataset.csv         # Small dataset (Student Performance: Study Hours, Attendance -> Pass/Fail)
├── main.py             # Single Python script containing the entire Machine Learning pipeline
├── requirements.txt    # Required Python libraries (pandas, scikit-learn)
└── README.md           # Documentation & Guide
```

---

## 🎯 Key Requirements Satisfied

1. **Load and Understand Dataset**: Reads `dataset.csv`, inspects shape, columns, and target distribution (`Pass: 1`, `Fail: 0`).
2. **Split Data into Train and Test Sets**: Splits data into **80% Training set** (80 samples) and **20% Testing set** (20 samples).
3. **Apply Classification Algorithm**: Fits supervised learning models (**Decision Tree** and **Logistic Regression**).
4. **Evaluate Model Performance**: Computes Accuracy, Confusion Matrix, and Classification Report.
5. **AI Predictions**: Makes predictions on unseen sample student profiles.

---

## 📊 Dataset Description (`dataset.csv`)

| Column Name | Type | Description |
| :--- | :--- | :--- |
| `Hours_Studied` | Numeric | Daily average study hours |
| `Attendance_Pct` | Numeric | Class attendance percentage |
| `Sleep_Hours` | Numeric | Hours of sleep per night |
| `Practice_Tests` | Numeric | Number of practice tests completed |
| **`Passed`** | Target | **1 = Passed, 0 = Failed** |

---

## 🚀 How to Run the Code

### 1. Install Dependencies
Open your terminal in the project directory and run:
```bash
pip install -r requirements.txt
```

### 2. Run the Main Script
Run the single Python file:
```bash
python main.py
```

Or open `main.py` in VS Code and click the **Run / Play** button at the top right!

---

## 💡 Code Breakdown (`main.py`)

The script is divided into 5 simple steps:

- **STEP 1**: Load `dataset.csv` using Pandas and print dataset summary.
- **STEP 2**: Separate features (`X`) and target (`y`), then split using `train_test_split()`.
- **STEP 3**: Train `DecisionTreeClassifier` and `LogisticRegression` models using `.fit()`.
- **STEP 4**: Predict outcomes using `.predict()` and print accuracy & confusion matrices.
- **STEP 5**: Test model predictions on new student profiles.
