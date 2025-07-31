# 💳 Credit Card Fraud Detection

This project is part of my internship at **CodSoft**. The goal is to build a machine learning model that detects fraudulent credit card transactions using real-world data.

---

##  Problem Statement

Credit card fraud is a major financial threat to banks and consumers. Identifying suspicious transactions in real-time is a critical task. This project aims to detect whether a transaction is fraudulent using machine learning techniques.

---

##  Dataset

The dataset used is split into two files:

- `fraudTrain.csv` – Training data (129,667 records)
- `fraudTest.csv` – Testing data (55,243 records)

Each transaction includes features like transaction amount, customer job, gender, category, and location.

The target variable is:

- `is_fraud`: 
  - `0` → Not Fraudulent  
  - `1` → Fraudulent

---

##  Technologies Used

- **Python**
- **Pandas**, **NumPy**
- **Scikit-learn**
- **Matplotlib**, **Seaborn**
- **Jupyter Notebook**

---

##  Machine Learning Model

The following steps were followed:

1. **Data Cleaning**  
   Removed irrelevant features like `cc_num`, `trans_num`, `street`, etc.

2. **Feature Encoding**  
   Used `LabelEncoder` for categorical features such as gender, job, state, and transaction category.

3. **Model Used**  
   - `RandomForestClassifier` – Chosen for its robustness on imbalanced datasets.

4. **Model Evaluation**  
   - Accuracy Score  
   - Confusion Matrix  
   - Classification Report (Precision, Recall, F1-score)

---

##  Results

- **Accuracy**: ~99.9%
- Fraud cases are very few in number (highly imbalanced), so precision and recall for fraud detection are key.
- Feature importance was also plotted to understand which features influence predictions the most.

---


