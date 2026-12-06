import os
SENTENCE = "Checks: green. Logs: clean. Output: none. I call it minimalist computing."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)
