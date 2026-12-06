# Modul 1.5 — Log Analyzer CLI

> **Fase 1 — Fondasi Pemrograman** · **Minggu 5** · **Lingkungan:** Lokal (Git Bash) + GitHub Codespaces (Linux asli)

**Ringkasan singkat:** Membangun utilitas CLI profesional untuk menganalisis file log server berukuran besar secara cepat, disertai shell script otomasi, alur Pull Request Git, dan CI GitHub Actions.

**Status:** ⬜ Belum dimulai · _[ubah menjadi 🟡 Sedang dikerjakan / ✅ Selesai setelah lulus]_

---

## Demo / Screenshot

_[isi setelah selesai: tempel screenshot terminal, grafik hasil, atau tautan demo publik di sini]_

---

## Fitur

### Fitur Wajib
- [ ] Antarmuka argumen lengkap menggunakan `argparse` (filter level log, rentang waktu, top-N endpoint/IP, format output JSON/teks).
- [ ] Membaca file secara streaming (baris per baris) agar hemat RAM pada laptop 4 GB.
- [ ] Skrip Bash helper di Codespaces untuk membangkitkan log sintetis 100.000 baris dan menjalankan analisis.
- [ ] Workflow GitHub Actions yang menjalankan `pytest` dan `ruff check` otomatis pada setiap Pull Request.

### Fitur Tambahan (Opsional)
- _[isi setelah selesai: catat fitur stretch yang berhasil ditambahkan]_

---

## Cara Menjalankan

> Pastikan virtual environment dan file proyek selalu disimpan di drive `D:` agar drive `C:` tetap lega.

```powershell
# 1. Masuk ke folder proyek
cd "D:\LEARN CODING & AI\01-programming-foundations\1-5-log-analyzer-cli"

# 2. Buat dan aktifkan virtual environment di D: (jika modul memakai paket tambahan)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Pasang dependensi (jika sudah ada requirements.txt)
# pip install -r requirements.txt

# 4. Jalankan program utama
python src/log_analyzer.py --input sample.log --top 10 --level ERROR
```

_[isi setelah selesai: tambahkan variabel `.env` yang dibutuhkan atau tautan notebook Colab jika dijalankan di cloud]_

---

## Struktur Folder

```text
1-5-log-analyzer-cli/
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
| Antarmuka CLI | Menggunakan `argparse` dengan `--help` lengkap | _[isi setelah selesai]_ | ⬜ |
| Performa 100k baris | Waktu pemrosesan < 5 detik dengan penggunaan memori streaming | _[isi setelah selesai]_ | ⬜ |
| GitHub Actions CI | Status hijau pada branch `main` | _[isi setelah selesai]_ | ⬜ |
| Alur Git kolaboratif | Minimal 1 Pull Request di-merge dari feature branch | _[isi setelah selesai]_ | ⬜ |

_[isi setelah selesai: sertakan ringkasan pengamatan, tabel perbandingan, atau link grafik di sini]_

---

## Testing

```powershell
pytest -v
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

- MIT The Missing Semester of Your CS Education — Shell Tools & Version Control
- Pro Git Book — Bab 3 (Git Branching)
- Dokumentasi resmi GitHub Actions & Python `argparse`
- Rincian lab & rubrik ujian: [SYLLABUS_DETAIL.md](../../SYLLABUS_DETAIL.md)
- Peta jalan fase: [README Fase](../README.md) · [ROADMAP.md](../../ROADMAP.md)
