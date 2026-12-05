# 💜 CardioCheck — Heart Disease Risk Screening Assistant

An AI-powered heart disease risk screening application built using Machine Learning and Streamlit. CardioCheck analyzes patient medical attributes and predicts potential heart disease risk using trained classification models.

The project provides an interactive lavender-themed dashboard where users can enter medical information, view screening predictions, explore probability estimates, and compare machine learning model performance.

## ✨ Features

- **Heart Disease Risk Prediction:** Predicts low-risk or high-risk patterns using a trained Random Forest model.
- **13 Medical Input Features:** Accepts patient information such as age, blood pressure, cholesterol, chest pain type, and maximum heart rate.
- **Prediction Probability:** Displays the model's estimated probability for the positive class.
- **Interactive Dashboard:** Modern, responsive interface with a lavender and purple theme.
- **Model Analytics:** Displays accuracy, precision, recall, and F1-score.
- **Model Comparison:** Compares Logistic Regression, Decision Tree, and Random Forest.
- **Data Visualization:** Provides graphical comparisons of model performance.

## 🧠 Machine Learning Models

Three classification algorithms were trained and evaluated:

1. Logistic Regression
2. Decision Tree Classifier
3. Random Forest Classifier

The models were evaluated using 5-fold cross-validation and test-set performance metrics.

**Selected Model:** Random Forest Classifier

### Model Performance

| Model | Accuracy | Precision | Recall | F1-Score |
|---|---:|---:|---:|---:|
| Random Forest | 88.52% | 81.82% | 96.43% | 88.52% |
| Logistic Regression | 86.89% | 81.25% | 92.86% | 86.67% |
| Decision Tree | 72.13% | 65.71% | 82.14% | 73.02% |

Random Forest was selected based on its overall performance, particularly its F1-score, accuracy, and recall.

## 📊 Dataset

This project uses the **Cleveland Heart Disease Dataset** from the UCI Machine Learning Repository.

- Total records: 303
- Input features: 13
- Target variable: Heart disease presence
- Original target values: 0–4
- Binary classification: 0 represents absence of disease; 1 represents disease presence (original target values 1–4).

The dataset is included in the project's `data` folder.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit
- Joblib

## 📁 Project Structure

```text
CardioCheck/
│
├── data/
│   └── processed.cleveland.data
│
├── models/
│   ├── logistic_regression.joblib
│   ├── decision_tree.joblib
│   ├── random_forest.joblib
│   ├── best_model.joblib
│   ├── model_comparison.csv
│   └── evaluation_results.csv
│
├── plots/
│   ├── class_balance.png
│   ├── correlation_heatmap.png
│   └── confusion matrix plots
│
├── preprocessing.py
├── train.py
├── evaluate.py
├── best_model.py
├── app.py
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Folder

```bash
cd CardioCheck
```

### 3. Create a Virtual Environment

**Windows:**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

### 4. Install Required Libraries

```bash
py -m pip install pandas numpy scikit-learn matplotlib seaborn streamlit joblib
```

### 5. Run the Application

```bash
py -m streamlit run app.py
```

The application will open in your default browser.

## 🚀 How to Use

1. Launch the CardioCheck application.
2. Open the Dashboard.
3. Navigate to **Risk Assessment**.
4. Enter the patient's 13 medical attributes.
5. Click **Generate Risk Assessment**.
6. View the predicted risk category and estimated probability.
7. Open **Model Analytics** to explore model performance and comparisons.

## 🔬 Project Workflow

1. Dataset loading and inspection.
2. Data cleaning and missing-value handling.
3. Binary target conversion.
4. Feature preprocessing and scaling.
5. Training three classification models.
6. Five-fold cross-validation.
7. Model evaluation using classification metrics.
8. Selecting the best-performing model.
9. Developing an interactive Streamlit application.

## 🔮 Future Improvements

- Integration with additional medical datasets.
- Explainable AI using SHAP or LIME.
- Improved feature interpretation.
- Patient history and screening record management.
- Enhanced model optimization and validation.
- Deployment as a publicly accessible web application.

## ⚠️ Disclaimer

CardioCheck is an educational machine learning project developed for academic and research purposes.

Its predictions are not medical diagnoses and should not be used as a substitute for professional medical advice, diagnosis, or treatment. Always consult a qualified healthcare professional for medical concerns.

## 👩‍💻 Author

**Hiba Amir**

BS Artificial Intelligence Student

Machine Learning Project — CardioCheck

---

💜 *Making heart health screening more interactive through Artificial Intelligence.*
