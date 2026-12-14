# Password Strength Checker

## Project Description
A Python program that evaluates password strength based on specific security checks.

## Features
- Checks password length (12 characters or more).
- Checks for uppercase and lowercase letters.
- Checks for numbers and special characters.
- Detects common passwords.
- Detects four or more repeated characters in a row.
- Rates passwords as Weak, Medium, or Strong.
- Provides suggestions for improving weak passwords.

## Technology Used
- Python 3
## Testing Results

The program was tested with different password combinations to check:
- Short passwords.
- Passwords missing uppercase or lowercase letters.
- Passwords without numbers or special characters.
- Common passwords.
- Passwords with repeated characters.
- Strong passwords that meet all checks.
## Test Cases

| Test | Expected Result |
|---|---|
| Short password | Weak |
| Password without uppercase | Improvement suggested |
| Password without numbers | Improvement suggested |
| Common password | Weak |
| Four repeated characters | Warning displayed |
| Password passing all checks | Strong |