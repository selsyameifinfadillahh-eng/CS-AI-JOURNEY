# Modul 1.1 — Number Guessing CLI

> **Fase 1 — Fondasi Pemrograman** · **Minggu 1** · **Lingkungan:** Lokal (Python 3.12 + Git Bash di D:)

**Ringkasan singkat:** Membangun game tebak angka berbasis terminal sebagai program Python pertama yang terstruktur, tahan terhadap input tidak valid, serta terkelola dengan alur Git & GitHub yang benar.

**Status:** ✅ Selesai

---

## Demo / Screenshot

_[isi setelah selesai: tempel screenshot terminal, grafik hasil, atau tautan demo publik di sini]_

---

## Fitur

### Fitur Wajib

- [x] Menghasilkan angka acak dalam rentang yang dipilih (tingkat kesulitan: mudah, sedang, sulit).
- [x] Menampilkan petunjuk terlalu besar / terlalu kecil serta sisa percobaan.
- [x] Menangani input non-angka dan angka di luar rentang tanpa crash.
- [x] Menyimpan skor terbaik (percobaan tersedikit) selama sesi bermain dan opsi main ulang.

### Fitur Tambahan (Opsional)

- _[isi setelah selesai: catat fitur stretch yang berhasil ditambahkan]_

---

## Cara Menjalankan

> Pastikan virtual environment dan file proyek selalu disimpan di drive `D:` agar drive `C:` tetap lega.

```powershell
# 1. Masuk ke folder proyek
cd "D:\LEARN CODING & AI\01-programming-foundations\1-1-number-guessing-cli"

# 2. Buat dan aktifkan virtual environment di D: (jika modul memakai paket tambahan)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Pasang dependensi (jika sudah ada requirements.txt)
# pip install -r requirements.txt

# 4. Jalankan program utama
python src/main.py
```

_[isi setelah selesai: tambahkan variabel `.env` yang dibutuhkan atau tautan notebook Colab jika dijalankan di cloud]_

---

## Struktur Folder

```text
1-1-number-guessing-cli/
├── README.md
├── src/
│   └── main.py
├── tests/
│   └── test_logic.py
└── labs/
    ├── halo_age.py
    └── lab_1_1.py
```

---

## Hasil & Metrik

| Metrik                   | Target Wajib                                               | Hasil Aktual                                                       | Status |
| ------------------------ | ---------------------------------------------------------- | ------------------------------------------------------------------ | ------ |
| Game berjalan end-to-end | Dapat dimainkan dari awal sampai menang/kalah & main ulang | Berjalan end-to-end (Mudah 1–50, Sedang 1–100, Sulit 1–500, replay) | ✅      |
| Validasi input non-angka | Tidak crash saat diberi huruf, simbol, atau string kosong  | Ditangani via `parse_guess()` dengan `try/except ValueError`       | ✅      |
| Riwayat commit Git       | ≥ 5 commit bermakna dengan pesan yang jelas                | 6 commit bermakna (lab, v1, v2, v3, unit test, dokumentasi)        | ✅      |
| Publikasi GitHub         | Sudah ter-push ke repositori remote di GitHub              | Ter-push ke repositori `CS-AI-JOURNEY`                             | ✅      |

_[isi setelah selesai: sertakan ringkasan pengamatan, tabel perbandingan, atau link grafik di sini]_

---

## Testing

```powershell
python -m unittest discover -s tests  # atau jalankan skenario uji manual di bawah
```

```text
test_compare_guess (test_logic.TestGameLogic.test_compare_guess) ... ok
test_parse_guess_invalid (test_logic.TestGameLogic.test_parse_guess_invalid) ... ok
test_parse_guess_valid (test_logic.TestGameLogic.test_parse_guess_valid) ... ok

Ran 3 tests in 0.000s — OK
```

---

## Apa yang Saya Pelajari

- Perbedaan file kode `.py` (resep instruksi) vs Terminal (tempat menjalankan `python ...` dan interaksi `input()`).
- Fungsi `input()` selalu mengembalikan `str` sehingga wajib dikonversi dengan `int()` di dalam `try/except ValueError`.
- Alur kontrol Python: fungsi (`def`/`return`), percabangan (`if/elif/else`), operator `and` vs `or`, dan perulangan (`while`, `break`, `continue`).
- Memisahkan logika murni (`parse_guess`, `compare_guess`) dengan guard `if __name__ == "__main__":` agar bisa diuji otomatis memakai `unittest`.
- Alur dasar Git & GitHub (`git add`, `git commit`, `git push`) serta peran `.gitignore`.

---

## Tantangan & Solusi

| Tantangan / Bug                                 | Penyebab Akar                                                        | Solusi yang Diterapkan                                                      |
| ----------------------------------------------- | -------------------------------------------------------------------- | --------------------------------------------------------------------------- |
| `ModuleNotFoundError: No module named 'src'`    | Menjalankan `test_logic.py` langsung dari folder yang salah          | Pindah ke folder `1-1-number-guessing-cli` lalu `python -m unittest discover -s tests` |
| `IndentationError` & kode dobel saat refactor   | Blok kode baru disalin ke tengah kode lama tanpa merapikan `Tab`     | Memisahkan fungsi logika di atas, membungkus game di `def play_game():`, dan memakai `if __name__ == "__main__":` |
| Input huruf/angka luar rentang bikin error      | `input()` bertipe `str` dan tanpa pengecekan rentang                 | Membuat fungsi `parse_guess()` dengan `try/except ValueError` dan cek `< 1 or > max_value` |

---

## Referensi

- CS50's Introduction to Programming with Python (CS50P) — Lecture 0–1
- Dokumentasi resmi Python 3.12 — modul `random`
- Pro Git Book — Bab 1–2 (Getting Started & Git Basics)
- Rincian lab & rubrik ujian: [SYLLABUS_DETAIL.md](../../SYLLABUS_DETAIL.md)
- Peta jalan fase: [README Fase](../README.md) · [ROADMAP.md](../../ROADMAP.md)
