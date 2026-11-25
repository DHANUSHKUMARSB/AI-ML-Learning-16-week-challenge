# Day 10 - File Read, Write, and Append

import os

BASE_DIR = os.path.dirname(__file__)
TXT_FILE = os.path.join(BASE_DIR, "notes_demo.txt")

# 1. Write mode ("w" creates file or overwrites existing content)
lines = [
    "Food - ₹450\n",
    "Travel - ₹250\n",
]
file = open(TXT_FILE, "w", encoding="utf-8")
file.writelines(lines)
file.close()

# 2. Append mode ("a" adds to the end without erasing)
file = open(TXT_FILE, "a", encoding="utf-8")
file.write("Shopping - ₹1200\n")
file.close()

# 3. Read mode ("r")
file = open(TXT_FILE, "r", encoding="utf-8")
content = file.read()
file.close()

print("File contents:\n" + content)
