"""Simulated AI client for the final project: practice with no account and no cost.

It mimics the shape of the anthropic library. To use the real model:
pip install anthropic, store your key in ANTHROPIC_API_KEY
and change the import to: from anthropic import Anthropic
"""
from types import SimpleNamespace


class _Messages:
    def create(self, model, max_tokens, messages, system=None):
        # Reads the data from the last message ("key: value") and writes from a template
        lines = messages[-1]["content"].splitlines()
        d = dict(x.split(": ", 1) for x in lines if ": " in x)
        text = (f"The week closed with {int(d['total']):,} in revenue, "
                f"{d['change']}% more than the week before. "
                f"{d['best_branch']} was the strongest branch and "
                f"{d['top_product'].lower()} the best-selling product. "
                f"It's worth making sure {d['best_branch']} has enough "
                f"{d['top_product'].lower()} in stock for next week.")
        blocks = [SimpleNamespace(type="thinking", thinking=""),
                  SimpleNamespace(type="text", text=text)]
        return SimpleNamespace(content=blocks, stop_reason="end_turn")


class Anthropic:
    def __init__(self, api_key=None):
        self.messages = _Messages()
