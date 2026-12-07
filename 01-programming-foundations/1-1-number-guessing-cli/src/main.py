import random
skor_terbaik = None

while True:
    print("=== GAME TEBAK ANGKA ===")
    print("1. Mudah (1 - 50, 8 nyawa)")
    print("2. Sedang (1 - 100, 9 nyawa)")
    print("3. Sulit (1 - 500, 10 nyawa)")

    while True:
        pilihan = input("Pilih tingkat kesulitan (1/2/3): ").strip()
        if pilihan == "1":
            batas_atas = 50
            maks_percobaan = 8
            break
        elif pilihan == "2":
            batas_atas = 100
            maks_percobaan = 9
            break
        elif pilihan == "3":
            batas_atas = 500
            maks_percobaan = 10
            break
        else:
            print("Pilihan tidak valid! Ketik 1, 2, atau 3.")

    angka_rahasia = random.randint(1, batas_atas)
    percobaan = 0
    menang = False

    while percobaan < maks_percobaan:
        sisa = maks_percobaan - percobaan
        teks = input(f"[Sisa nyawa: {sisa}] Tebak angka (1-{batas_atas}): ")

        try:
            tebakan = int(teks)
        except ValueError:
            print(f"Angka harus bulat ya! Nyawa tidak berkurang.")
            continue

        if tebakan < 1 or tebakan > batas_atas:
            print(f"Angka harus antara 1 sampai {batas_atas}! Nyawa tidak berkurang.")
            continue

        percobaan = percobaan + 1

        if tebakan < angka_rahasia:
            print("Terlalu rendah!")
        elif tebakan > angka_rahasia:
            print("Terlalu tinggi!")
        else:
            print(f"Benar! Kamu Menang dalam {percobaan} percobaan.")
            menang = True
            if skor_terbaik is None or percobaan < skor_terbaik:
                skor_terbaik = percobaan
                print(f"Rekor baru! Skor terbaik: {skor_terbaik} percobaan.")
            else:
                print(f"Skor terbaik sesi ini: {skor_terbaik} percobaan.")
            break

    if menang == False:
        print(f"Gamer Over! Angka rahasianya adalah {angka_rahasia}.")


    lagi = input("\nMau main lagi? (y/n): ").strip().lower()
    if lagi != "y":
        print(f"Terima kasih sudah bermain!")
        break