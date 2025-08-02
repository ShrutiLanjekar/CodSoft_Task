# Customer Churn Prediction

This project predicts customer churn using machine learning algorithms such as **Logistic Regression**, **Random Forest**, and **Gradient Boosting**. Among these, **Gradient Boosting** achieved the highest accuracy (86%).

## 🎯 Objective

Develop a machine learning model that predicts whether a customer will **churn** (i.e., leave the service) based on historical features like behavior and demographics.

## 🗂️ Dataset

- Source: `Churn_Modelling.csv`
- The dataset contains customer records from a subscription-based business.
- **Target column**: `Exited` (1 = Churned, 0 = Retained)

### 🔑 Key Features Used:
- `CreditScore`
- `Geography`
- `Gender`
- `Age`
- `Tenure`
- `Balance`
- `NumOfProducts`
- `HasCrCard`
- `IsActiveMember`
- `EstimatedSalary`

## 🧹 Data Preprocessing

- Removed irrelevant columns: `RowNumber`, `CustomerId`, `Surname`
- Handled categorical variables using **One-Hot Encoding**
- Applied **StandardScaler** for feature scaling
- Split data into **training (80%)** and **testing (20%)** sets

## 🤖 Models Compared

| Model                        | Accuracy |
|-----------------------------|----------|
| Logistic Regression          | 83%      |
| Random Forest Classifier     | 85%      |
| Gradient Boosting Classifier | **86%** ✅ |

✅ **Best Model**: *Gradient Boosting* was selected as the final model due to its superior accuracy and performance balance.

## 💾 Files in This Project

- `Customer.ipynb` – Jupyter notebook with all the code
- `Churn_Modelling.csv` – Input dataset
- `bestchurnmodel.pkl` – Saved Gradient Boosting model
- `churnmodelfeatures.pkl` – Saved preprocessed features for deployment
- `README.md` – Project documentation

---

## 💼 Internship

This project was completed as part of the **CodSoft Internship** under the Machine Learning tasks module.

---

## ✅ Requirements

Install required libraries using:

```bash
pip install pandas scikit-learn matplotlib seaborn
