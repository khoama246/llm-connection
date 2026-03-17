# LLM-Connection

A simple Python project to quickly test connections to multiple LLM providers (OpenAI, Google Gemini, and Claude) from the terminal.

## Description

This project initializes clients for:

- OpenAI
- Google Gemini
- Anthropic Claude

It allows you to input prompts directly from the terminal and receive responses.

---

## Requirements

```
anthropic==0.85.0
google-genai==1.67.0
openai==2.28.0
python-dotenv==1.2.2
```

---

## Setup

### 1. Clone project & create virtual environment

```bash
python -m venv .venv
```

Activate:

```bash
# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

---

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Setup environment variables

Create a `.env` file in the root directory:

```
# LLM API KEYS
OPENAI_API_KEY=your_openai_api_key
GEMINI_API_KEY=your_gemini_api_key
CLAUDE_API_KEY=your_claude_api_key
```

---

## Run

```bash
python main.py
```

Then enter your prompt in the terminal.
