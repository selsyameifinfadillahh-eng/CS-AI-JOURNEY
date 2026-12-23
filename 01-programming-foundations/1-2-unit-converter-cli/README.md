# Modul 1.2 — Unit Converter CLI

> **Fase 1 — Fondasi Pemrograman** · **Minggu 2** · **Lingkungan:** Lokal (Python 3.12 di D:)

**Ringkasan singkat:** Menerapkan variabel, tipe data, percabangan, perulangan, dan dekomposisi fungsi yang bersih untuk aplikasi konversi satuan multi-kategori di terminal.

**Status:** ✅ Selesai

---

## Demo CLI

```text
=== UNIT CONVERTER CLI ===
1. Length (mm, cm, m, km, in, ft, mi)
2. Mass (mg, g, kg, lb, oz)
3. Time (s, min, hr, day)
4. Temperature (C, F, K)
0. Exit
Choose category (0-4): 1
Enter value: 5
From unit: km
To unit: m
Result: 5.0 km = 5000.0000 m

Choose category (0-4): 4
Enter value: -40
From unit: C
To unit: F
Result: -40.0 C = -40.0000 F

Choose category (0-4): 0
Goodbye!
```

---

## Fitur

### Fitur Wajib
- [x] Mendukung minimal 4 kategori konversi: panjang, berat/massa, suhu, dan waktu.
- [x] Menu interaktif berbasis loop hingga pengguna memilih keluar (`0`).
- [x] Setiap rumus konversi dipisah ke fungsi murni dengan docstring dan type hint di `src/formulas.py`.
- [x] Skrip self-check berbasis `assert` dan `math.isclose` di `tests/test_converter.py` untuk menguji kasus normal dan kasus batas (termasuk suhu negatif dan di bawah nol mutlak `0 K`).

### Daftar Satuan yang Didukung & Kasus Batas
| Kategori | Satuan yang Didukung | Validasi / Kasus Batas |
|---|---|---|
| **Length** | `mm`, `cm`, `m`, `km`, `in`, `ft`, `mi` | Menolak nilai negatif (`ValueError`) |
| **Mass** | `mg`, `g`, `kg`, `lb`, `oz` | Menolak nilai negatif (`ValueError`) |
| **Time** | `s`, `min`, `hr`, `day` | Menolak nilai negatif (`ValueError`) |
| **Temperature** | `C`, `F`, `K` | Mendukung suhu negatif (`-40 C == -40 F`, `-273.15 C == 0 K`), menolak di bawah `0 K` (`-273.15 C`) |

---

## Cara Menjalankan

> Proyek dijalankan secara lokal dengan Python 3.12 di drive `D:` tanpa dependensi eksternal (hanya standard library `math`, `sys`, `pathlib`).

```powershell
# 1. Masuk ke folder proyek
cd "D:\LEARN CODING & AI\01-programming-foundations\1-2-unit-converter-cli"

# 2. Jalankan program utama
python src/converter.py

# 3. Jalankan skrip self-check
python tests/test_converter.py

# 4. Jalankan Coding Lab Modul 1.2
python labs/lab_1_2.py
```

---

## Struktur Folder

```text
1-2-unit-converter-cli/
├── README.md
├── src/
│   ├── formulas.py        # Fungsi konversi murni (Length, Mass, Time, Temperature)
│   └── converter.py       # Antarmuka menu CLI interaktif berbasis while loop
├── tests/
│   └── test_converter.py  # Self-check berbasis assert & math.isclose + edge cases
└── labs/
    └── lab_1_2.py         # 6 latihan Coding Lab Modul 1.2 (semua assert lulus)
```

---

## Hasil & Metrik

| Metrik | Target Wajib | Hasil Aktual | Status |
|---|---|---|---|
| Jumlah kategori konversi | ≥ 4 kategori (panjang, massa, suhu, waktu) | 4 kategori (`Length`, `Mass`, `Time`, `Temperature`) | ✅ |
| Skrip self-check `assert` | 100% assertion lulus tanpa error | 100% lulus (`Semua assert di test_converter.py LULUS 100%!`) | ✅ |
| Akurasi numerik | Selisih hasil ≤ `1e-6` terhadap nilai referensi | Diuji dengan `math.isclose(..., rel_tol=1e-9, abs_tol=1e-9)` | ✅ |
| Kualitas fungsi | Setiap fungsi punya satu tanggung jawab, type hint & docstring | Seluruh fungsi di `src/formulas.py` murni, ber-type hint & ber-docstring | ✅ |

---

## Testing

```powershell
python tests/test_converter.py
```

Output terakhir:
```text
Semua assert di test_converter.py LULUS 100%!
```

---

## Apa yang Saya Pelajari

- Perbedaan fundamental antara `print()` (hanya menampilkan ke layar dan mengembalikan `None`) dan `return` (mengirim nilai balik agar bisa disimpan dan diolah lanjut).
- Mengapa angka desimal (`float`) seperti `0.1 + 0.2 == 0.3` menghasilkan `False` dalam representasi biner dan cara membandingkannya dengan aman menggunakan `math.isclose()`.
- Aturan *truthiness* pada percabangan (`if choice == "y" or "Y":` selalu `True`) serta penulisan kondisi yang benar (`choice == "y" or choice == "Y"`).
- Aturan wilayah pencarian variabel **LEGB** (`Local → Enclosing → Global → Built-in`) dan penyebab `UnboundLocalError` saat mencoba mengubah variabel global langsung di dalam fungsi.
- Pentingnya posisi indentasi yang presisi pada loop `for`/`if` serta penanganan kasus batas (`ZeroDivisionError`, suhu di bawah `0 K`, dan panjang/massa/waktu negatif).

---

## Tantangan & Solusi

| Tantangan / Bug | Penyebab Akar | Solusi yang Diterapkan |
|---|---|---|
| Perbandingan angka desimal gagal dengan `==` | Representasi biner tidak dapat menyimpan `0.1` dan `0.2` secara persis | Menggunakan `math.isclose(..., rel_tol=1e-9, abs_tol=1e-9)` |
| `ModuleNotFoundError: No module named 'src'` saat menjalankan skrip langsung | Folder proyek tidak otomatis masuk ke `sys.path` | Menambahkan root folder proyek lewat `sys.path.insert(0, str(Path(__file__).resolve().parent.parent))` |
| `IndentationError` dan bug perhitungan di dalam loop | Baris di dalam/luar blok `if` dan `for` tidak sejajar | Merapikan spasi indentasi (4 spasi per level) dan menguji langsung kasus batas |

---

## Referensi

- Think Python (Allen Downey) — Bab 1–6
- Automate the Boring Stuff with Python — Bab 1–3
- MIT 6.100L — Functions & Decomposition
- Rincian lab & rubrik ujian: [SYLLABUS_DETAIL.md](../../SYLLABUS_DETAIL.md)
- Peta jalan fase: [README Fase](../README.md) · [ROADMAP.md](../../ROADMAP.md)
