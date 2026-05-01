import random

try:
    with open("lines.txt", "r", encoding="utf-8") as f:
        lines = f.readlines()
    if lines:
        print(random.choice(lines).rstrip())
except FileNotFoundError:
    pass