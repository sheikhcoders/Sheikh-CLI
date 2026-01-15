# src/sheikh/openrouter.py
import httpx
import os

API_KEY = os.environ.get("OPENROUTER_API_KEY")
API_URL = "https://openrouter.ai/api/v1/chat/completions"

def get_response(prompt: str) -> str:
    """
    Sends a prompt to the OpenRouter API and returns the response.
    """
    if not API_KEY:
        return "Error: OPENROUTER_API_KEY environment variable not set."
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }
    data = {
        "model": "mistralai/mistral-7b-instruct:free",
        "messages": [
            {"role": "user", "content": prompt},
        ],
    }
    try:
        with httpx.Client() as client:
            response = client.post(API_URL, headers=headers, json=data)
            response.raise_for_status()
            return response.json()["choices"][0]["message"]["content"]
    except httpx.HTTPStatusError as e:
        return f"Error: {e.response.status_code} - {e.response.text}"
    except Exception as e:
        return f"An unexpected error occurred: {e}"
