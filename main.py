import os

# Entry for make.fun: The Funniest One-Line Excuse for Being Late.
# Writes exactly one line — the entry — to /output/entry.txt.
LINE = "Sorry — my cat sat on my keys, then on my phone, then looked so comfortable I had to file for a delay in writing."
# 113 characters — inside the 1-120 gate. No trailing newline.

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
