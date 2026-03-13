# Heart Disease Prediction using Machine Learning

## Overview

This project predicts the likelihood of heart disease using machine learning techniques.
A **Random Forest Classifier** was trained on a heart disease dataset to classify whether a patient has heart disease based on medical parameters.

The model achieved approximately **85% accuracy** and is deployed as a **Streamlit web application** for real-time predictions.

---

## Dataset

The project uses a heart disease dataset containing patient medical information such as:

* Age
* Sex
* Chest Pain Type
* Resting Blood Pressure
* Cholesterol Level
* Fasting Blood Sugar
* Resting ECG Results
* Maximum Heart Rate
* Exercise Induced Angina
* ST Depression (Oldpeak)
* Slope of ST Segment
* Number of Major Vessels
* Thalassemia

**Target Variable**

* `0` → No Heart Disease
* `1` → Heart Disease

---

## Machine Learning Workflow

1. Data Loading
2. Data Preprocessing
3. Feature Selection
4. Train-Test Split
5. Model Training using **Random Forest Classifier**
6. Model Evaluation using:

   * Accuracy Score
   * Confusion Matrix
7. Model Deployment using **Streamlit**

---

## Model Performance

| Metric     | Result           |
| ---------- | ---------------- |
| Algorithm  | Random Forest    |
| Accuracy   | ~85%             |
| Evaluation | Confusion Matrix |

---

## Web Application

A **Streamlit web application** allows users to enter patient health parameters and get a prediction about heart disease risk.

### Run the App Locally

Install dependencies:

```bash
pip install streamlit
```

Run the application:

```bash
streamlit run app.py
```

Open the app in your browser:

```
http://localhost:8501
```

---

## Project Structure

```
heart-disease-prediction-ml
│
├── heart.csv                # Dataset
├── heart_project.ipynb      # Model training notebook
├── heart_model.pkl          # Saved trained model
├── app.py                   # Streamlit web application
└── README.md                # Project documentation
```

---

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Streamlit
* Matplotlib / Seaborn

---

## Future Improvements

* Add ROC-AUC evaluation metrics
* Improve accuracy using advanced models (XGBoost, Gradient Boosting)
* Deploy the web application online
* Add feature importance visualization

---

## Author

**Utkarsh**
Machine Learning Enthusiast
