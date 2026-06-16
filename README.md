# Password Strength Checker

A Python command-line application that evaluates password strength using a scoring system and provides feedback to help users create stronger passwords.

## Features

- Scores passwords on a scale of 0–7.
- Checks password length.
- Detects uppercase letters.
- Detects lowercase letters.
- Detects digits.
- Detects special characters.
- Provides suggestions to improve weak passwords.
- Detects commonly used passwords.
- Applies a penalty for predictable passwords.
- Classifies passwords as:
  - Very Weak
  - Weak
  - Moderate
  - Strong
  - Very Strong

## How the Scoring Works

| Condition | Points |
|-----------|---------|
| Length ≥ 8 | +1 |
| Length ≥ 12 | +1 |
| Length ≥ 16 | +1 |
| Contains uppercase letters | +1 |
| Contains lowercase letters | +1 |
| Contains digits | +1 |
| Contains special characters | +1 |

### Common Password Penalty

If a password matches a commonly used password, 2 points are deducted from the score.

## Sample Output

```
Enter your Password: Password123

Consider increasing length upto 16 characters
Add Special Characters
Common Password Detected!
Preferred to choose a less predictable password.
Score reduced by 2 because common passwords are easier to guess.

2/7
Very weak
```

## Technologies Used

- Python 3

## What I Learned

- Python loops and conditional statements
- String manipulation
- Input validation
- User feedback design
- Password security best practices
- Building and documenting a complete project
- Using Git and GitHub

## Future Improvements

- Detect keyboard patterns (e.g., qwerty, asdfgh)
- Detect sequential characters (e.g., 12345, abcde)
- Use larger common-password datasets
- Develop a graphical user interface (GUI)

## Author

Swarnim