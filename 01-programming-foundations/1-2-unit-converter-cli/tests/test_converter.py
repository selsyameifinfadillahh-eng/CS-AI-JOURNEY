import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.formulas import (
    convert_length,
    convert_mass,
    convert_temperature,
    convert_time,
)

def assert_value_error(func, value: float, from_unit: str, to_unit: str) -> None:
    """Ensure calling func with invalid arguments raises ValueError."""
    try:
        func(value, from_unit, to_unit)
    except ValueError:
        return
    raise AssertionError("Expected ValueError, but no error was raised!")

# 1. Length tests
assert math.isclose(convert_length(1, "km", "m"), 1000.0, rel_tol=1e-6)
assert math.isclose(convert_length(1, "in", "cm"), 2.54, rel_tol=1e-6)
assert math.isclose(convert_length(1, "mi", "m"), 1609.344, rel_tol=1e-6)

# 2. Mass tests
assert math.isclose(convert_mass(1, "kg", "g"), 1000.0, rel_tol=1e-6)
assert math.isclose(convert_mass(16, "oz", "lb"), 1.0, rel_tol=1e-6)

# 3. Time tests
assert math.isclose(convert_time(1, "hr", "s"), 3600, rel_tol=1e-6)
assert math.isclose(convert_time(1, "day", "hr"), 24.0, rel_tol=1e-6)

# 4. Temperature tests (including negative & absolute zero)
assert math.isclose(convert_temperature(0, "C", "F"), 32.0, abs_tol=1e-6)
assert math.isclose(convert_temperature(-40, "C", "F"), -40, abs_tol=1e-6)
assert math.isclose(convert_temperature(-273.15, "C", "K"), 0.0, abs_tol=1e-6)
assert math.isclose(convert_temperature(100, "c", "k"), 373.15, abs_tol=1e-6)

# 5. Invalid input tests (must raise ValueError)
assert_value_error(convert_length, -5, "m", "cm")
assert_value_error(convert_mass, -1, "kg", "g")
assert_value_error(convert_time, -10, "s", "min")
assert_value_error(convert_temperature, -1, "K", "C")
assert_value_error(convert_temperature, 10, "xyz", "m")

print("Semua assert di test_converter.py LULUS 100%!")