# Arithmetic-Calculator

## Simple Calculator using Python & Pytest

A simple command-line calculator built using Python, with a dedicated unit test suite developed using **pytest**.

This project demonstrates fundamental Python programming concepts and the application of unit testing techniques to validate functionality, handle edge cases, and verify expected results.

## Project Overview

The calculator supports the following arithmetic operations:

- **Addition:** Adds two numbers.
- **Subtraction:** Subtracts the second number from the first.
- **Multiplication:** Multiplies two numbers.
- **Division:** Divides the first number by the second, with division-by-zero handling.
- **Power:** Calculates a number raised to a specified exponent.

## Tech Stack

- **Language:** Python
- **Testing Framework:** Pytest
- **Development Environment:** Google Colab
- **Version Control:** Git & GitHub

## Project Structure

```text
Python-Calculator/
│
├── calculator.py
├── test_calculator.py
└── README.md
```

| File | Description |
|---|---|
| `calculator.py` | Contains the calculator functions and main program logic |
| `test_calculator.py` | Contains unit tests for validating calculator functionality |
| `README.md` | Project documentation |

## Testing Approach

The calculator's functionality was tested using Black Box Testing techniques, focusing on validating outputs against expected results without considering the internal implementation of the functions.

Test cases were designed using the following techniques:

### Black Box Testing Techniques

**Equivalence Partitioning (EP):** Divided input data into valid and invalid equivalence classes to ensure representative inputs were tested.

**Boundary Value Analysis (BVA):** Tested boundary conditions and edge cases, including zero values, negative numbers, and exponent-related scenarios.

### Test Scenarios

| Operation | Scenarios Covered |
|---|---|
| Addition | Positive numbers, negative numbers, and decimal values |
| Subtraction | Positive and negative combinations, including decimal values |
| Multiplication | Positive numbers, negative numbers, zero, and decimals |
| Division | Positive and negative numbers, decimal results, and division by zero |
| Power | Positive and negative exponents, negative bases, decimal values, and zero exponents |

## Test Case Documentation

Test cases were designed using **Black Box Testing techniques**, primarily:

- **Equivalence Partitioning (EP):** Dividing input data into valid and invalid equivalence classes and selecting representative values from each class.
- **Boundary Value Analysis (BVA):** Testing boundary conditions and edge cases, particularly around zero and exponent values.

The following test cases represent the scenarios implemented in the pytest test suite.

### 1. Addition – `add()`

**Objective:** Verify that the calculator correctly adds two numbers across different input combinations.

| TC ID | Test Scenario | Input 1 | Input 2 | Expected Result | Technique |
|---|---|---:|---:|---:|---|
| ADD-01 | Add two positive integers | 5 | 3 | 8 | EP |
| ADD-02 | Add a negative and positive integer | -5 | 32 | 27 | EP |
| ADD-03 | Add a positive and negative integer | 50 | -32 | 18 | EP |
| ADD-04 | Add two negative integers | -5 | -23 | -28 | EP |
| ADD-05 | Add a decimal and positive integer | 10.5 | 3 | 13.5 | EP |
| ADD-06 | Add a decimal and positive integer | 10 | 3.90 | 13.90 | EP |
| ADD-07 | Add two decimal numbers | 10.5 | 3.5 | 14.0 | EP |

### 2. Subtraction – `subtract()`

**Objective:** Verify that the calculator correctly subtracts the second number from the first.

| TC ID | Test Scenario | Input 1 | Input 2 | Expected Result | Technique |
|---|---|---:|---:|---:|---|
| SUB-01 | Subtract two positive integers | 10 | 5 | 5 | EP |
| SUB-02 | Subtract a positive number from a negative number | -10 | 5 | -15 | EP |
| SUB-03 | Subtract a negative number from a positive number | 10 | -5 | 15 | EP |
| SUB-04 | Subtract two negative integers | -10 | -5 | -5 | EP |
| SUB-05 | Subtract a positive integer from a decimal | 10.5 | 5 | 5.5 | EP |
| SUB-06 | Subtract a positive integer from a negative decimal | -10.5 | 5 | -15.5 | EP |
| SUB-07 | Subtract a negative decimal from a positive decimal | 10.5 | -5.5 | 16.0 | EP |
| SUB-08 | Subtract two negative decimals | -10.5 | -5.5 | -5.0 | EP |

### 3. Multiplication – `product()`

**Objective:** Verify multiplication across positive, negative, zero, and decimal input values.

| TC ID | Test Scenario | Input 1 | Input 2 | Expected Result | Technique |
|---|---|---:|---:|---:|---|
| MUL-01 | Multiply two positive integers | 4 | 5 | 20 | EP |
| MUL-02 | Multiply a negative and positive integer | -4 | 5 | -20 | EP |
| MUL-03 | Multiply a positive and negative integer | 4 | -5 | -20 | EP |
| MUL-04 | Multiply two negative integers | -4 | -5 | 20 | EP |
| MUL-05 | Multiply zero by a positive number | 0 | 5 | 0 | BVA |
| MUL-06 | Multiply a positive number by zero | 4 | 0 | 0 | BVA |
| MUL-07 | Multiply a decimal by a positive integer | 1.5 | 2 | 3 | EP |
| MUL-08 | Multiply a positive integer by a decimal | 4 | 5.5 | 22.0 | EP |
| MUL-09 | Multiply a negative decimal by a positive integer | -1.5 | 2 | -3 | EP |
| MUL-10 | Multiply a positive integer by a negative decimal | 4 | -1.5 | -6.0 | EP |
| MUL-11 | Multiply two negative decimals | -1.5 | -1.5 | 2.25 | EP |

### 4. Division – `divide()`

**Objective:** Verify division functionality, including positive and negative operands, decimal results, and division-by-zero handling.

| TC ID | Test Scenario | Input 1 | Input 2 | Expected Result | Technique |
|---|---|---:|---:|---:|---|
| DIV-01 | Divide two positive integers | 10 | 2 | 5 | EP |
| DIV-02 | Divide a negative number by a positive number | -10 | 2 | -5 | EP |
| DIV-03 | Divide a positive number by a negative number | 10 | -2 | -5 | EP |
| DIV-04 | Divide two negative numbers | -10 | -2 | 5 | EP |
| DIV-05 | Divide zero by a positive number | 0 | 2 | 0 | BVA |
| DIV-06 | Divide a decimal by a positive integer | 1.5 | 2 | 0.75 | EP |
| DIV-07 | Divide a negative decimal by a positive integer | -1.5 | 2 | -0.75 | EP |
| DIV-08 | Divide an integer by a positive decimal | 1 | 2.5 | 0.4 | EP |
| DIV-09 | Divide an integer by a negative decimal | 1 | -2.5 | -0.4 | EP |
| DIV-10 | Divide two negative decimals | -1.5 | -2.5 | 0.6 | EP |
| DIV-11 | Attempt to divide by zero | 10 | 0 | MATH ERROR! | BVA |

### 5. Power – `power()`

**Objective:** Verify exponentiation functionality with positive and negative bases, positive and negative exponents, decimal values, and zero-related edge cases.

| TC ID | Test Scenario | Base | Exponent | Expected Result | Technique |
|---|---|---:|---:|---:|---|
| POW-01 | Positive base with positive exponent | 2 | 3 | 8 | EP |
| POW-02 | Positive base with negative exponent | 2 | -2 | 0.25 | EP |
| POW-03 | Negative base with even exponent | -2 | 2 | 4 | EP |
| POW-04 | Negative base with odd exponent | -2 | 3 | -8 | EP |
| POW-05 | Decimal base with positive exponent | 2.2 | 3 | 10.648 | EP |
| POW-06 | Negative decimal base with positive exponent | -2.2 | 3 | -10.648 | EP |
| POW-07 | Positive base with decimal exponent | 2 | 3.3 | 9.849155306759329 | EP |
| POW-08 | Positive base raised to zero | 2 | 0 | 1 | BVA |
| POW-09 | Positive base raised to one | 2 | 1 | 2 | BVA |
| POW-10 | Zero raised to a positive exponent | 0 | 1 | 0 | BVA |
| POW-11 | Zero raised to a negative exponent | 0 | -2 | ZeroDivisionError | BVA |

### Test Execution Summary

| Function | Test Cases |
|---|---:|
| Addition | 7 |
| Subtraction | 8 |
| Multiplication | 11 |
| Division | 11 |
| Power | 11 |
| **Total** | **48** |

**Total Test Scenarios:** 48

### Pytest Features Used

- **Assertions (`assert`):** Verify actual results against expected results.
- **Parameterized Testing:** Execute the same test function with multiple input combinations using `pytest.mark.parametrize`.
- **Approximate Comparisons (`pytest.approx`):** Handle floating-point precision when comparing decimal results.
- **Exception Testing (`pytest.raises`):** Verify that expected exceptions are raised.

## How to Run the Project

### 1. Clone the Repository

```bash
git clone "https://github.com/ShaneAdams835/Arithmetic-Calculator.git"
```

### 2. Create and navigate to the Project Directory

```bash
cd Python-Calculator
```

### 3. Install Pytest

```bash
pip install pytest
```

### 4. Run the Calculator

```bash
python calculator.py
```

Follow the on-screen instructions to perform arithmetic operations.

### 5. Execute Unit Tests

Run the following command from the project directory:

```bash
pytest -v test_calculator.py
```

Pytest will execute the test cases and display their individual results.

## Development Environment

The project was initially developed and tested using **Google Colab**. The source code and test suite were subsequently added to GitHub for version control and sharing.

## Learning Objectives

Through this project, I explored:

- Writing modular Python functions.
- Implementing basic arithmetic operations.
- Understanding unit testing principles.
- Writing and executing test cases using pytest.
- Applying positive, negative, boundary, and edge-case testing.
- Using parameterized testing to improve test coverage.
- Understanding floating-point precision and exception handling.

---
