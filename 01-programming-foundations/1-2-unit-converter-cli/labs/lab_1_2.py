import math
def is_leap_year(year: int) -> bool:
    if year <= 0:
        return False
    elif year % 400 == 0:
        return True
    elif year % 100 == 0:
        return False
    elif year % 4 == 0:
        return True
    else:
        return False

assert is_leap_year(2000) == True
assert is_leap_year(1900) == False
assert is_leap_year(2024) == True
assert is_leap_year(2023) == False
print("Soal 1 LULUS semua assert!")

def c_to_f(c: float) -> float:
    return c * 9 / 5 + 32

def f_to_c(f: float) -> float:
    return (f - 32) * 5 / 9

assert math.isclose(c_to_f(0), 32.0)
assert math.isclose(c_to_f(100), 212.0)
assert math.isclose(c_to_f(-40), -40.0)
assert math.isclose(f_to_c(32), 0.0)
assert math.isclose(f_to_c(-40), -40.0)
print ("Soal 2 LULUS semua assert!")

def sum_multiples(limit: int, a: int, b: int) -> int:
    total = 0
    for n in range(1,limit):
        if n % a == 0 or n % b == 0:
            total = total + n
    return total

assert sum_multiples(10, 3, 5) == 23
assert sum_multiples(16, 3, 5) == 60
assert sum_multiples(1, 3, 5) == 0
print("Soal 3 LULUS semua assert!")

def count_vowels_and_consonants(text: str) -> tuple[int, int]:
    vokal = 0
    konsonan = 0
    for huruf in text.lower():
        if huruf in "aiueo":
            vokal = vokal + 1
        elif "a" <= huruf <= "z":
            konsonan = konsonan + 1
    return (vokal, konsonan)

assert count_vowels_and_consonants("Halo, AI 2026!") == (4, 2)
assert count_vowels_and_consonants("Python") == (1, 5)
assert count_vowels_and_consonants("12345 !!!") == (0, 0)
print("Soal 4 LULUS semua assert!")

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    limit = int(n ** 0.5)
    for divisor in range(2, limit + 1):
        if n % divisor == 0:
            return False
    return True

assert is_prime(1) == False
assert is_prime(2) == True
assert is_prime(9) == False
assert is_prime(97) == True
assert is_prime(0.5) == False
print("Soal 5 LULUS semua assert!")

def format_duration(total_seconds: int) -> str:
    hours = total_seconds // 3600
    remaining = total_seconds % 3600
    minutes = remaining // 60
    seconds = remaining % 60
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"

assert format_duration(3661) == "01:01:01"
assert format_duration(0) == "00:00:00"
assert format_duration(59) == "00:00:59"
assert format_duration(3600) == "01:00:00"
print("Soal 6 LULUS semua assert!")