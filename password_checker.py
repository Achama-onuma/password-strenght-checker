print("Password Strength Checker")
print("Your password will be checked securely.")
import getpass

password = getpass.getpass("Enter your password: ")

print("Password received successfully.")
length = len(password)

print("Password length:", length)
has_lowercase = any(char.islower() for char in password)

print("Has lowercase letters:", has_lowercase)
has_uppercase = any(char.isupper() for char in password)

print("Has uppercase letters:", has_uppercase)
has_number = any(char.isdigit() for char in password)

print("Has numbers:", has_number)
has_special = any(not char.isalnum() for char in password)

print("Has special characters:", has_special)
common_passwords = ["password", "123456", "qwerty", "123456789", "password123"]

is_common = password.lower() in common_passwords

print("Is it a common password?", is_common)
has_repeated = any(
    password[i] == password[i + 1] == password[i + 2] == password[i + 3]
    for i in range(len(password) - 3)
)

print("Has 4 repeated characters in a row:", has_repeated)
score = sum([
    length >= 12,
    has_lowercase,
    has_uppercase,
    has_number,
    has_special,
    not has_repeated
])

print("Password score:", score, "/ 6")
if is_common or length < 12:
    rating = "Weak"
elif score <= 2:
    rating = "Weak"
elif score <= 4:
    rating = "Medium"
else:
    rating = "Strong"

print("Password rating:", rating)
print("\nSuggestions:")

if length < 12:
    print("- Use at least 12 characters.")

if not has_lowercase:
    print("- Add lowercase letters.")

if not has_uppercase:
    print("- Add uppercase letters.")

if not has_number:
    print("- Include numbers.")

if not has_special:
    print("- Include special characters.")

if has_repeated:
    print("- Avoid repeating the same character four or more times.")

if is_common:
    print("- Avoid common passwords.")

if score == 6 and not is_common:
    print("Great! Your password passed all checks.")
    