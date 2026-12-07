def greet_user(name: str, birth_year:int, current_year: int) -> str:
    clean_name = name.strip()
    umur = current_year - birth_year
    return f"Halo {clean_name}, umurmu sekitar {umur} tahun."
print(greet_user("  Aan ", 2000, 2026))
def classify_temperature(celsius: float) -> str:
    if celsius <= 0:
        return "beku"
    elif celsius <= 20:
        return "sejuk"
    elif celsius <= 30:
        return "hangat"
    else:
        return "panas"
print(classify_temperature(0))
print(classify_temperature(20))
print(classify_temperature(25.5))
print(classify_temperature(35))
def parse_positive_int(raw: str) -> int | None:
    try:
        angka = int(raw)
    except ValueError:
        return None

    if angka <= 0:
        return None
    return angka
print(parse_positive_int("42"))
print(parse_positive_int("-3"))
print(parse_positive_int("0"))
print(parse_positive_int("abc"))
print(parse_positive_int("3.5"))

def compare_guess(secret: int, guess: int) -> str:
    if guess == secret:
        return "benar"
    elif guess < secret:
        return "rendah"
    elif guess > secret:
        return "tinggi"
print(compare_guess(50,20))
print(compare_guess(50, 80))
print(compare_guess(50,50))

def max_binary_guesses(low: int, high: int) -> int:
    sisa = high - low + 1
    tebakan = 0

    while sisa > 0:
        sisa = sisa // 2
        tebakan = tebakan + 1

    return tebakan

print(max_binary_guesses(1, 100))
print(max_binary_guesses(1, 1))
print(max_binary_guesses(1, 50))
print(max_binary_guesses(1, 500))