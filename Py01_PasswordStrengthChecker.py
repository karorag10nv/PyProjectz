"""
PasswordStrengthChecker

A simple CLI-based password strength checker.
It evaluates a password based on:
- Minimum length (8 characters)
- At least one uppercase letter
- At least one lowercase letter
- At least one digit
- At least one special character

Each satisfied condition adds 1 point to the total score.
"""

print("Welcome to PasswordStrengthChecker!")

# Take password input from user
user_pass = input("Enter your password to know its strength:\n")

# Initialize score counter
pass_score = 0


# --------------------------------------------------
# 1️⃣ Check Minimum Length
# --------------------------------------------------
if len(user_pass) >= 8:
    pass_score += 1
    print("Password contains minimum of 8 characters! ✅")
else:
    print("Password contains minimum of 8 characters! ❌")


# --------------------------------------------------
# 2️⃣ Check for Uppercase Letter
# --------------------------------------------------
has_upper = any(char.isupper() for char in user_pass)

if has_upper:
    pass_score += 1
    print("Password contains at least one uppercase character! ✅")
else:
    print("Password contains at least one uppercase character! ❌")


# --------------------------------------------------
# 3️⃣ Check for Lowercase Letter
# --------------------------------------------------
has_lower = any(char.islower() for char in user_pass)

if has_lower:
    pass_score += 1
    print("Password contains at least one lowercase character! ✅")
else:
    print("Password contains at least one lowercase character! ❌")


# --------------------------------------------------
# 4️⃣ Check for Digit
# --------------------------------------------------
has_digit = any(char.isdigit() for char in user_pass)

if has_digit:
    pass_score += 1
    print("Password contains at least one number! ✅")
else:
    print("Password contains at least one number! ❌")


# --------------------------------------------------
# 5️⃣ Check for Special Character
# --------------------------------------------------
special_characters = "!@#$%^&*()_+=-"

has_special = any(char in special_characters for char in user_pass)

if has_special:
    pass_score += 1
    print("Password contains at least one special character! ✅")
else:
    print("Password contains at least one special character! ❌")


# --------------------------------------------------
# Final Strength Evaluation
# --------------------------------------------------
print("\nCalculating strength of your password ⏳\n")

if pass_score < 3:
    print("Password strength is Poor!\n")
elif pass_score == 3:
    print("Password strength is Average!\n")
else:
    print("Password strength is Strong! 💪\n")


input("\n Press Enter to exit...")