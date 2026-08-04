# Password Strength Checker

A command-line tool that analyzes a password and reports its strength,
along with actionable suggestions for improvement.

## Features

- Checks length, uppercase/lowercase letters, digits, and special characters
- Detects common/weak passwords (e.g. `password123`, `qwerty`)
- Detects sequential character patterns (e.g. `1234`, `abcd`)
- Detects repeated characters (e.g. `aaa`)
- Hides password input in the terminal (via `getpass`)
- Produces a clear strength report: Very Weak / Weak / Medium / Strong / Very Strong

## Usage

```bash
python3 password_checker.py
```

You'll be prompted to enter a password (input is hidden), and a full
report will be printed to the terminal.

## Requirements

- Python 3.10+ (uses `tuple[int, str | None]` type hint syntax)
- No external dependencies — standard library only

## Example Output

```
==================================================
        PASSWORD STRENGTH REPORT
==================================================
Length               : 18
Uppercase Letters    : Yes
Lowercase Letters    : Yes
Numbers              : Yes
Special Characters   : Yes
Common Password      : No
Sequential Pattern   : No
Repeated Characters  : No
--------------------------------------------------
Score                : 6/6
Strength             : Very Strong 💪
--------------------------------------------------
Excellent! Your password meets all recommended criteria.
==================================================
```

## Possible Improvements

- Integrate with the [Have I Been Pwned API](https://haveibeenpwned.com/API/v3#PwnedPasswords)
  for real-world breached password checking
- Expand the common password list

## License

MIT
