# AI Personal Assistant

A simple **AI Personal Assistant web application** built with **Flask, HTML, CSS, JavaScript, and the Groq API**.

The application currently provides two main features:

- **Ask Anything** — send a question to the AI assistant and receive a response.
- **Summarize** — paste text/email content and get an AI-generated summary.
- **Refresh** — clear the current input and generated answer without reloading the whole page.

The project uses the OpenAI Python SDK with Groq's OpenAI-compatible API endpoint.

## Tech Stack

- Python
- Flask
- HTML5
- CSS3
- JavaScript
- Groq API
- OpenAI Python SDK
- python-dotenv

## Project Structure

```text
16. AI Assistant/
│
├── static/
│   ├── script.js
│   └── style.css
│
├── templates/
│   └── index.html
│
├── .env
├── .gitignore
├── main.py
├── test.py
├── requirements.txt
└── README.md
```

## Current Features

### 1. Ask Anything

Users can enter a question and submit it to the Flask `/ask` endpoint.

The backend sends the question to the Groq API and returns the generated response to the browser using JavaScript.

### 2. Text Summarization

Users can paste email or other text into the summarization section.

The backend sends the content to the Groq API through the `/summarize` endpoint and displays the generated summary.

### 3. Refresh

Each section has its own **Refresh** button.

It clears:

- The current input
- The generated response
- The processing message

without refreshing the complete webpage.

## Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd "16. AI Assistant"
```

### 2. Create a virtual environment (recommended)

Windows:

```powershell
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Create the `.env` file

Create a file named:

```text
.env
```

Add your Groq API key:

```env
Groq_API=your_groq_api_key_here
```

**Never upload `.env` to GitHub.** It is already included in `.gitignore`.

### 5. Run the application

```powershell
python main.py
```

Then open:

```text
http://127.0.0.1:5000/
```

## API Configuration

The project uses Groq's OpenAI-compatible API endpoint:

```python
client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)
```

The model can be configured in the Flask backend.

## Important Security Note

Do not hard-code your API key in Python, JavaScript, HTML, or any file that will be pushed to GitHub.

Use `.env`:

```env
Groq_API=your_api_key
```

and load it through `python-dotenv`.

If an API key is accidentally pushed to a public repository, revoke/rotate it immediately.

## Future Development

The project is planned to be expanded into a more complete AI assistant.

### Image Generation

A future version will include a section for:

- AI image generation
- Image editing
- Image-related AI interactions

### Conversation Database

A database will be added to store conversations.

Planned functionality:

- Store user questions
- Store AI responses
- Retrieve previous conversations
- Search or select previous conversations
- Continue an earlier conversation

### Planned Architecture

```text
User
 │
 ├── Ask Anything
 │
 ├── Summarize
 │
 ├── Image Generation
 │
 └── Image Editing
        │
        ▼
     Flask Backend
        │
        ├── Groq API
        │
        └── Database
              │
              └── Conversation History
```

## Learning Purpose

This project is also intended as a practical project for learning how different components work together:

- Flask routing
- HTML forms
- CSS styling
- JavaScript Fetch API
- Asynchronous requests
- REST-style endpoints
- Environment variables
- API integration
- AI application development
- Future database integration

## License

This project is intended for educational and personal development purposes.
