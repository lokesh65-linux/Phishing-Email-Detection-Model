import re
import pandas as pd

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, confusion_matrix

import seaborn as sns
import matplotlib.pyplot as plt


# Load dataset
data = pd.read_csv("emails.csv")


# Features and labels
X = data["text"]
y = data["label"]


# Convert text into numerical format
vectorizer = CountVectorizer()
X_vectorized = vectorizer.fit_transform(X)


# Split dataset into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X_vectorized,
    y,
    test_size=0.3,
    random_state=42
)


# Train model
model = MultinomialNB()
model.fit(X_train, y_train)


# Predict on test data
y_pred = model.predict(X_test)


# Accuracy
accuracy = accuracy_score(y_test, y_pred)

print(f"\nModel Accuracy: {accuracy * 100:.2f}%")


# Confusion Matrix
cm = confusion_matrix(
    y_test,
    y_pred,
    labels=["phishing", "safe"]
)

print("\nConfusion Matrix:")
print(cm)


# Plot Confusion Matrix
sns.heatmap(
    cm,
    annot=True,
    fmt="d",
    cmap="Blues",
    xticklabels=["Phishing", "Safe"],
    yticklabels=["Phishing", "Safe"]
)

plt.xlabel("Predicted")
plt.ylabel("Actual")
plt.title("Phishing Email Detection Confusion Matrix")

plt.show()


# Suspicious phishing keywords
phishing_keywords = [
    "click",
    "verify",
    "password",
    "bank",
    "urgent",
    "reward",
    "free",
    "account",
    "login",
    "otp"
]


# User input
user_email = input("\nEnter an email message to check: ")


# Convert email to lowercase
email_lower = user_email.lower()


# Detect suspicious keywords
found_keywords = []

for word in phishing_keywords:
    if word in email_lower:
        found_keywords.append(word)


# Detect URLs
urls = re.findall(r'https?://\S+|www\.\S+', user_email)

if urls:

    print("\nURLs Detected:")

    for url in urls:
        print("-", url)

else:
    print("\nNo URLs detected.")


# Convert user email into vector
email_vector = vectorizer.transform([user_email])


# Predict phishing or safe
prediction = model.predict(email_vector)

# Prediction probabilities
probabilities = model.predict_proba(email_vector)

# Get highest confidence
confidence = max(probabilities[0]) * 100

print(f"\nPrediction: {prediction[0]}")
print(f"Confidence Score: {confidence:.2f}%")


# Display suspicious keywords
if found_keywords:

    print("\nSuspicious Keywords Detected:")

    for keyword in found_keywords:
        print("-", keyword)

else:
    print("\nNo suspicious keywords detected.")