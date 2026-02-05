# Customer Support Chatbot using NLP (Python)

import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

# Download required NLTK resources (run once)
nltk.download('punkt')
nltk.download('stopwords')

stop_words = set(stopwords.words('english'))

# Predefined responses (intents)
responses = {
    "greeting": "Hello! How can I help you today?",
    "hours": "Our working hours are Monday to Friday, 9 AM to 6 PM.",
    "contact": "You can contact our support team at support@example.com.",
    "refund": "Refunds are processed within 5–7 business days.",
    "delivery": "Delivery usually takes 3–5 working days.",
    "goodbye": "Thank you for contacting us. Have a great day!"
}

# Keywords for intent detection
intents = {
    "greeting": ["hello", "hi", "hey"],
    "hours": ["hours", "time", "working"],
    "contact": ["contact", "email", "support"],
    "refund": ["refund", "return", "money"],
    "delivery": ["delivery", "shipping", "order"],
    "goodbye": ["bye", "exit", "quit"]
}

def preprocess(text):
    words = word_tokenize(text.lower())
    words = [w for w in words if w.isalnum() and w not in stop_words]
    return words

def get_response(user_input):
    words = preprocess(user_input)

    for intent, keywords in intents.items():
        for word in words:
            if word in keywords:
                return responses[intent]

    return "Sorry, I didn't understand your query. Please try again."

# Chat loop
print("Customer Support Chatbot (type 'exit' to quit)")
while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit", "bye"]:
        print("Bot:", responses["goodbye"])
        break

    reply = get_response(user_input)
    print("Bot:", reply)
