# With the real API: from anthropic import Anthropic
from simulated_ai import Anthropic

client = Anthropic()
MODEL = "claude-haiku-5-5"
INSTRUCTIONS = "You are a Python tutor. Answer in short sentences."


def ask(messages):
    response = client.messages.create(
        model=MODEL,
        max_tokens=1000,
        system=INSTRUCTIONS,
        messages=messages,
    )
    for block in response.content:
        if block.type == "text":
            return block.text


history = []
while True:
    question = input("You: ")
    if question == "quit":
        break
    message = {"role": "user", "content": question}
    history.append(message)
    text = ask(history)
    history.append({"role": "assistant", "content": text})
    print("Tutor:", text)
