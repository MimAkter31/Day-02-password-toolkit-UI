import re
import secrets
import string


def check_password_strength(password: str) -> dict:
    score = 0
    feedback = []

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Use at least 8 characters (12+ recommended).")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter (A-Z).")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter (a-z).")

    if re.search(r"\d", password):
        score += 1
    else:
        feedback.append("Include at least one number (0-9).")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Include at least one special character (!@#$...).")

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Moderate"
    elif score == 5:
        strength = "Strong"
    else:
        strength = "Very Strong"

    return {
        "strength": strength,
        "score": f"{score}/6",
        "feedback": feedback,
    }


def generate_strong_password(length: int = 16) -> str:
    if length < 8:
        raise ValueError("Password length must be at least 8 characters.")

    alphabet = string.ascii_letters + string.digits + "!@#$%^&*()-_=+"

    while True:
        password = "".join(secrets.choice(alphabet) for _ in range(length))
        if (
            any(c.islower() for c in password)
            and any(c.isupper() for c in password)
            and any(c.isdigit() for c in password)
            and any(c in "!@#$%^&*()-_=+" for c in password)
        ):
            return password


def main():
    while True:
        print("\n=== Password Strength Checker & Generator ===")
        print("1. Check Password Strength")
        print("2. Generate Strong Password")
        print("3. Exit")

        choice = input("\nSelect an option (1/2/3): ").strip()

        if choice == "1":
            pwd = input("Enter password to check: ")
            result = check_password_strength(pwd)
            print(f"\nStrength: {result['strength']} (Score: {result['score']})")
            if result["feedback"]:
                print("Suggestions:")
                for tip in result["feedback"]:
                    print(f" - {tip}")
            else:
                print("Great job! Your password meets all security criteria.")

        elif choice == "2":
            try:
                length_input = input("Enter desired length (default 16): ").strip()
                length = int(length_input) if length_input else 16
                new_pwd = generate_strong_password(length)
                print(f"\nGenerated Password: {new_pwd}")
            except ValueError as e:
                print(f"Error: {e}")

        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("Invalid option. Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
