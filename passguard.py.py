import getpass
import string

print("=" * 25)
print("PASSGUARD")
print("Password strength checker")
print("=" * 25, end="\n\n")

# User enters the password to check its strength
user_password = getpass.getpass("Enter your password: ")


# Check for length of the password
def pass_length(user_password):
    if len(user_password) < 10:
        print("   [!] Password too short: Use at least 10 characters")
        return False
    return True


# Check for UpperCase letters in the password
def check_capital(user_password):
    if any(char.isupper() for char in user_password):
        return True
    else:
        print("   [!] Add an UpperCase letter")
        return False


# Check for LowerCase letters in the password
def check_small(user_password):
    if any(char.islower() for char in user_password):
        return True
    else:
        print("   [!] Add a LowerCase letter")
        return False


# Check for digits in the password
def check_digit(user_password):
    if any(char.isdigit() for char in user_password):
        return True
    else:
        print("   [!] Add at least one digit")
        return False


# Check for special character in the password
def check_symbol(user_password):
    if any(symb in string.punctuation for symb in user_password):
        return True
    else:
        print("   [!] Add a special character - (@#$%)")
        return False


# Check password characteristics
length = pass_length(user_password)
capital = check_capital(user_password)
small = check_small(user_password)
digit = check_digit(user_password)
symbol = check_symbol(user_password)


# Scoring System
score = sum([length, capital, small, digit, symbol])


# Password Strength Classification
if score <= 2:
    strength = "WEAK"
elif score == 3:
    strength = "MEDIUM"
else:
    strength = "STRONG"


# Password Analysis
print("\n")
print("=" * 25)
print("PASSWORD ANALYSIS")
print("=" * 25)

print("Password Length       :", "Yes" if length else "No")
print("Uppercase Letters     :", "Yes" if capital else "No")
print("Lowercase Letters     :", "Yes" if small else "No")
print("Digits                :", "Yes" if digit else "No")
print("Special Characters    :", "Yes" if symbol else "No")

print("-" * 25)
print("Score                 :", str(score) + "/5")
print("Password Strength     :", strength)
print("-" * 25)


