# Modul 1.3 — Expense Tracker CLI

> **Fase 1 — Fondasi Pemrograman** · **Minggu 3** · **Lingkungan:** Lokal (Python 3.12 di D:)

**Ringkasan singkat:** Mengelola data transaksi menggunakan struktur data bawaan Python, menyimpannya secara persisten ke CSV/JSON, menangani exception file rusak, dan melatih debugging dengan `pdb`.

**Status:** ⬜ Belum dimulai · _[ubah menjadi 🟡 Sedang dikerjakan / ✅ Selesai setelah lulus]_

---

## Demo / Screenshot

_[isi setelah selesai: tempel screenshot terminal, grafik hasil, atau tautan demo publik di sini]_

---

## Fitur

### Fitur Wajib
- [ ] Tambah, lihat, filter (berdasarkan kategori/bulan), edit, dan hapus catatan pengeluaran.
- [ ] Ringkasan total pengeluaran dan persentase per kategori.
- [ ] Penyimpanan persisten ke file JSON atau CSV serta ekspor laporan CSV.
- [ ] Penanganan error saat file belum ada, kosong, atau formatnya korup (backup otomatis sebelum reset).

### Fitur Tambahan (Opsional)
- _[isi setelah selesai: catat fitur stretch yang berhasil ditambahkan]_

---

## Cara Menjalankan

> Pastikan virtual environment dan file proyek selalu disimpan di drive `D:` agar drive `C:` tetap lega.

```powershell
# 1. Masuk ke folder proyek
cd "D:\LEARN CODING & AI\01-programming-foundations\1-3-expense-tracker-cli"

# 2. Buat dan aktifkan virtual environment di D: (jika modul memakai paket tambahan)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Pasang dependensi (jika sudah ada requirements.txt)
# pip install -r requirements.txt

# 4. Jalankan program utama
python src/tracker.py
```

_[isi setelah selesai: tambahkan variabel `.env` yang dibutuhkan atau tautan notebook Colab jika dijalankan di cloud]_

---

## Struktur Folder

```text
1-3-expense-tracker-cli/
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
| Persistensi data | Data tetap ada setelah program ditutup dan dibuka kembali | _[isi setelah selesai]_ | ⬜ |
| Ketahanan file korup | Program memberi pesan jelas dan tidak kehilangan data valid/crash | _[isi setelah selesai]_ | ⬜ |
| Kasus uji manual | ≥ 10 kasus uji manual terdokumentasi dengan hasil aktual | _[isi setelah selesai]_ | ⬜ |
| Sesi debugging | Dokumentasi minimal 1 bug yang dilacak dengan `pdb` atau debugger IDE | _[isi setelah selesai]_ | ⬜ |

_[isi setelah selesai: sertakan ringkasan pengamatan, tabel perbandingan, atau link grafik di sini]_

---

## Testing

```powershell
python tests/test_tracker.py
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

- CS50P — Exceptions & File I/O
- Dokumentasi resmi Python — modul `csv`, `json`, `pathlib`, dan `pdb`
- Automate the Boring Stuff — Reading and Writing Files
- Rincian lab & rubrik ujian: [SYLLABUS_DETAIL.md](../../SYLLABUS_DETAIL.md)
- Peta jalan fase: [README Fase](../README.md) · [ROADMAP.md](../../ROADMAP.md)
