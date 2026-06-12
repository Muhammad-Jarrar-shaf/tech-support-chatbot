import json
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report


# Load intents dataset
with open("data/intents.json", "r") as file:
    data = json.load(file)


texts = []
labels = []

# Prepare training data
for intent in data["intents"]:
    tag = intent["tag"]

    for pattern in intent["patterns"]:
        texts.append(pattern)
        labels.append(tag)


print(f"Total training examples: {len(texts)}")


# Convert text into numerical features
vectorizer = TfidfVectorizer()

X = vectorizer.fit_transform(texts)


# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    labels,
    test_size=0.2,
    random_state=42,
    stratify=labels
)


# Train classifier
model = LogisticRegression(max_iter=1000)

model.fit(X_train, y_train)


# Evaluate
predictions = model.predict(X_test)

print("\nClassification Report:\n")
print(classification_report(y_test, predictions))


# Save model artifacts
joblib.dump(model, "app/models/intent_classifier.pkl")

joblib.dump(vectorizer, "app/models/vectorizer.pkl")


print("\nModel saved successfully!")