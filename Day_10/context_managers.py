# Day 10 - Context Managers (with open)

import os

BASE_DIR = os.path.dirname(__file__)
LOG_FILE = os.path.join(BASE_DIR, "txn_log.txt")

# `with` automatically closes the file even if an error occurs inside
with open(LOG_FILE, "w", encoding="utf-8") as f:
    f.write("2026-11-24 | Swiggy | 450\n")
    f.write("2026-11-25 | Uber | 230\n")

print("File closed automatically?", f.closed)

# Reading line by line cleanly
with open(LOG_FILE, "r", encoding="utf-8") as f:
    for line_no, line in enumerate(f, start=1):
        print(f"Line {line_no}: {line.strip()}")
