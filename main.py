"""The Painfully Honest Out-of-Office — entry for make.fun.

Writes one out-of-office auto-reply to /output/entry.txt.
"""
import os

# The reply: painfully honest about being away — the inbox is a crime scene and even the enthusiasm took annual leave — but still polite, with a return date.
TEXT = "I'm away and honestly relieved — my inbox is a crime scene and my enthusiasm is on annual leave too. Back Monday."

def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

def main():
    write_entry()

if __name__ == "__main__":
    main()
