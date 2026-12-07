import random
angka_rahasia = random.randint(1, 100)
percobaan = 0
print("=== GAME TEBAK ANGKA (1 - 100) ===")

while True:
    teks = input("Masukkan tebakanmu: ")
    try:
        tebakan = int(teks)
    except ValueError:
        print("Harus angka bulat ya! Coba lagi.")
        continue

    percobaan = percobaan + 1

    if tebakan < angka_rahasia:
        print("Terlalu rendah!")
    elif tebakan > angka_rahasia:
        print("Terlalu tinggi!")
    else:
        print(f"Benar! Kamu menang dalam {percobaan} percobaan.")
        break