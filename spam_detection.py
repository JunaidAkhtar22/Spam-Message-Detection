import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix

print("All libraries imported successfully!")
# Load Dataset

data = pd.read_csv(
    "SMSSpamCollection",
    sep="\t",
    names=["label", "message"]
)

print("\nFirst 5 Messages:")
print(data.head())
# Dataset Information

print("\nTotal Messages:", len(data))

print("\nSpam and Ham Messages:")
print(data["label"].value_counts())

print("\nDataset Information:")
print(data.info())
# Data Preprocessing

data["label"] = data["label"].map({
    "ham": 0,
    "spam": 1
})

X = data["message"]
y = data["label"]

print("\nData Preprocessing Completed!")
print("Features and Labels Separated Successfully!")
# Split Dataset into Training and Testing

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("\nTraining and Testing Data Created Successfully!")

print("Training Data:", len(X_train))
print("Testing Data:", len(X_test))
# Text Vectorization

vectorizer = CountVectorizer()

X_train = vectorizer.fit_transform(X_train)

X_test = vectorizer.transform(X_test)

print("\nText Vectorization Completed Successfully!")

print("Training Data Shape:", X_train.shape)
print("Testing Data Shape:", X_test.shape)
# Train Naive Bayes Model

model = MultinomialNB()

model.fit(X_train, y_train)

print("\nNaive Bayes Model Trained Successfully!")
# Model Prediction

y_pred = model.predict(X_test)

# Model Evaluation

accuracy = accuracy_score(y_test, y_pred)

print("\nModel Accuracy:", accuracy * 100, "%")

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))
# Test Your Own Message

while True:
    message = input("\nEnter a message (or type 'exit' to stop): ")

    if message.lower() == "exit":
        print("Program stopped.")
        break

    message_vector = vectorizer.transform([message])

    prediction = model.predict(message_vector)

    if prediction[0] == 1:
        print("Result: SPAM")
    else:
        print("Result: HAM (Normal Message)")
# Save Trained Model and Vectorizer

joblib.dump(model, "spam_model.pkl")

joblib.dump(vectorizer, "vectorizer.pkl")

print("\nModel and Vectorizer Saved Successfully!")        