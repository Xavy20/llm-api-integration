"""Portfolio tests; no network access required for unit tests."""
import json
import os
from unittest.mock import patch
import pytest
from assignment import (CHAT_MODEL, create_simple_request, create_conversation_request,
                        create_temperature_request, demonstrate_token_limit, make_api_call)

def test_simple():
    request = create_simple_request()
    assert request["model"] == CHAT_MODEL
    assert request["messages"][0]["role"] == "user"
    assert len(request["messages"]) == 1

def test_conversation():
    assert [m["role"] for m in create_conversation_request()["messages"]] == [
        "system", "user", "assistant", "user"]

def test_parameters():
    assert create_temperature_request(True)["temperature"] == 0.9
    assert create_temperature_request(False)["temperature"] == 0.2
    assert demonstrate_token_limit()["max_tokens"] == 50

def test_serialization():
    for request in (create_simple_request(), create_conversation_request(),
                    create_temperature_request(True), demonstrate_token_limit()):
        assert json.loads(json.dumps(request)) == request

@patch("assignment.OpenAI")
def test_response(client):
    client.return_value.chat.completions.create.return_value.choices[0].message.content = "Paris"
    request = create_simple_request()
    assert make_api_call(request) == "Paris"
    client.return_value.chat.completions.create.assert_called_once_with(**request)

@patch("assignment.OpenAI", side_effect=RuntimeError("Unavailable"))
def test_error(client):
    assert make_api_call(create_simple_request()).startswith("Error:")

@pytest.mark.skipif(os.getenv("RUN_LIVE_API_TEST") != "1", reason="Live API test is opt-in")
def test_live():
    result = make_api_call(create_simple_request())
    assert isinstance(result, str) and result and not result.startswith("Error:")
