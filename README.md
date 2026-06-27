# Sentimental Credit — Card Validator in Python

**A Python reimplementation of the C credit card validator — same Luhn algorithm and issuer detection, written with Python's built-in string handling.**

## What It Does

Validates a credit card number using the Luhn checksum and identifies it as Amex, Visa, Mastercard, or Invalid. Same logic as the C version, now in ~30 lines of Python.

## Tech Stack

`Python` · `cs50` library

## Notable Difference from C Version

Python string indexing replaces C's manual digit extraction: `card[0]`, `card[1]` directly access leading digits as characters without modular arithmetic or pointer arithmetic. The Luhn loop reverses the card string (`card[::-1]`) to simplify the alternating-digit logic.

## How to Run

```bash
python credit.py
```

---
*CS50x — Week 6: Python (Sentimental)*
