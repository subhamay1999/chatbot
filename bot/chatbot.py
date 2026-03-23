import json
import random
import nltk
from nltk.stem import WordNetLemmatizer
import os

# Download required NLTK data if not available
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)

try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet', quiet=True)

lemmatizer = WordNetLemmatizer()

# Use absolute path for intents.json
intents_path = os.path.join(os.path.dirname(__file__), "intents.json")
try:
    with open(intents_path, 'r', encoding='utf-8') as file:
        data = json.load(file)
except FileNotFoundError:
    print(f"Error: intents.json not found at {intents_path}")
    data = {"intents": []}
except json.JSONDecodeError:
    print(f"Error: intents.json is not valid JSON")
    data = {"intents": []}

def preprocess(sentence):
    try:
        words = nltk.word_tokenize(sentence.lower())
        return [lemmatizer.lemmatize(w) for w in words if w.isalnum()]
    except Exception as e:
        print(f"Error preprocessing: {e}")
        return []

def get_response(message):
    if not message or not message.strip():
        return "Please say something!"
    
    try:
        words = preprocess(message)

        for intent in data["intents"]:
            for pattern in intent["patterns"]:
                pattern_words = preprocess(pattern)
                if any(word in words for word in pattern_words):
                    return random.choice(intent["responses"])

        return "I don't understand. Can you rephrase that?"
    except Exception as e:
        print(f"Error getting response: {e}")
        return "Sorry, something went wrong."