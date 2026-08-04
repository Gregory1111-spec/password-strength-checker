"""
Password Strength Checker
Analyzes a password against common security criteria and reports
its strength along with actionable suggestions.
"""

import re
import string
from getpass import getpass

COMMON_PASSWORDS = {
    "123456", "password", "password123", "123456789", "qwerty",
    "abc123", "welcome", "admin", "letmein", "111111", "000000",
}

SEQUENTIAL_PATTERNS = (
    "0123", "1234", "2345", "3456", "4567", "5678", "6789",
    "abcd", "bcde", "cdef", "defg", "efgh",
)


def has_sequential_chars(password: str) -> bool:
    """Check for simple ascending sequences like '1234' or 'abcd'."""
    lowered = password.lower()
    return any(seq in lowered for seq in SEQUENTIAL_PATTERNS)


def has_repeated_chars(password: str) -> bool:
    """Check for the same character repeated 3+ times in a row (e.g. 'aaa')."""
    return bool(re.search(r"(.)\1{2,}", password))


def score_length(length: int) -> tuple[int, str | None]:
    """Award points for length; longer passwords score higher."""
    if length >= 16:
        return 2, None
    if length >= 12:
        return 1, None
    return 0, "Use at least 12 characters (16+ is even better)."


def check_password_strength(password: str) -> dict:
    """Analyze the password and return its strength details."""
    suggestions = []
    score = 0

    length = len(password)
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(c in string.punctuation for c in password)
    is_common = password.lower() in COMMON_PASSWORDS
    is_sequential = has_sequential_chars(password)
    is_repeated = has_repeated_chars(password)

    # --- Scoring ---
    length_points, length_suggestion = score_length(length)
    score += length_points
    if length_suggestion:
        suggestions.append(length_suggestion)

    if has_upper:
        score += 1
    else:
        suggestions.append("Add uppercase letters (A-Z).")

    if has_lower:
        score += 1
    else:
        suggestions.append("Add lowercase letters (a-z).")

    if has_digit:
        score += 1
    else:
        suggestions.append("Include numbers (0-9).")

    if has_special:
        score += 1
    else:
        suggestions.append("Include special characters (!@#$%^&* etc.).")

    if is_sequential:
        score = max(score - 1, 0)
        suggestions.append("Avoid sequential characters (e.g. '1234', 'abcd').")

    if is_repeated:
        score = max(score - 1, 0)
        suggestions.append("Avoid repeating the same character 3+ times in a row.")

    if is_common:
        score = max(score - 2, 0)
        suggestions.append("Avoid common or easily guessed passwords.")

    strength = classify_strength(score)

    return {
        "length": length,
        "uppercase": has_upper,
        "lowercase": has_lower,
        "digits": has_digit,
        "special": has_special,
        "common": is_common,
        "sequential": is_sequential,
        "repeated": is_repeated,
        "score": score,
        "max_score": 6,
        "strength": strength,
        "suggestions": suggestions,
    }


def classify_strength(score: int) -> str:
    """Map a numeric score (0-6) to a strength label."""
    if score >= 6:
        return "Very Strong 💪"
    if score == 5:
        return "Strong ✅"
    if score == 4:
        return "Medium ⚠️"
    if score >= 2:
        return "Weak ❌"
    return "Very Weak 🚨"


def display_report(result: dict) -> None:
    print("\n" + "=" * 50)
    print("        PASSWORD STRENGTH REPORT")
    print("=" * 50)
    print(f"Length               : {result['length']}")
    print(f"Uppercase Letters    : {'Yes' if result['uppercase'] else 'No'}")
    print(f"Lowercase Letters    : {'Yes' if result['lowercase'] else 'No'}")
    print(f"Numbers              : {'Yes' if result['digits'] else 'No'}")
    print(f"Special Characters   : {'Yes' if result['special'] else 'No'}")
    print(f"Common Password      : {'Yes' if result['common'] else 'No'}")
    print(f"Sequential Pattern   : {'Yes' if result['sequential'] else 'No'}")
    print(f"Repeated Characters  : {'Yes' if result['repeated'] else 'No'}")
    print("-" * 50)
    print(f"Score                : {result['score']}/{result['max_score']}")
    print(f"Strength             : {result['strength']}")
    print("-" * 50)

    if result["suggestions"]:
        print("Suggestions:")
        for item in result["suggestions"]:
            print(f"  • {item}")
    else:
        print("Excellent! Your password meets all recommended criteria.")
    print("=" * 50)


def main() -> None:
    print("=" * 50)
    print("      PASSWORD STRENGTH CHECKER")
    print("=" * 50)

    password = getpass("\nEnter a password to evaluate (input hidden): ")

    if not password:
        print("\nNo password entered. Exiting.")
        return

    result = check_password_strength(password)
    display_report(result)


if __name__ == "__main__":
    main()
