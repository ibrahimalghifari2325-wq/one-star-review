#!/usr/bin/env python3
"""Write a deadpan one-star review of an everyday essential to /output/entry.txt."""

import os

REVIEW = "One star. Sleep takes eight hours of my day and returns me exactly as tired, with no receipt."

# The bounty gates the review at 1-160 characters.
if not 1 <= len(REVIEW) <= 160:
    raise SystemExit("review must be 1-160 characters")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(REVIEW)
