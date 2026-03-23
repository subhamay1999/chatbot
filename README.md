# Django + Flask Chatbot

A chatbot application that combines Django frontend with Flask backend, using NLTK for natural language processing.

## Project Structure

```
chatbot/
├── app/                          # Django application
│   ├── manage.py                # Django management script
│   ├── django_app/
│   │   ├── __init__.py
│   │   ├── settings.py          # Django settings
│   │   ├── urls.py              # Main URL routing
│   │   └── wsgi.py              # WSGI configuration
│   └── chatbot_app/
│       ├── __init__.py
│       ├── urls.py              # App URL routing
│       ├── views.py             # View handlers
│       └── templates/
│           └── index.html       # Frontend HTML
│
└── bot/                          # Flask backend API
    ├── __init__.py
    ├── app.py                   # Flask application
    ├── chatbot.py               # Chatbot logic
    └── intents.json             # Intent definitions
```

## Setup Instructions

### 1. Create Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Setup Django Database

From the `app/` directory:

```bash
python manage.py migrate
python manage.py createsuperuser  # Optional
```

### 4. Run Flask Bot API (Terminal 1)

From the `bot/` directory:

```bash
python app.py
```

The Flask API will be running on `http://127.0.0.1:5000`

### 5. Run Django Development Server (Terminal 2)

From the `app/` directory:

```bash
python manage.py runserver
```

The Django app will be running on `http://127.0.0.1:8000`

### 6. Access the Application

Open your browser and go to: `http://127.0.0.1:8000`

## Files Overview

### `app/chatbot_app/templates/index.html`

- Frontend interface with CSRF protection
- Sends messages to Django backend
- Displays bot responses

### `app/chatbot_app/views.py`

- Handles HTTP requests from frontend
- Routes messages to Flask bot API
- Includes error handling and timeouts

### `bot/chatbot.py`

- Natural language processing using NLTK
- Pattern matching against intents
- Response selection logic

### `bot/intents.json`

- Defines conversation intents
- Contains patterns and responses for each intent

## Adding New Intents

Edit `bot/intents.json` to add new conversation patterns:

```json
{
  "tag": "your_tag",
  "patterns": ["pattern1", "pattern2"],
  "responses": ["response1", "response2"]
}
```

## Troubleshooting

1. **ConnectionError**: Make sure Flask bot is running on port 5000
2. **NLTK Data Missing**: The app will automatically download required data on first run
3. **Settings Module Error**: Ensure `DJANGO_SETTINGS_MODULE` is set to `django_app.settings`
4. **CSRF Token Error**: CSRF token is now included in the frontend

## Requirements

- Python 3.8+
- Django 4.2+
- Flask 2.3+
- NLTK 3.8+
