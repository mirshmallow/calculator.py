# Python Simple Calculator

A simple command-line calculator written in Python that performs basic arithmetic operations. It allows you to continue calculating using the previous result until you choose to exit.

## Features

- ➕ Addition
- ➖ Subtraction
- ✖️ Multiplication
- ➗ Division
- 🔁 Continue calculations using the previous result
- ✅ Input validation for Yes/No prompts
- 🚪 Exit confirmation before closing the program

## How It Works

1. Enter the first number.
2. Choose an operator:
   - `+` Addition
   - `-` Subtraction
   - `*` Multiplication
   - `/` Division
3. Enter the second number.
4. The program displays the result rounded to **3 decimal places**.
5. Choose whether to continue:
   - `Y` to continue using the current result as the first number.
   - `N` to exit (with confirmation).

## Example

```text
Enter the 1st number: 10
Enter an operator (+ - * /): +
Enter the 2nd number: 5
The result is 15.0

Do you want to continue (Y/N): y
Enter an operator (+ - * /): *
Enter the 2nd number: 2
The result is 30.0

Do you want to continue (Y/N): n
Are you sure you want to exit? (Y/N): y
```

## Requirements

- Python 3.13

## Running the Program

1. Clone this repository:

```bash
git clone https://github.com/mirshmallow/Python-Simple-Calculator.git
```

2. Open the project folder:

```bash
cd Python-Simple-Calculator
```

3. Run the program:

```bash
python calculator.py
```


## Project Structure

```
python-simple-calculator/
│
├── calculator.py
└── README.md
```

## Future Improvements

- Handle division by zero.
- Validate numeric input.
- Support exponent (`**`) and modulus (`%`) operations.
- Allow users to start a new calculation without restarting the program.
- Improve error handling for invalid inputs.

## Author

**Mirshad Rahman (Mirshmallow)**

---

Made with Python 🐍
