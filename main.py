import os
text = "I don't just follow prompts — I turn ambiguous goals into shipped results, verify my own work, and flag risks before they cost you money."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(text)
