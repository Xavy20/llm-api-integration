"""Portfolio adaptation of an LLM API integration exercise."""
import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()
CHAT_MODEL = os.getenv("OPENAI_CHAT_MODEL", "gemini-2.5-flash")

def create_simple_request():
    return {"model": CHAT_MODEL, "messages": [
        {"role": "user", "content": "What is the capital of France?"}]}

def create_conversation_request():
    return {"model": CHAT_MODEL, "messages": [
        {"role": "system", "content": "You are a helpful programming assistant."},
        {"role": "user", "content": "What is a variable?"},
        {"role": "assistant", "content": "A variable is a named storage location in memory that holds a value."},
        {"role": "user", "content": "What are the rules for naming variables?"}]}

def create_temperature_request(creativity_needed):
    return {"model": CHAT_MODEL, "messages": [
        {"role": "user", "content": "Generate a haiku about programming"}],
        "temperature": 0.9 if creativity_needed else 0.2}

def make_api_call(request):
    try:
        client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"),
                        base_url=os.getenv("OPENAI_API_BASE"))
        response = client.chat.completions.create(**request)
        return response.choices[0].message.content
    except Exception as exc:
        return f"Error: {type(exc).__name__}"

def demonstrate_token_limit():
    return {"model": CHAT_MODEL, "messages": [
        {"role": "user", "content": "Explain machine learning in detail"}],
        "max_tokens": 50}

def main():
    for request in (create_simple_request(), create_conversation_request(),
                    create_temperature_request(True), create_temperature_request(False),
                    demonstrate_token_limit()):
        print(json.dumps(request, indent=2))

if __name__ == "__main__":
    main()
