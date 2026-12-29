import os

SENTENCE = "Jake, I locked myself in on purpose: 214 cold nights, and Priya now charges you rent for the porch."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE + "\n")
