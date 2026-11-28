# Password Strength Checker

A Python CLI tool for evaluating password composition locally.

## Features
- Checks length (15 characters), uppercase, lowercase, numbers and ASCII punctuation.
- Weak, Moderate and Strong classifications.
- Improvement tips and hidden input using getpass.
- No external dependencies.

## Usage
```bash
git clone https://github.com/Anany-De/Password-Strength-Checker.git
cd Password-Strength-Checker
python3 password_checker.py
```

## Scoring
One point per check. Length below eight or score at most two is Weak. Five points is Strong. Other results are Moderate.

## Limitations
Educational heuristic only. It does not check breached passwords, predictable patterns or reuse. Prefer long, unique, randomly generated passwords. Use fictional passwords for demonstrations.
