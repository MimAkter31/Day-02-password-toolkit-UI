# Day 01: Password Strength Checker & Generator

A lightweight, zero-dependency Python CLI tool to evaluate password security and generate cryptographically strong passwords using Python's `secrets` module.

## Features
- **Strength Evaluation:** Checks length, uppercase/lowercase letters, digits, and special characters.
- **Actionable Feedback:** Provides clear suggestions to improve weak passwords.
- **Secure Generation:** Uses `secrets` (CSPRNG) instead of `random` to generate guaranteed strong passwords.

## How to Run
```bash
git clone [https://github.com/YOUR_USERNAME/day-01-password-toolkit.git](https://github.com/YOUR_USERNAME/day-01-password-toolkit.git)
cd day-01-password-toolkit
python main.py
