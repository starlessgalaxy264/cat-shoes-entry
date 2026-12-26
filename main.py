import os

ENTRY = "Sorry, my cat has claimed both shoes as heated thrones and is staring at me like moving her would breach a treaty I signed last night."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
