# Split the bill · design

I write this myself, before asking the AI for anything.

## What it does
After a night out with friends, I enter who paid for what and who it's split between.
The program tells me who pays whom, with as few payments as possible.

## Decisions
- Money is stored in cents, as an integer. No floats: 0.1 + 0.2 isn't 0.3.
- An expense: description, who paid, cents, and the list of people it's split between.
- If an expense doesn't split evenly, the leftover cents go out one at a time,
  starting with the first person on the list.
- An expense with no people, or with an amount of zero or less, is an error (ValueError).
- A person's balance: what they paid minus their share. Positive, they're owed. Negative, they owe.
- All the balances always add up to zero.

## Functions
- split_cents(cents, people) -> list[int]
- calculate_balances(expenses) -> dict[str, int]
- settle_up(balances) -> list[tuple[str, str, int]]   # (who pays, to whom, cents)
- format_money(cents) -> str                         # 1234 -> "$12.34", -5334 -> "-$53.34"

## Out of scope (for now)
Saving to a file, multiple currencies, a graphical interface.
