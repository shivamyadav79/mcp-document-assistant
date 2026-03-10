import json
from typing import Any

from openai import OpenAI


class OpenAIChat:
    def __init__(self, model: str, api_key: str):
        self.client = OpenAI(api_key=api_key)
        self.model = model

    def chat(self, messages: list[dict[str, Any]], tools=None):
        params: dict[str, Any] = {
            "model": self.model,
            "messages": messages,
        }

        if tools:
            params["tools"] = tools

        return self.client.chat.completions.create(**params)

    def assistant_message_from_response(
        self, response
    ) -> dict[str, Any]:
        message = response.choices[0].message
        assistant_message: dict[str, Any] = {
            "role": "assistant",
        }

        if message.content:
            assistant_message["content"] = message.content

        if message.tool_calls:
            assistant_message["tool_calls"] = [
                {
                    "id": tool_call.id,
                    "type": "function",
                    "function": {
                        "name": tool_call.function.name,
                        "arguments": tool_call.function.arguments,
                    },
                }
                for tool_call in message.tool_calls
            ]

        return assistant_message

    def text_from_response(self, response) -> str:
        return response.choices[0].message.content or ""

    def tool_calls_from_response(self, response) -> list[dict[str, Any]]:
        message = response.choices[0].message
        if not message.tool_calls:
            return []

        return [
            {
                "id": tool_call.id,
                "name": tool_call.function.name,
                "input": json.loads(tool_call.function.arguments or "{}"),
            }
            for tool_call in message.tool_calls
        ]
