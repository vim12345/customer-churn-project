# 🚀 Customer Churn Prediction & Retention Analytics System

## 📌 Overview

This project is an end-to-end **Machine Learning system** designed to predict customer churn and provide actionable insights to improve customer retention.

The system identifies customers who are likely to leave and helps businesses take proactive measures to reduce churn.

---

## 🎯 Business Objective

* Reduce customer churn
* Identify high-risk customers
* Improve retention strategies
* Increase customer lifetime value

---

## 🧠 Features

* Data preprocessing and feature engineering
* Handling categorical variables using encoding
* Feature scaling using StandardScaler
* Machine Learning model (Random Forest)
* Model evaluation using Accuracy, Precision, Recall, F1-score
* Streamlit web app for real-time predictions
* Modular project structure (production-ready)

---

## 🏗️ Project Structure

```
customer-churn-project/
│
├── data/
│   └── data.csv
│
├── src/
│   ├── preprocessing.py
│   ├── train.py
│   ├── predict.py
│
├── app.py
├── churn_model.pkl
├── scaler.pkl
├── features.pkl
├── requirements.txt
├── README.md
```

---

## ⚙️ Tech Stack

* Python
* Pandas, NumPy
* Scikit-learn
* Streamlit
* Pickle

---

## 🚀 Installation & Setup

### 1️⃣ Clone the repository

```
git clone https://github.com/your-username/customer-churn-project.git
cd customer-churn-project
```

### 2️⃣ Create virtual environment

```
python -m venv venv
venv\Scripts\activate
```

### 3️⃣ Install dependencies

```
pip install -r requirements.txt
```

---

## 🧠 Model Training

```
cd src
python train.py
```

This will generate:

* churn_model.pkl
* scaler.pkl
* features.pkl

---

## 🌐 Run Web Application

```
cd ..
streamlit run app.py
```

Open in browser:

```
http://localhost:8501
```

---

## 📊 Model Evaluation

The model is evaluated using:

* Accuracy
* Precision
* Recall (important for churn detection)
* F1-score

---

## 🔍 Key Insights

* Customers with **low tenure** are more likely to churn
* **High monthly charges** increase churn probability
* **Contract type** significantly affects retention

---

## 💡 Business Impact

* Helps identify customers at risk of leaving
* Enables targeted retention campaigns
* Reduces revenue loss due to churn
* Supports data-driven decision making

---

## 🧪 Future Improvements

* Add SMOTE for class imbalance handling
* Hyperparameter tuning with GridSearchCV
* Explainable AI using SHAP
* Deploy using FastAPI + Docker
* Add dashboard (Power BI/Tableau)

---

## 👨‍💻 Author

**Vimal Kumar**

---

## ⭐ If you like this project

Give it a ⭐ on GitHub and share!
