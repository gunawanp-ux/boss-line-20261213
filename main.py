import os

ENTRY = "Sir, when you said 'quick sync' at 5:58 p.m. Friday and opened a 47-slide deck, I mentally resigned three times before slide two."

print(ENTRY)
try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
except OSError:
    pass
