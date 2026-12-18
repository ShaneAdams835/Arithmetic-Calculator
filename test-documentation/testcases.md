
# Test Case Documentation

## 1. Overview

This document contains the detailed test scenarios and expected results for the Arithmetic Calculator project.

The test cases are designed to validate the core arithmetic functions implemented in `calculator.py`.

## 2. Testing Approach

The test cases are designed using **Black Box Testing** techniques:

- **Equivalence Partitioning (EP):** Dividing input data into groups that are expected to behave similarly and selecting representative values from each group.
- **Boundary Value Analysis (BVA):** Testing values at or around important boundaries, such as zero and exponent limits.

## 3. Test Scenarios and Test Cases

### 3.1 Addition

| Test Case ID | Test Scenario | Test Data (num1, num2) | Expected Result | Technique |
|---|---|---|---|---|
| ADD-01 | Add two positive integers | (5, 3) | 8 | EP |
| ADD-02 | Add a negative and a positive integer | (-5, 32) | 27 | EP |
| ADD-03 | Add a positive and a negative integer | (50, -32) | 18 | EP |
| ADD-04 | Add two negative integers | (-5, -23) | -28 | EP |
| ADD-05 | Add a decimal and a positive integer | (10.5, 3) | 13.5 | EP |
| ADD-06 | Add a positive integer and a decimal | (10, 3.90) | 13.90 | EP |
| ADD-07 | Add two decimal numbers | (10.5, 3.5) | 14.0 | EP |

### 3.2 Subtraction

| Test Case ID | Test Scenario | Test Data (num1, num2) | Expected Result | Technique |
|---|---|---|---|---|
| SUB-01 | Subtract two positive integers | (10, 5) | 5 | EP |
| SUB-02 | Subtract a positive integer from a negative integer | (-10, 5) | -15 | EP |
| SUB-03 | Subtract a negative integer from a positive integer | (10, -5) | 15 | EP |
| SUB-04 | Subtract two negative integers | (-10, -5) | -5 | EP |
| SUB-05 | Subtract a positive integer from a decimal | (10.5, 5) | 5.5 | EP |
| SUB-06 | Subtract a positive integer from a negative decimal | (-10.5, 5) | -15.5 | EP |
| SUB-07 | Subtract a negative decimal from a positive decimal | (10.5, -5.5) | 16.0 | EP |
| SUB-08 | Subtract two negative decimals | (-10.5, -5.5) | -5.0 | EP |

### 3.3 Multiplication

| Test Case ID | Test Scenario | Test Data (num1, num2) | Expected Result | Technique |
|---|---|---|---|---|
| MUL-01 | Multiply two positive integers | (4, 5) | 20 | EP |
| MUL-02 | Multiply a negative and a positive integer | (-4, 5) | -20 | EP |
| MUL-03 | Multiply a positive and a negative integer | (4, -5) | -20 | EP |
| MUL-04 | Multiply two negative integers | (-4, -5) | 20 | EP |
| MUL-05 | Multiply zero by a positive integer | (0, 5) | 0 | BVA |
| MUL-06 | Multiply a positive integer by zero | (4, 0) | 0 | BVA |
| MUL-07 | Multiply a decimal by a positive integer | (1.5, 2) | 3 | EP |
| MUL-08 | Multiply a positive integer by a decimal | (4, 5.5) | 22.0 | EP |
| MUL-09 | Multiply a negative decimal by a positive integer | (-1.5, 2) | -3 | EP |
| MUL-10 | Multiply a positive integer by a negative decimal | (4, -1.5) | -6.0 | EP |
| MUL-11 | Multiply two negative decimals | (-1.5, -1.5) | 2.25 | EP |

### 3.4 Division

| Test Case ID | Test Scenario | Test Data (num1, num2) | Expected Result | Technique |
|---|---|---|---|---|
| DIV-01 | Divide two positive integers | (10, 2) | 5 | EP |
| DIV-02 | Divide a negative integer by a positive integer | (-10, 2) | -5 | EP |
| DIV-03 | Divide a positive integer by a negative integer | (10, -2) | -5 | EP |
| DIV-04 | Divide two negative integers | (-10, -2) | 5 | EP |
| DIV-05 | Divide zero by a positive integer | (0, 2) | 0 | BVA |
| DIV-06 | Divide a positive decimal by a positive integer | (1.5, 2) | 0.75 | EP |
| DIV-07 | Divide a negative decimal by a positive integer | (-1.5, 2) | -0.75 | EP |
| DIV-08 | Divide a positive integer by a positive decimal | (1, 2.5) | 0.4 | EP |
| DIV-09 | Divide a positive integer by a negative decimal | (1, -2.5) | -0.4 | EP |
| DIV-10 | Divide two negative decimals | (-1.5, -2.5) | 0.6 | EP |
| DIV-11 | Divide by zero | (10, 0) | MATH ERROR! | BVA |

### 3.5 Power

| Test Case ID | Test Scenario | Test Data (base, exponent) | Expected Result | Technique |
|---|---|---|---|---|
| POW-01 | Calculate a positive integer with a positive exponent | (2, 3) | 8 | EP |
| POW-02 | Calculate a positive integer with a negative exponent | (2, -2) | 0.25 | EP |
| POW-03 | Calculate a negative integer with an even exponent | (-2, 2) | 4 | EP |
| POW-04 | Calculate a negative integer with an odd exponent | (-2, 3) | -8 | EP |
| POW-05 | Calculate a positive decimal with a positive exponent | (2.2, 3) | 10.648 | EP |
| POW-06 | Calculate a negative decimal with an odd exponent | (-2.2, 3) | -10.648 | EP |
| POW-07 | Calculate a positive integer with a decimal exponent | (2, 3.3) | 9.849155306759329 | EP |
| POW-08 | Calculate a number with an exponent of zero | (2, 0) | 1 | BVA |
| POW-09 | Calculate a number with an exponent of one | (2, 1) | 2 | BVA |
| POW-10 | Calculate zero raised to the power of one | (0, 1) | 0 | BVA |
| POW-11 | Calculate zero with a negative exponent | (0, -2) | ZeroDivisionError | BVA |

## 4. Test Execution

The automated unit test suite is implemented using **pytest**.

Run the following command from the project root directory:

```bash
pytest -v
```

### Test Execution Summary

| Operation | Number of Test Cases |
|---|---:|
| Addition | 7 |
| Subtraction | 8 |
| Multiplication | 11 |
| Division | 11 |
| Power | 11 |
| **Total** | **48** |

## 5. Notes

- Floating-point calculations are validated using `pytest.approx()` to account for precision differences.
- Division by zero is validated against the expected `"MATH ERROR!"` message.
- A zero base with a negative exponent is validated using `pytest.raises(ZeroDivisionError)`.
- The documented test cases correspond to the automated tests in `tests/test_calculator.py`.

