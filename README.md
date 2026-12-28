# PassGuard – Password Strength Checker

## About the Project

PassGuard is a Python-based command-line tool that checks how strong a password is.

It checks the password's length and the types of characters it contains. Based on these checks, it gives a score and suggests ways to make the password stronger.

## Features

- Checks password length.
- Detects uppercase and lowercase letters.
- Checks for numbers and special characters.
- Calculates a password score out of 5.
- Classifies passwords as Weak, Medium or Strong.
- Provides suggestions to improve password strength.
- Uses the `getpass` module to hide the password while typing.

## Technologies Used

- Python
- getpass module
- string module

## Scoring System

Each requirement gives 1 point.

| Requirement | Points |
|---|---|
| At least 10 characters | 1 |
| Uppercase letter | 1 |
| Lowercase letter | 1 |
| At least one digit | 1 |
| At least one special character | 1 |
| **Total** | **5** |

### Password Classification

- 0–2 points: Weak
- 3 points: Medium
- 4–5 points: Strong

## How to Run

1. Download or clone the repository.
2. Open the project folder in VS Code.
3. Activate the Python virtual environment.
4. Run the following command in the terminal:

```bash
python passguard.py
```

5. Enter a sample password to check its strength.

## Legal and Ethical Disclaimer

PassGuard is developed for learning and educational purposes.

It runs locally on your computer and checks only the password entered by the user.

Do not test passwords belonging to other people or systems without their permission. Accessing or testing systems without proper authorization may be illegal.

PassGuard does not store, transmit or display the entered password.

## Author

Developed as part of a Cybersecurity Internship Project.