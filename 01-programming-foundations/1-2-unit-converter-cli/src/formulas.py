LENGTH_TO_METERS = {
    "mm": 0.001,
    "cm": 0.01,
    "m": 1.0,
    "km": 1000.0,
    "in": 0.0254,
    "ft": 0.3048,
    "mi": 1609.344,
}

MASS_TO_GRAM = {
    "mg": 0.001,
    "g": 1.0,
    "kg": 1000.0,
    "lb": 453.59237,
    "oz": 28.349523125,
}

def convert_length(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a non-negative length value between support units."""
    if value < 0:
        raise ValueError("Length cannot be negatife.")
    if from_unit not in LENGTH_TO_METERS or to_unit not in LENGTH_TO_METERS:
        raise ValueError("Unsupported length unit.")
    meters = value * LENGTH_TO_METERS[from_unit]
    return meters / LENGTH_TO_METERS[to_unit]

def convert_mass(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a non-negative mass value between supported units."""
    if value < 0:
        raise ValueError("Mass cannot be negative.")
    if from_unit not in MASS_TO_GRAM or to_unit not in MASS_TO_GRAM:
        raise ValueError("Unsupported mass unit.")
    grams = value * MASS_TO_GRAM[from_unit]
    return grams / MASS_TO_GRAM[to_unit]

TIME_TO_SECOND = {
    "s": 1.0,
    "min": 60.0,
    "hr": 3600.0,
    "day": 86400.0,
}

def convert_time(value: float, from_unit: str, to_unit: str) -> float:
    """Convert a non-negative time value between supported units."""
    if value < 0:
        raise ValueError("Time cannot be negatife.")
    if from_unit not in TIME_TO_SECOND or to_unit not in TIME_TO_SECOND:
        raise ValueError("Unsupported time unit.")
    second = value * TIME_TO_SECOND[from_unit]
    return second / TIME_TO_SECOND[to_unit]

def convert_temperature(value: float, from_unit: str, to_unit: str) -> float:
    """Convert temperature between C, F, and K (rejects below 0 K)."""
    src = from_unit.upper()
    dst = to_unit.upper()
    if src not in ("C", "F", "K") or dst not in ("C", "F", "K"):
        raise ValueError("Unsupported temperature unit.")

    if src == "C":
        celsius = value
    elif src == "F":
        celsius = (value - 32) * 5 / 9
    else:
        celsius = value - 273.15
    
    if celsius < -273.15 - 1e-9:
        raise ValueError("Temperature cannot be below 0 K (-273.15 C).")

    if dst == "C":
        return celsius
    elif dst == "F":
        return celsius * 9 / 5 + 32
    else:
        return celsius + 273.15