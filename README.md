# LLM API Integration with Python

A foundational AI engineering project demonstrating structured chat-completion requests, conversation history, configurable generation parameters, and API response handling.

## Overview
This portfolio adaptation of an academic exercise uses the OpenAI Python client with an environment-configured model and compatible endpoint. It demonstrates single-turn and multi-turn requests, system/user/assistant roles, temperature settings (0.2 and 0.9), and a 50-token output limit.

## Architecture
```mermaid
flowchart LR
 A[Python request builder] --> B[Chat completion client]
 B --> C[Configured LLM endpoint]
 C --> D[Response extraction]
```

## Setup
Python 3.11 recommended.

```bash
python -m venv .venv
pip install -r requirements.txt
```
Activate the virtual environment before installing dependencies. Copy .env.example to .env and configure your own authorized endpoint and credentials. Never commit secrets.

```bash
python assignment.py
python -m pytest test.py -v
```

The demonstration prints request payloads without making network calls. The optional live integration test requires configured credentials and may incur provider charges. Parameter support varies by model.

## Skills demonstrated
Python, JSON serialization, LLM API integration, conversation state representation, environment configuration, exception handling, and unit testing with mocked responses.

## Validation
Offline tests cover request construction, parameter settings, response extraction and error handling. Live endpoint behavior has not been independently verified. This is a learning project, not a production service.

## Academic context
Adapted from completed university coursework; portfolio documentation and test coverage were prepared with AI assistance.
