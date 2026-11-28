from getpass import getpass
import string

def check_password(password):
    checks = [
        (len(password) >= 15, "Use at least 15 characters."),
        (any(c.isupper() for c in password), "Add an uppercase letter."),
        (any(c.islower() for c in password), "Add a lowercase letter."),
        (any(c.isdigit() for c in password), "Add a number."),
        (any(c in string.punctuation for c in password), "Add a special character."),
    ]
    score = sum(passed for passed, _ in checks)
    feedback = [tip for passed, tip in checks if not passed]
    if len(password) < 8 or score <= 2:
        strength = "Weak"
    elif score == 5:
        strength = "Strong"
    else:
        strength = "Moderate"
    return strength, score, feedback

def main():
    password = getpass("Enter a password to evaluate: ")
    strength, score, feedback = check_password(password)
    print(f"Strength: {strength} ({score}/5 checks)")
    for tip in feedback:
        print("-", tip)
    print("Use unique passwords and avoid common or predictable patterns.")
    print("This score is a heuristic, not a guarantee of security.")

if __name__ == "__main__":
    main()
