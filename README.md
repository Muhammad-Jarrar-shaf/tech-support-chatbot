# 🤖 Tech Support Chatbot

An AI-powered technical support chatbot built using classical NLP and Machine Learning techniques. The chatbot classifies user intents and provides appropriate support responses through a FastAPI backend.

## 🚀 Features

* Intent classification using TF-IDF Vectorization
* Logistic Regression classifier
* FastAPI REST API
* Interactive Swagger documentation
* Automated API testing with pytest
* Professional project structure
* Model persistence using Joblib

## 🛠️ Tech Stack

* Python 3.12
* FastAPI
* Scikit-learn
* NLTK
* Joblib
* Pytest
* Uvicorn

## 📂 Project Structure

```text
tech-support-chatbot/
├── app/
│   ├── api/
│   ├── chatbot/
│   ├── models/
│   └── main.py
├── data/
├── tests/
├── train.py
├── requirements.txt
└── README.md
```

## ⚙️ Installation

Clone the repository:

```bash
git clone <repository-url>
cd tech-support-chatbot
```

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## 🧠 Training the Model

```bash
python train.py
```

This generates:

* `intent_classifier.pkl`
* `vectorizer.pkl`

## ▶️ Running the API

```bash
uvicorn app.main:app --reload
```

API Documentation:

```
http://127.0.0.1:8000/docs
```

Health Check Endpoint:

```
GET /health
```

Chat Endpoint:

```
POST /chat
```

Example Request:

```json
{
    "message": "I forgot my password"
}
```

Example Response:

```json
{
    "intent": "password_reset",
    "response": "Use the 'Forgot Password' option on the login page."
}
```

## 🧪 Running Tests

```bash
pytest -v
```

## 📚 Learning Outcomes

Through this project, I learned:

* Intent classification techniques
* NLP preprocessing workflows
* Building ML pipelines with Scikit-learn
* API development using FastAPI
* Automated testing practices
* Professional Git workflows

## 🔮 Future Improvements

* Confidence thresholds for predictions
* Database integration
* Frontend chat interface
* Transformer-based intent classification
* Docker containerization

## 👨‍💻 Author

Muhammad Jarrar Shaf

100 Projects in 100 Days Challenge
