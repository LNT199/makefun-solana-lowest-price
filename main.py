"""One-line Solana lowest-price call for the next 24 hours.

The program builds the prediction from its named parts — the bottom
price, the market trigger, and the reference session — then writes the
finished line to the output file and prints it.
"""

import os

PRICE = "$55.93"
TRIGGER = "pre-FOMC de-risking flushes weak bounce-buyers"
SESSION = "Dec 5's $577M accumulation session"

LINE = (
    f"SOL bottoms at {PRICE}: {TRIGGER} to {SESSION} "
    "— its typical price is the floor."
)

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(OUT_DIR, exist_ok=True)

with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as handle:
    handle.write(LINE + "\n")

print(LINE)
