"""
Craft notes: with a roomier cap, excuse jokes can stack
three escalating failures instead of one. Studying examples,
the rule of three works when each beat changes register:
bureaucracy, crime drama, then a personal grudge. Body
files an extension, keys enter witness protection, and the
bus avoids the narrator like a debtor spotting a creditor.
"""
import os

# Craft note: each beat changes genre, so the stack stays fresh.
ENTRY = "I was on time in my head, but my body filed for an extension, my keys entered witness protection, and the bus drove past like it owed me money and spotted me first."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
