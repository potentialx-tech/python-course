import math
import os
import random
from datetime import date
from pathlib import Path

students = ["Ana", "Luke", "Mia", "Peter", "Sophie", "Diego", "Lucy"]

# datetime: how many days until the tournament
today = date.today()
tournament = date(2026, 12, 12)
days_left = (tournament - today).days
print(f"Today is {today}. {days_left} days until the tournament.")

# math: how many teams of three we need
teams = math.ceil(len(students) / 3)
print(f"Teams of three: {teams}")

# random: shuffle the list and pick a captain
random.shuffle(students)
captain = random.choice(students)
print("Order:", ", ".join(students))
print("Captain:", captain)

# pathlib: save the draw to a file
folder = Path("draws")
folder.mkdir(exist_ok=True)
file = folder / f"draw-{today}.txt"
file.write_text(", ".join(students), encoding="utf-8")
print("Saved to", file)

# os: what's in the folder now
print(os.listdir(folder))
