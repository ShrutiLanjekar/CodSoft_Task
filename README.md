# CodSoft Internship Projects

This repository contains projects completed as part of the **CodSoft Internship**.

---

## 🔹 Task 1: Spam SMS Detection

📁 Folder: `Spam SMS Detection`  
- Built a model to classify SMS messages as **spam** or **ham**
- Used TF-IDF vectorization and models like Naive Bayes, Logistic Regression, and LinearSVC  
- Best model: **LinearSVC** with ~97% accuracy  

[Explore Folder](./Spam%20SMS%20Detection)

---

## 🔹 Task 2: Customer Churn Prediction

📁 Folder: `Customer churn prediction`  
- Developed a model to predict whether a customer will **churn**
- Compared Logistic Regression, Random Forest, and Gradient Boosting  
- Best model: **Gradient Boosting** with ~86% accuracy  

[Explore Folder](./Customer%20churn%20prediction)

---

## 🔹 Task 3: Credit Card Fraud Detection

📁 Folder: `Credit Card Fraud Detection`  
- Built a machine learning pipeline to detect **fraudulent transactions**
- Used highly imbalanced datasets: `fraudTrain.csv` and `fraudTest.csv`
- Implemented models like Logistic Regression, Decision Tree, and Random Forest
- Performed:
  - Feature Engineering
  - Data Preprocessing & Balancing
  - Model Training and Evaluation
- Best model: **Random Forest** with high precision and recall on minority class (fraud)

[Explore Folder](./Credit%20Card%20Fraud%20Detection)

---

## 🛠️ Tools Used
- Python, Pandas, Scikit-learn, Joblib, Matplotlib, Seaborn
- Jupyter Notebook, VS Code

---

> These projects were built for learning, model comparison, and deployment practice.

```powershell
Get-ChildItem -Directory
```

> **Note:**  
> The original datasets `fraudTrain.csv` and `fraudTest.csv` are **not included** in this repository due to their large size (over 100 MB each), which exceeds GitHub's file size limits.  
> To run the notebook, please download the datasets from [Kaggle - Credit Card Fraud Detection](https://www.kaggle.com/datasets/kartik2112/fraud-detection) and place them in the `Credit Card Fraud Detection` folder.