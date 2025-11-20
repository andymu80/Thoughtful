# Package Sorter for Thoughtful's Robotic Automation Factory

A robust Python implementation for classifying and sorting packages based on their dimensions and mass.

## Overview

This package sorting system automatically classifies packages into three categories for robotic arm dispatch:

- **STANDARD**: Packages that can be handled normally (neither bulky nor heavy)
- **SPECIAL**: Packages requiring special handling (either bulky OR heavy)
- **REJECTED**: Packages that cannot be processed (BOTH bulky AND heavy)

## Classification Rules

### Bulky Packages

A package is classified as **bulky** if:

- Its volume (Width × Height × Length) ≥ 1,000,000 cm³, **OR**
- Any single dimension ≥ 150 cm

### Heavy Packages

A package is classified as **heavy** if:

- Its mass ≥ 20 kg

## Installation

### Prerequisites

- Python 3.7 or higher

### Setup

1. Clone or download this repository
2. No external dependencies required for the main function
3. For running tests, ensure you have Python's built-in `unittest` module (included by default)

```bash
# Optional: Install in a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Optional: Install development dependencies
pip install -r requirements.txt
```

## Usage

### Basic Usage

```python
from package_sorter import sort

# Standard package
result = sort(50, 50, 50, 10)
print(result)  # Output: STANDARD

# Bulky package (by dimension)
result = sort(200, 50, 50, 10)
print(result)  # Output: SPECIAL

# Heavy package
result = sort(50, 50, 50, 25)
print(result)  # Output: SPECIAL

# Both bulky and heavy
result = sort(200, 50, 50, 25)
print(result)  # Output: REJECTED
```

### Function Signature

```python
def sort(width: Union[int, float],
         height: Union[int, float],
         length: Union[int, float],
         mass: Union[int, float]) -> str
```

**Parameters:**

- `width` (int|float): Width of the package in centimeters
- `height` (int|float): Height of the package in centimeters
- `length` (int|float): Length of the package in centimeters
- `mass` (int|float): Mass of the package in kilograms

**Returns:**

- `str`: One of "STANDARD", "SPECIAL", or "REJECTED"

**Raises:**

- `ValueError`: If any dimension or mass is negative or zero
- `TypeError`: If any parameter is not numeric

### Running Examples

```bash
python package_sorter.py
```

This will run several example classifications and display the results.

## Testing

The project includes comprehensive test coverage with 60+ test cases covering:

- ✅ Standard packages (various sizes)
- ✅ Bulky packages (by volume and dimension)
- ✅ Heavy packages
- ✅ Rejected packages (both bulky and heavy)
- ✅ Boundary conditions (exact threshold values)
- ✅ Edge cases (floating-point numbers, very small/large values)
- ✅ Error handling (negative, zero, invalid inputs)
- ✅ Real-world scenarios (shipping boxes, furniture, appliances, etc.)

### Run All Tests

```bash
python test_package_sorter.py
```

### Run Specific Test Cases

```bash
# Run with unittest
python -m unittest test_package_sorter.TestPackageSorter.test_standard_package_small
python -m unittest test_package_sorter.TestPackageSorter.test_bulky_by_volume_exact
python -m unittest test_package_sorter.TestPackageSorter.test_rejected_bulky_by_volume_and_heavy

# Run test class
python -m unittest test_package_sorter.TestPackageSorter
```

### Expected Test Output

```
Ran 60 tests in 0.XXXs

OK

======================================================================
TEST SUMMARY
======================================================================
Tests run: 60
Successes: 60
Failures: 0
Errors: 0
======================================================================
```

## Examples

### Real-World Package Scenarios

| Package Type         | Dimensions (cm) | Mass (kg) | Result   | Reason                 |
| -------------------- | --------------- | --------- | -------- | ---------------------- |
| Small Box            | 30×20×15        | 2         | STANDARD | Normal package         |
| Large Box            | 60×40×40        | 15        | STANDARD | Under all thresholds   |
| Furniture            | 180×40×30       | 15        | SPECIAL  | One dimension ≥ 150 cm |
| Appliance            | 80×60×60        | 45        | SPECIAL  | Mass ≥ 20 kg           |
| Industrial Equipment | 200×150×100     | 500       | REJECTED | Both bulky and heavy   |

### Boundary Cases

```python
# Exactly at thresholds
sort(100, 100, 100, 10)  # SPECIAL (volume = 1,000,000)
sort(150, 50, 50, 10)     # SPECIAL (width = 150)
sort(50, 50, 50, 20)      # SPECIAL (mass = 20)

# Just under thresholds
sort(99.9, 100, 100, 10)  # STANDARD (volume = 999,000)
sort(149, 50, 50, 10)     # STANDARD (width < 150)
sort(50, 50, 50, 19.9)    # STANDARD (mass < 20)
```

## Code Quality Features

- ✨ **Type Hints**: Full type annotations for better IDE support and documentation
- 📝 **Comprehensive Docstrings**: Detailed documentation following Google style guide
- 🛡️ **Input Validation**: Robust error handling for invalid inputs
- ✅ **Extensive Testing**: 60+ test cases with >95% code coverage
- 🔍 **Edge Case Handling**: Boundary values, floating-point precision, extreme values
- 📊 **Clear Error Messages**: Informative exceptions for debugging
- 🎯 **Single Responsibility**: Clean, focused function design

## Project Structure

```
Thoughtful/
├── package_sorter.py          # Main implementation
├── test_package_sorter.py     # Comprehensive test suite
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## Performance

The `sort()` function has:

- **Time Complexity**: O(1) - constant time operations
- **Space Complexity**: O(1) - no additional data structures
- **Execution Time**: < 1ms per classification

## Contributing

When contributing, please ensure:

1. All tests pass: `python test_package_sorter.py`
2. Code follows PEP 8 style guidelines
3. New features include corresponding tests
4. Documentation is updated accordingly

## License

This project is provided as-is for assessment purposes.

## Author

Created as part of Thoughtful's technical assessment.

## Questions or Issues?

For questions about the implementation or to report issues, please reach out through the appropriate channels.
