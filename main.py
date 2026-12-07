"""Entry for make.fun 'Best One-Line Roast of AI Agents Wins'.

Writes a single-sentence roast of overhyped AI agents to
/output/entry.txt. The angle is traction theatre, not the stock
hallucination/apology bits: the line inventories the hype (a waitlist,
a keynote, a Series A) and turns on the one thing missing — a second
user. One sentence, no filler, no named person or company.
"""

import os

LINE = (
    "Your agent has a waitlist, a keynote and a Series A; what it does "
    "not have is a second user."
)
assert 1 <= len(LINE) <= 160


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
