import os

LINE = "Out of office today: my resolution was to answer email slower, and I'm already crushing it."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
