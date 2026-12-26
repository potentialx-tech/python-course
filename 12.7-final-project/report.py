import textwrap

import pandas as pd
import requests

# With the real API: from anthropic import Anthropic
from simulated_ai import Anthropic

URL = "http://localhost:8000/sales.json"
INSTRUCTIONS = "You are a coffee shop analyst. Write three sentences."
client = Anthropic()


def download_sales():
    response = requests.get(URL, timeout=5)
    response.raise_for_status()
    return response.json()


def summarize(data):
    sales = pd.DataFrame(data["sales"])
    sales["revenue"] = sales["units"] * sales["price"]
    total = sales["revenue"].sum()
    change = (total / data["last_week_total"] - 1) * 100
    by_branch = sales.groupby("branch")["revenue"].sum()
    by_product = sales.groupby("product")["units"].sum()
    return {
        "total": total,
        "change": round(change, 1),
        "best_branch": by_branch.idxmax(),
        "top_product": by_product.idxmax(),
    }


def write_up(summary):
    lines = [f"{key}: {value}" for key, value in summary.items()]
    request = "Summarize the week:\n" + "\n".join(lines)
    response = client.messages.create(
        model="claude-haiku-5-5",
        max_tokens=1000,
        system=INSTRUCTIONS,
        messages=[{"role": "user", "content": request}],
    )
    for block in response.content:
        if block.type == "text":
            return block.text


try:
    data = download_sales()
except requests.ConnectionError:
    print("Couldn't connect to the API. Is the server running?")
else:
    print(f"Downloaded {len(data['sales'])} sales.")
    summary = summarize(data)
    for key, value in summary.items():
        print(f"  {key}: {value}")
    text = write_up(summary)
    print(textwrap.fill(text, 60))
    with open("report.txt", "w", encoding="utf-8") as file:
        file.write(text + "\n")
    print("Saved report.txt")
