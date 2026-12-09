import json

import anthropic

from weather import get_weather

client = anthropic.Anthropic()

MODEL = "claude-sonnet-4-6"

tools = [
    {
        "name": "get_weather",
        "description": "Get the 7-day forecast (daily max/min temperature in °C and max rain chance in %) for a given location.",
        "input_schema": {
            "type": "object",
            "properties": {
                "location": {
                    "type": "string",
                    "description": "The city to get the weather for e.g. Sydney."
                }
            },
            "required": ["location"],
        }
    }
]


def run_concierge(messages):
    """Run the tool-use loop on a list of {"role", "content"} messages and return the reply text."""
    messages = list(messages)

    response = client.messages.create(model=MODEL, max_tokens=1024, messages=messages, tools=tools)

    while response.stop_reason == "tool_use":
        tool_results = []
        for block in response.content:
            if block.type == "tool_use":
                if block.name == "get_weather":
                    result = get_weather(block.input["location"])

                print("The model wants to access:", block.name)
                print("With input:", block.input)

                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": block.id,
                    "content": json.dumps(result)
                })

        messages.append({"role": "assistant", "content": response.content})
        messages.append({"role": "user", "content": tool_results})

        response = client.messages.create(model=MODEL, max_tokens=1024, messages=messages, tools=tools)

    return response.content[0].text
