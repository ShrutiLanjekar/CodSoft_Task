# 📧 Spam SMS Detection

This project is part of my **Machine Learning Internship at CodSoft**.  
It uses machine learning to classify SMS messages as **spam** or **ham** (not spam) using three different models:  
- Multinomial Naive Bayes  
- Logistic Regression  
- Linear Support Vector Classifier (LinearSVC)

------------------------------------------------------------------------------------------------------

## 📂 Dataset

- Source: `spam.csv`
- Columns used:  
  - `label`: "ham" or "spam"  
  - `message`: The SMS text content

------------------------------------------------------------------------------------------------------

## 🔄 Preprocessing

- Only relevant columns are loaded and renamed.
- Labels are encoded: `ham` = 0, `spam` = 1.
- Text data is vectorized using **TF-IDF**.
- Data is split into training and testing sets (80/20 split).

------------------------------------------------------------------------------------------------------

## 🤖 Models Compared

| Model               | Accuracy | Precision | Recall | F1-Score |
|---------------------|----------|-----------|--------|----------|
| MultinomialNB       | 96.86%   | 1.00      | 0.77   | 0.87     |
| Logistic Regression | 94.43%   | 0.97      | 0.61   | 0.75     |
| LinearSVC           | 97.39%   | 0.97      | 0.83   | 0.90     |



-----------------------------------------------------------------------------------------------------

## 🔍 Key Findings

- **MultinomialNB**:  
  - Fast and efficient for text data.  
  - Provides solid baseline performance.

- **Logistic Regression**:  
  - Handles high-dimensional data well.  
  - Performs well with well-separated classes.

- **LinearSVC**:  
  - Achieved the **highest accuracy** and **balanced metrics**.  
  - Best at identifying spam with fewer false positives.

✅ **Best Model Selected:** `LinearSVC` for its performance balance across all key metrics.

------------------------------------------------------------------------------------------------------

## 🚀 Usage

1. Train the model using the provided notebook: `spam_sms.ipynb`
2. The best-performing model (`LinearSVC`) and TF-IDF vectorizer are saved as `.pkl` files:
    - `spam_classifier_model.pkl`
    - `tfidf_vectorizer.pkl`
3. These files can be used for deployment or making real-time predictions.

------------------------------------------------------------------------------------------------------

