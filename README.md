---
title: Weather Concierge
emoji: 🌦️
colorFrom: blue
colorTo: indigo
sdk: gradio
sdk_version: 6.31.0
app_file: app.py
pinned: false
---

# Weather Concierge

A chat app where you ask about the weather in any city and Claude answers using live forecast data. Built with [Gradio](https://www.gradio.app/), the Anthropic API and the free [Open-Meteo](https://open-meteo.com/) API.

**[Try the live demo on Hugging Face Spaces](https://huggingface.co/spaces/aidan-lach/weather-concierge)**

![Weather Concierge answering a Seattle forecast question, then handling a made-up city](docs/demo.png)

## What it does

Ask something like *"What's the weather in Seattle this week?"* and the app returns the 7-day forecast (daily high and low in °C, and the chance of rain) along with a short plain-English summary. It keeps the conversation going, so follow-ups like *"which day is best for a picnic?"* work too.

## How it works

The interesting part is the **tool-use loop** in [`concierge.py`](concierge.py). Claude doesn't know today's weather, so it is given a `get_weather` tool and decides for itself when to call it.

1. The user's message and the chat history are sent to Claude, along with the tool definition.
2. If Claude needs data, it replies with a `tool_use` request, for example `get_weather(location="Seattle")`, instead of a final answer.
3. The app runs the real function, [`weather.py`](weather.py). It geocodes the city name with Open-Meteo, then fetches the 7-day forecast.
4. The result is sent back to Claude as a `tool_result`.
5. The loop repeats until Claude stops asking for tools. Its final text, written from the real data, is shown in the chat.

```
User ─► Gradio ChatInterface ─► run_concierge()
                                    │
                         ┌──────────▼──────────┐
                         │  Claude (Messages   │◄─────────────┐
                         │  API + get_weather) │              │ tool_result
                         └──────────┬──────────┘              │
                          stop_reason == "tool_use"?          │
                                    │ yes                     │
                                    ▼                         │
                           weather.get_weather() ─► Open-Meteo┘
                                    │ no
                                    ▼
                              final answer ─► chat
```

## Project structure

| File | Purpose |
| --- | --- |
| `app.py` | The Gradio `ChatInterface`, which is also the Hugging Face Space entrypoint |
| `concierge.py` | The tool definition and the tool-use loop that talks to Claude |
| `weather.py` | Geocoding and forecast lookups against Open-Meteo (no API key needed) |
| `requirements.txt` | Dependencies installed by the Space |

## Run it locally

Requires Python 3 and an [Anthropic API key](https://console.anthropic.com/).

```bash
python3 -m venv venv
source venv/bin/activate
pip install gradio anthropic requests
export ANTHROPIC_API_KEY="your-key-here"
python app.py
```

Then open the local URL Gradio prints (usually http://127.0.0.1:7860).

## Deployment

The app is hosted as a Gradio Space on Hugging Face. A few choices worth noting:

- **Secrets stay server-side.** The Anthropic key is stored as a Space secret and read from the environment. It is never in the repo or sent to the browser.
- **Spend is capped.** The key lives in its own Anthropic workspace with a monthly spend limit, so a public demo can't run up an unexpected bill.
- **Scoped access.** The Hugging Face token used to push is limited to this one Space.

## Limitations and ideas

- Claude handles most bad input before the tool is ever called. In the screenshot above it recognizes "Atlantis" as a mythical city and asks what the user meant. But if a made-up name does reach `get_weather` and the geocoder finds nothing, the code raises an error instead of returning a friendly message. The fix is to return an error object to Claude and let it explain.
- Only the daily forecast is used. Current conditions, hourly data and units other than °C aren't supported yet.
- There is no rate limiting per visitor. Cost is bounded by the workspace spend limit instead.
