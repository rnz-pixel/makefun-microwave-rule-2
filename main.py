"""One polite rule for the shared office microwave (make.fun entry)."""

import os

LINE = "Please cover, wipe, and answer the beep: after 3,000 lunches, our microwave would love to retire from soup archaeology."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
