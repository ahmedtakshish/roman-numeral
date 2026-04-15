 """
Unit tests for roman_numeral_converter.py
Run with: python -m pytest test_roman_numeral_converter.py -v
"""

import pytest
from roman_numeral_converter import int_to_roman, roman_to_int


# ── int_to_roman ─────────────────────────────────────────────────────────────

class TestIntToRoman:
    def test_single_digits(self):
        assert int_to_roman(1) == "I"
        assert int_to_roman(4) == "IV"
        assert int_to_roman(5) == "V"
        assert int_to_roman(9) == "IX"

    def test_tens(self):
        assert int_to_roman(10) == "X"
        assert int_to_roman(40) == "XL"
        assert int_to_roman(50) == "L"
        assert int_to_roman(90) == "XC"

    def test_hundreds(self):
        assert int_to_roman(100) == "C"
        assert int_to_roman(400) == "CD"
        assert int_to_roman(500) == "D"
        assert int_to_roman(900) == "CM"

    def test_thousands(self):
        assert int_to_roman(1000) == "M"
        assert int_to_roman(2000) == "MM"
        assert int_to_roman(3000) == "MMM"

    def test_compound_values(self):
        assert int_to_roman(3)    == "III"
        assert int_to_roman(14)   == "XIV"
        assert int_to_roman(42)   == "XLII"
        assert int_to_roman(1994) == "MCMXCIV"
        assert int_to_roman(2024) == "MMXXIV"
        assert int_to_roman(3999) == "MMMCMXCIX"

    def test_boundary_values(self):
        assert int_to_roman(1)    == "I"
        assert int_to_roman(3999) == "MMMCMXCIX"

    def test_invalid_type_raises_type_error(self):
        with pytest.raises(TypeError):
            int_to_roman("10")
        with pytest.raises(TypeError):
            int_to_roman(3.5)

    def test_out_of_range_raises_value_error(self):
        with pytest.raises(ValueError):
            int_to_roman(0)
        with pytest.raises(ValueError):
            int_to_roman(4000)
        with pytest.raises(ValueError):
            int_to_roman(-1)


# ── roman_to_int ─────────────────────────────────────────────────────────────

class TestRomanToInt:
    def test_single_numerals(self):
        assert roman_to_int("I") == 1
        assert roman_to_int("V") == 5
        assert roman_to_int("X") == 10
        assert roman_to_int("L") == 50
        assert roman_to_int("C") == 100
        assert roman_to_int("D") == 500
        assert roman_to_int("M") == 1000

    def test_subtractive_pairs(self):
        assert roman_to_int("IV")  == 4
        assert roman_to_int("IX")  == 9
        assert roman_to_int("XL")  == 40
        assert roman_to_int("XC")  == 90
        assert roman_to_int("CD")  == 400
        assert roman_to_int("CM")  == 900

    def test_compound_values(self):
        assert roman_to_int("III")      == 3
        assert roman_to_int("XIV")      == 14
        assert roman_to_int("XLII")     == 42
        assert roman_to_int("MCMXCIV") == 1994
        assert roman_to_int("MMXXIV")  == 2024
        assert roman_to_int("MMMCMXCIX") == 3999

    def test_case_insensitive(self):
        assert roman_to_int("mmxxiv") == 2024
        assert roman_to_int("xiv")    == 14

    def test_whitespace_stripped(self):
        assert roman_to_int("  XIV  ") == 14

    def test_invalid_type_raises_type_error(self):
        with pytest.raises(TypeError):
            roman_to_int(14)

    def test_empty_string_raises_value_error(self):
        with pytest.raises(ValueError):
            roman_to_int("")
        with pytest.raises(ValueError):
            roman_to_int("   ")

    def test_invalid_characters_raise_value_error(self):
        with pytest.raises(ValueError):
            roman_to_int("ABC")
        with pytest.raises(ValueError):
            roman_to_int("XIV2")


# ── Round-trip ────────────────────────────────────────────────────────────────

class TestRoundTrip:
    """int_to_roman(roman_to_int(x)) == x for all valid numerals."""

    def test_round_trip_sample(self):
        for n in [1, 4, 9, 14, 42, 100, 399, 1994, 2024, 3999]:
            assert roman_to_int(int_to_roman(n)) == n