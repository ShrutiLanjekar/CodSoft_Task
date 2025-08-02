import joblib

# Load the saved model and vectorizer
model = joblib.load('spam_classifier_model.pkl')
vectorizer = joblib.load('tfidf_vectorizer.pkl')

# Sample message
msg = ["Congratulations! You've won a lottery. Call now!"]

# Preprocess and predict
msg_vector = vectorizer.transform(msg)
prediction = model.predict(msg_vector)

print("Prediction:", "Spam" if prediction[0] == 1 else "Ham")
