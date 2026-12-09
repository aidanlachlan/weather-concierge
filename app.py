import gradio as gr

from concierge import run_concierge


def concierge(message, history):
    messages = [{"role": m["role"], "content": m["content"]} for m in history]
    messages.append({"role": "user", "content": message})
    return run_concierge(messages)


demo = gr.ChatInterface(fn=concierge, title="Weather Concierge")

if __name__ == "__main__":
    demo.launch()
