# Modul 2.4 — Bookstore Relational Database

> **Fase 2 — Inti Ilmu Komputer (Core CS)** · **Minggu 9** · **Lingkungan:** Lokal (Python 3.12 + `sqlite3` bawaan di D:)

**Ringkasan singkat:** Merancang skema basis data relasional ternormalisasi (3NF) di SQLite, menulis query analitis tingkat lanjut, membuktikan dampak indeks dengan `EXPLAIN QUERY PLAN`, dan menjaga atomisitas transaksi.

**Status:** ⬜ Belum dimulai · _[ubah menjadi 🟡 Sedang dikerjakan / ✅ Selesai setelah lulus]_

---

## Demo / Screenshot

_[isi setelah selesai: tempel screenshot terminal, grafik hasil, atau tautan demo publik di sini]_

---

## Fitur

### Fitur Wajib
- [ ] Diagram ER (Mermaid) dan skema DDL 3NF dengan minimal 5 tabel (misal `authors`, `books`, `customers`, `orders`, `order_items`, `categories`) lengkap dengan `PRIMARY KEY`, `FOREIGN KEY`, `CHECK`, dan `UNIQUE`.
- [ ] Skrip seeding data sintetis realistis (minimal 50.000 baris transaksi agar efek index terukur).
- [ ] 15 query SQL bermakna mencakup `JOIN`, `GROUP BY`/`HAVING`, subquery/CTE, dan window functions (`RANK`, `SUM OVER`).
- [ ] Eksperimen transaksi `COMMIT`/`ROLLBACK` (pembelian stok) serta perbandingan `EXPLAIN QUERY PLAN` dan waktu eksekusi sebelum vs sesudah index.

### Fitur Tambahan (Opsional)
- _[isi setelah selesai: catat fitur stretch yang berhasil ditambahkan]_

---

## Cara Menjalankan

> Pastikan virtual environment dan file proyek selalu disimpan di drive `D:` agar drive `C:` tetap lega.

```powershell
# 1. Masuk ke folder proyek
cd "D:\LEARN CODING & AI\02-core-cs\2-4-bookstore-database"

# 2. Buat dan aktifkan virtual environment di D: (jika modul memakai paket tambahan)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Pasang dependensi (jika sudah ada requirements.txt)
# pip install -r requirements.txt

# 4. Jalankan program utama
python src/seed_and_analyze.py
```

_[isi setelah selesai: tambahkan variabel `.env` yang dibutuhkan atau tautan notebook Colab jika dijalankan di cloud]_

---

## Struktur Folder

```text
2-4-bookstore-database/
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
| Skema normalisasi | 3NF dengan ≥ 5 tabel dan constraint referensial aktif (`PRAGMA foreign_keys = ON`) | _[isi setelah selesai]_ | ⬜ |
| Koleksi query SQL | 15 query terdokumentasi dan teruji | _[isi setelah selesai]_ | ⬜ |
| Analisis index | Bukti `EXPLAIN QUERY PLAN` (SCAN vs SEARCH) & durasi sebelum/sesudah index | _[isi setelah selesai]_ | ⬜ |

_[isi setelah selesai: sertakan ringkasan pengamatan, tabel perbandingan, atau link grafik di sini]_

---

## Testing

```powershell
pytest -v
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

- SQLBolt — Interactive SQL Lessons
- CMU 15-445 Database Systems (pengantar model relasional, indexing, transaksi)
- Dokumentasi resmi SQLite — Query Planning & Window Functions
- Rincian lab & rubrik ujian: [SYLLABUS_DETAIL.md](../../SYLLABUS_DETAIL.md)
- Peta jalan fase: [README Fase](../README.md) · [ROADMAP.md](../../ROADMAP.md)
