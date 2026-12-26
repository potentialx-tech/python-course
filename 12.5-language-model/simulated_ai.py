"""Simulated AI client: practice with no account and no cost.

It mimics the shape of the anthropic library. To use the real model:
pip install anthropic, store your key in ANTHROPIC_API_KEY
and change the import to: from anthropic import Anthropic
"""
from types import SimpleNamespace


class _Messages:
    def create(self, model, max_tokens, messages, system=None):
        last = messages[-1]["content"].lower()
        everything = " ".join(m["content"].lower() for m in messages)
        if "indexerror" in last:
            text = ("You asked for a position that doesn't exist, "
                    "like items[5] in a list of three.")
        elif "avoid" in last and "indexerror" in everything:
            text = ("Check that the index is less than len(items), "
                    "or loop over the list with a for.")
        elif "avoid" in last:
            text = "Avoid what? I don't know what we're talking about."
        else:
            text = "(Simulated answer: with the real API, I'd answer here.)"
        blocks = [SimpleNamespace(type="thinking", thinking=""),
                  SimpleNamespace(type="text", text=text)]
        return SimpleNamespace(content=blocks, stop_reason="end_turn")


class Anthropic:
    def __init__(self, api_key=None):
        self.messages = _Messages()
