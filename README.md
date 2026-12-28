# PassGuard – Password Strength Checker

## About the Project

PassGuard is a beginner-friendly Python command-line application that evaluates password strength based on length and character variety.

It analyses a password and assigns a score to help users understand how strong their passwords are and how they can improve them.

## Features

- Checks password length.
- Detects uppercase letters.
- Detects lowercase letters.
- Detects numerical digits.
- Detects special characters.
- Calculates a password strength score out of 5.
- Classifies passwords as Weak, Medium or Strong.
- Provides suggestions to improve password strength.
- Uses Python's getpass module to hide password input.

## Technologies Used

- Python
- getpass module
- string module

## Scoring System

| Requirement | Points |
|---|---|
| Minimum 10 characters | 1 |
| Uppercase letter | 1 |
| Lowercase letter | 1 |
| Digit | 1 |
| Special character | 1 |

### Password Classification

- 0–2: Weak
- 3: Medium
- 4–5: Strong

## How to Run

1. Clone or download this repository.
2. Open the project folder in VS Code.
3. Activate the Python virtual environment.
4. Run the following command:

```bash
python passguard.py
```

5. Enter a sample password when prompted.

## Project Structure

```text
PassGuard/
│
├── passguard.py
├── README.md
├── .gitignore
└── venv/
```

## Legal and Ethical Disclaimer

PassGuard is a local password-strength checking tool developed for educational purposes.

This project only evaluates passwords entered locally by the user. Never use this tool to test passwords belonging to other individuals or systems without explicit permission.

Scanning, accessing or attacking systems without ownership or proper authorization may be illegal.

The program does not store, transmit or print the password entered by the user.

## Author

Developed as part of a Cybersecurity Internship Project.
