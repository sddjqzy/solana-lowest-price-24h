#!/usr/bin/env python3
"""Solana lowest-price prediction entry for make.fun.

Writes one line to /output/entry.txt: a single predicted lowest SOL price
in USD for the next 24 hours, plus a short reason why.

The call: $56.75. SOL was trading near $60 on 2026-12-08, down about 19%
over the previous 7 days and about 31% over the previous month, below all
of its daily moving averages, with the intraday low at $58.58. The next leg
down retests the 2026-12-06 low of $56.49, so the call sits just above that
level: a bold, checkable number anchored to a real support, not a guess.
"""
import os
import re

ENTRY = "$56.75 \u2014 retests the Dec 6 $56.49 low as SOL's 7-day slide extends below today's $58.58 floor."

def main():
    os.makedirs("/output", exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, "entry must be 1-180 characters"
    prices = re.findall(r"\$\d+(?:\.\d+)?", text.partition("\u2014")[0])
    assert len(prices) == 1, "entry must lead with exactly one predicted price"
    print(text)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)

if __name__ == "__main__":
    main()
