# LangChain Fundamentals – Gemini Integration

## Overview
This project is my starting point for learning LangChain and building AI-powered applications using Google's Gemini models.

The goal is to gradually build a **Financial Calculator Assistant** that understands natural-language questions and performs financial calculations.

## Current Progress
- Integrated Google Gemini with LangChain.
- Configured API key using environment variables.
- Used `python-dotenv` to load environment variables.
- Sent prompts to Gemini using `.invoke()`.
- Retrieved and printed model responses.

## Tech Stack
- Python 3.14
- LangChain
- Google Gemini API
- langchain-google-genai
- python-dotenv
- uv

## Project Setup

### 1. Install dependencies
```bash
uv sync
```

### 2. Configure API Key

Create a `.env` file in the project directory:

```env
GOOGLE_API_KEY=your-google-api-key
```

Never commit your `.env` file to GitHub.

### 3. Run the application

```bash
uv run main.py
```

## Example Code

```python
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite"
)

response = llm.invoke("What is the sum of 2 and 3?")
print(response.text)
```
