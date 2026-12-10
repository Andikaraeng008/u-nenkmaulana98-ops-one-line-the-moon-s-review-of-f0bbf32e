import os

TEXT = (
    "I pull their oceans twice a day, and they still blame me "
    "for their moods and haircuts."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as entry:
    entry.write(TEXT)
