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

A Gradio chat app where Claude answers weather questions using a `get_weather` tool
backed by the Open-Meteo API.

Run locally: `pip install gradio anthropic requests && python app.py`
(requires `ANTHROPIC_API_KEY` in your environment).
