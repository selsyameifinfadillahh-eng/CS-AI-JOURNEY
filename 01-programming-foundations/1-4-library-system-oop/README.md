# Modul 1.4 — Library System OOP

> **Fase 1 — Fondasi Pemrograman** · **Minggu 4** · **Lingkungan:** Lokal (Python 3.12 + venv di D:)

**Ringkasan singkat:** Merancang aplikasi modular berbasis Object-Oriented Programming (OOP) dengan virtual environment terisolasi di drive D:, unit testing otomatis memakai `pytest`, dan linting memakai `ruff`.

**Status:** ⬜ Belum dimulai · _[ubah menjadi 🟡 Sedang dikerjakan / ✅ Selesai setelah lulus]_

---

## Demo / Screenshot

_[isi setelah selesai: tempel screenshot terminal, grafik hasil, atau tautan demo publik di sini]_

---

## Fitur

### Fitur Wajib
- [ ] Model domain OOP: `Book`, `Member`, `Loan`, dan `Library` yang dipisah dalam paket `src/`.
- [ ] Aturan bisnis: batas maksimal peminjaman per anggota, pengecekan stok, dan perhitungan denda keterlambatan.
- [ ] Persistensi katalog dan status peminjaman ke JSON.
- [ ] Konfigurasi `requirements.txt` / `pyproject.toml`, suite `pytest`, dan aturan linting `ruff`.

### Fitur Tambahan (Opsional)
- _[isi setelah selesai: catat fitur stretch yang berhasil ditambahkan]_

---

## Cara Menjalankan

> Pastikan virtual environment dan file proyek selalu disimpan di drive `D:` agar drive `C:` tetap lega.

```powershell
# 1. Masuk ke folder proyek
cd "D:\LEARN CODING & AI\01-programming-foundations\1-4-library-system-oop"

# 2. Buat dan aktifkan virtual environment di D: (jika modul memakai paket tambahan)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Pasang dependensi (jika sudah ada requirements.txt)
# pip install -r requirements.txt

# 4. Jalankan program utama
python -m src.cli
```

_[isi setelah selesai: tambahkan variabel `.env` yang dibutuhkan atau tautan notebook Colab jika dijalankan di cloud]_

---

## Struktur Folder

```text
1-4-library-system-oop/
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
| Test coverage (`pytest-cov`) | ≥ 80% pada folder `src/` | _[isi setelah selesai]_ | ⬜ |
| Linting (`ruff check`) | 0 error dan 0 warning | _[isi setelah selesai]_ | ⬜ |
| Modularitas | Dipisah minimal ke 3 modul Python yang saling mengimpor bersih | _[isi setelah selesai]_ | ⬜ |
| Semua unit test | 100% lulus (`pytest -v`) | _[isi setelah selesai]_ | ⬜ |

_[isi setelah selesai: sertakan ringkasan pengamatan, tabel perbandingan, atau link grafik di sini]_

---

## Testing

```powershell
pytest --cov=src --cov-report=term-missing -v
ruff check src tests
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

- CS50P — Object-Oriented Programming & Unit Tests
- Dokumentasi resmi `pytest` dan `pytest-cov`
- Dokumentasi resmi `ruff` (Astral)
- Rincian lab & rubrik ujian: [SYLLABUS_DETAIL.md](../../SYLLABUS_DETAIL.md)
- Peta jalan fase: [README Fase](../README.md) · [ROADMAP.md](../../ROADMAP.md)
