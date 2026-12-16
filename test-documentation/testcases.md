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
pytest -v
```

For detailed test scenarios and expected results, refer to [testcases.md](testcases.md).
