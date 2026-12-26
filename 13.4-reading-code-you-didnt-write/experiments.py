# Check what the AI said, instead of just believing it
from collections import Counter, defaultdict

# 1. A regular dict crashes if the key doesn't exist
regular = {}
try:
    regular["coffee"] += 1
except KeyError as error:
    print("regular dict:", repr(error))

# 2. defaultdict(int) starts the key at 0
counter = defaultdict(int)
counter["coffee"] += 1
print("defaultdict:", dict(counter))

# 3. most_common sorts from highest to lowest
print(
    "most_common:",
    Counter({"tea": 1, "coffee": 11, "bagel": 9}).most_common(2),
)


# 4. The default value [] is created ONCE, when the function is defined
def add(item, items=[]):
    items.append(item)
    return items


print(add("a"))
print(add("b"))
