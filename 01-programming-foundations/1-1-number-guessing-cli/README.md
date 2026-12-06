# Modul 1.1 — Number Guessing CLI

> **Fase 1 — Fondasi Pemrograman** · **Minggu 1** · **Lingkungan:** Lokal (Python 3.12 + Git Bash di D:)

**Ringkasan singkat:** Membangun game tebak angka berbasis terminal sebagai program Python pertama yang terstruktur, tahan terhadap input tidak valid, serta terkelola dengan alur Git & GitHub yang benar.

**Status:** ⬜ Belum dimulai · _[ubah menjadi 🟡 Sedang dikerjakan / ✅ Selesai setelah lulus]_

---

## Demo / Screenshot

_[isi setelah selesai: tempel screenshot terminal, grafik hasil, atau tautan demo publik di sini]_

---

## Fitur

### Fitur Wajib
- [ ] Menghasilkan angka acak dalam rentang yang dipilih (tingkat kesulitan: mudah, sedang, sulit).
- [ ] Menampilkan petunjuk terlalu besar / terlalu kecil serta sisa percobaan.
- [ ] Menangani input non-angka dan angka di luar rentang tanpa crash.
- [ ] Menyimpan skor terbaik (percobaan tersedikit) selama sesi bermain dan opsi main ulang.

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
├── requirements.txt       # _[buat saat mulai modul]_
├── src/
│   └── .gitkeep
├── tests/
│   └── .gitkeep
└── labs/
    └── .gitkeep
```

---

## Hasil & Metrik

| Metrik | Target Wajib | Hasil Aktual | Status |
|---|---|---|---|
| Game berjalan end-to-end | Dapat dimainkan dari awal sampai menang/kalah & main ulang | _[isi setelah selesai]_ | ⬜ |
| Validasi input non-angka | Tidak crash saat diberi huruf, simbol, atau string kosong | _[isi setelah selesai]_ | ⬜ |
| Riwayat commit Git | ≥ 5 commit bermakna dengan pesan yang jelas | _[isi setelah selesai]_ | ⬜ |
| Publikasi GitHub | Sudah ter-push ke repositori remote di GitHub | _[isi setelah selesai]_ | ⬜ |

_[isi setelah selesai: sertakan ringkasan pengamatan, tabel perbandingan, atau link grafik di sini]_

---

## Testing

```powershell
python -m unittest discover -s tests  # atau jalankan skenario uji manual di bawah
```

_[isi setelah selesai: tempel ringkasan output tes / coverage terakhir]_

---

## Apa yang Saya Pelajari

- _[isi setelah selesai: 3–5 poin konsep paling penting yang baru benar-benar dipahami saat membangun proyek ini]_

---

## Tantangan & Solusi

| Tantangan / Bug | Penyebab Akar | Solusi yang Diterapkan |
|---|---|---|
| _[isi setelah selesai]_ | _[isi setelah selesai]_ | _[isi setelah selesai]_ |

---

## Referensi

- CS50's Introduction to Programming with Python (CS50P) — Lecture 0–1
- Dokumentasi resmi Python 3.12 — modul `random`
- Pro Git Book — Bab 1–2 (Getting Started & Git Basics)
- Rincian lab & rubrik ujian: [SYLLABUS_DETAIL.md](../../SYLLABUS_DETAIL.md)
- Peta jalan fase: [README Fase](../README.md) · [ROADMAP.md](../../ROADMAP.md)
