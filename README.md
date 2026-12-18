# Arithmetic Calculator

## Overview

A Python-based arithmetic calculator that provides both command-line and interactive GUI interfaces for performing basic mathematical operations.

The project demonstrates modular Python programming, GUI development, and software testing practices using **pytest**. It includes a dedicated test suite covering functional scenarios, boundary conditions, and edge cases.

## Features

- **Addition:** Adds two numbers.
- **Subtraction:** Subtracts the second number from the first.
- **Multiplication:** Multiplies two numbers.
- **Division:** Divides two numbers with division-by-zero handling.
- **Power:** Calculates a number raised to a specified exponent.
- **Command-Line Interface:** Performs calculations through terminal input.
- **Graphical User Interface:** Provides an interactive interface for performing calculations.
- **Automated Testing:** Validates calculation functions using pytest.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| pytest | Automated unit testing |
| Tkinter | Desktop GUI development |
| VS Code | GUI development and execution environment |
| Git & GitHub | Version control and project hosting |

## Project Structure

```text

Arithmetic-Calculator/
│
├── calculator.py
├── cli_calculator.py
├── calculator_gui.py
│
├── tests/
│   └── test_calculator.py
│
├── test-documentation/
│   └── testcases.md
│
├── README.md
└── requirements.txt
```

## Getting Started

### Prerequisites

- Python 3.9 or later
- pip (Python package installer)


### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/ShaneAdams835/Arithmetic-Calculator.git
   ```

2. Navigate to the project directory:

   ```bash
   cd Arithmetic-Calculator
   ```

3. Install the project dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Usage

The calculator provides two interfaces: a command-line interface (CLI) and a graphical user interface (GUI).

### 1. Command-Line Calculator

Run the following command from the project directory:

```bash
python3 cli_calculator.py
```

Follow the terminal prompts to enter numbers and select an arithmetic operation.

### 2. GUI Calculator

The graphical interface is developed using Python's built-in `Tkinter` library.

To launch the GUI:

```bash
python3 calculator_gui.py
```

The calculator window will open. Enter the numbers, select an arithmetic operation, and click **Calculate** to view the result. Use **Reset** to clear the inputs and start again.

## Testing

The project includes an automated unit test suite developed using **pytest** to validate the calculator's core arithmetic functions.

### Testing Approach

Black Box Testing techniques were used to design test cases:

- **Equivalence Partitioning (EP):** Dividing input data into valid and invalid equivalence classes and selecting representative test values.
- **Boundary Value Analysis (BVA):** Testing boundary conditions and edge cases, including zero values and exponent-related scenarios.

### Test Coverage

The test suite covers:

- Positive and negative numbers.
- Integer and decimal inputs.
- Zero-related scenarios.
- Division-by-zero handling.
- Positive and negative exponents.
- Exception handling.

### Running Tests

Execute the following command from the project root directory:

```bash
python3 -m pytest -v
```

For detailed test scenarios and expected results, refer to [testcases.md](test-documentation/testcases.md).

## Documentation

- [Test Cases](test-documentation/testcases.md) – Detailed test scenarios, test inputs, expected results, and testing techniques.
- [Dependencies](requirements.txt) – List of Python packages required to run the project.
