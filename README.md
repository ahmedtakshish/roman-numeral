# Roman Numeral Converter 🏛️

A clean, well-tested Python library and CLI tool for converting between integers and Roman numerals.

## Features

- ✅ Convert **integer → Roman numeral** (`int_to_roman`)
- ✅ Convert **Roman numeral → integer** (`roman_to_int`)
- ✅ Full input validation with helpful error messages
- ✅ Interactive command-line interface
- ✅ 100% test coverage with `pytest`
- ✅ Type hints throughout

## Supported Range

Values from **1** to **3999** (the standard Roman numeral range).

## Quick Start

```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/roman-numeral-converter.git
cd roman-numeral-converter

# Run the interactive CLI
python roman_numeral_converter.py
```

### CLI Example

```
==================================================
       Roman Numeral Converter
==================================================
Commands:
  i2r <number>   — Integer  → Roman numeral
  r2i <roman>    — Roman    → Integer
  quit           — Exit the program
==================================================

> i2r 2024
  2024 → MMXXIV

> r2i MCMXCIV
  MCMXCIV → 1994

> quit
Goodbye!
```

## Use as a Library

```python
from roman_numeral_converter import int_to_roman, roman_to_int

# Integer → Roman
print(int_to_roman(42))      # → XLII
print(int_to_roman(1994))    # → MCMXCIV
print(int_to_roman(2024))    # → MMXXIV

# Roman → Integer
print(roman_to_int("XIV"))   # → 14
print(roman_to_int("mmxxiv")) # → 2024  (case-insensitive)
```

## Error Handling

```python
int_to_roman("hello")  # TypeError: Expected an integer, got str.
int_to_roman(0)        # ValueError: Number must be between 1 and 3999, got 0.
roman_to_int("ABC")    # ValueError: Invalid Roman numeral character(s): ['A', 'B']
roman_to_int("")       # ValueError: Input string is empty.
```

## Running Tests

```bash
pip install pytest
python -m pytest test_roman_numeral_converter.py -v
```

Expected output:
```
test_roman_numeral_converter.py::TestIntToRoman::test_single_digits PASSED
test_roman_numeral_converter.py::TestIntToRoman::test_compound_values PASSED
...
test_roman_numeral_converter.py::TestRoundTrip::test_round_trip_sample PASSED

========= 20 passed in 0.05s =========
```

## How It Works

The converter uses a **greedy subtraction** approach with a lookup table of value/numeral pairs sorted from largest to smallest:

```
1000→M, 900→CM, 500→D, 400→CD, 100→C, 90→XC,
50→L, 40→XL, 10→X, 9→IX, 5→V, 4→IV, 1→I
```

For `int_to_roman`, we repeatedly subtract the largest possible value and append the corresponding numeral.  
For `roman_to_int`, we traverse the string in reverse — subtracting a numeral's value if it is smaller than the previous one (the subtractive rule), otherwise adding it.

## Project Structure

```
roman-numeral-converter/
├── roman_numeral_converter.py   # Core library + CLI
├── test_roman_numeral_converter.py  # pytest test suite
└── README.md
```

## License

MIT — free to use, modify, and distribute.# roman-numeral