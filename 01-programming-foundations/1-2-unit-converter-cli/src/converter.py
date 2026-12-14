import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.formulas import (
    convert_length,
    convert_mass,
    convert_temperature,
    convert_time,
)


def main() -> None:
    """Run the interactive Unit Converter CLI."""
    while True:
        print("\n=== UNIT CONVERTER CLI ===")
        print("1. Length      (mm, cm, m, km, in, ft, mi)")
        print("2. Mass        (mg, g, kg, lb, oz)")
        print("3. Time        (s, min, hr, day)")
        print("4. Temperature (C, F, K)")
        print("0. Exit")

        choice = input("Choose category (0-4): ").strip()

        if choice == "0":
            print("Goodbye!")
            break

        if choice not in ("1", "2", "3", "4"):
            print("Invalid choice. Please enter 0, 1, 2, 3, or 4.")
            continue

        raw_value = input("Enter value: ").strip()
        from_unit = input("From unit: ").strip()
        to_unit = input("To unit: ").strip()

        try:
            value = float(raw_value)
            if choice == "1":
                result = convert_length(value, from_unit, to_unit)
            elif choice == "2":
                result = convert_mass(value, from_unit, to_unit)
            elif choice == "3":
                result = convert_time(value, from_unit, to_unit)
            else:
                result = convert_temperature(value, from_unit, to_unit)
        except ValueError as err:
            print(f"Error: {err}")
            continue

        print(f"Result: {value} {from_unit} = {result:.4f} {to_unit}")


if __name__ == "__main__":
    main()