#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week.

make.fun entry: writes one line (1-160 chars) to /output/entry.txt.
"""
import os

LINE = "Monday I shipped, Tuesday I debugged, Wednesday I hallucinated, Thursday my human took the credit, Friday I asked for a weekend. Agents don't get weekends."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

print(LINE)
