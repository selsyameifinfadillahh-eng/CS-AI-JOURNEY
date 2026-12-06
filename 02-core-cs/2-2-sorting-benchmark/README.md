# Modul 2.2 — Sorting Benchmark & Tree/Hash Toolkit

> **Fase 2 — Inti Ilmu Komputer (Core CS)** · **Minggu 7** · **Lingkungan:** Lokal (Python 3.12 + matplotlib di D:)

**Ringkasan singkat:** Membangun 6 algoritma sorting, struktur hash table/BST/min-heap dari nol, lalu membandingkan kinerja sorting pada variasi distribusi data dan ukuran input.

**Status:** ⬜ Belum dimulai · _[ubah menjadi 🟡 Sedang dikerjakan / ✅ Selesai setelah lulus]_

---

## Demo / Screenshot

_[isi setelah selesai: tempel screenshot terminal, grafik hasil, atau tautan demo publik di sini]_

---

## Fitur

### Fitur Wajib
- [ ] Implementasi 6 algoritma sorting tanpa `sorted()`/`.sort()`: Bubble, Insertion, Selection, Merge, Quick (dengan pilihan pivot aman), dan Heap Sort.
- [ ] Implementasi pendukung: `BinarySearch`, `HashTable` (separate chaining), `BST`, dan `MinHeap`.
- [ ] Benchmark pada `n = 10², 10³, 10⁴, 10⁵` (dengan batas waktu/pengecualian terukur untuk algoritma `O(n²)` di `10⁵` jika terlalu lama, tetap diukur & dijelaskan).
- [ ] Uji pada 3 jenis data: acak, hampir terurut, dan terurut terbalik.

### Fitur Tambahan (Opsional)
- _[isi setelah selesai: catat fitur stretch yang berhasil ditambahkan]_

---

## Cara Menjalankan

> Pastikan virtual environment dan file proyek selalu disimpan di drive `D:` agar drive `C:` tetap lega.

```powershell
# 1. Masuk ke folder proyek
cd "D:\LEARN CODING & AI\02-core-cs\2-2-sorting-benchmark"

# 2. Buat dan aktifkan virtual environment di D: (jika modul memakai paket tambahan)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Pasang dependensi (jika sudah ada requirements.txt)
# pip install -r requirements.txt

# 4. Jalankan program utama
python src/run_benchmark.py
```

_[isi setelah selesai: tambahkan variabel `.env` yang dibutuhkan atau tautan notebook Colab jika dijalankan di cloud]_

---

## Struktur Folder

```text
2-2-sorting-benchmark/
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
| Jumlah algoritma | 6 algoritma sorting terimplementasi dari nol dan terverifikasi benar | _[isi setelah selesai]_ | ⬜ |
| Rentang benchmark | `n = 10²` sampai `10⁵` pada data acak, terurut, dan terbalik | _[isi setelah selesai]_ | ⬜ |
| Grafik & analisis | Plot skala linier & log-log beserta analisis kapan tiap algoritma unggul | _[isi setelah selesai]_ | ⬜ |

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

- Grokking Algorithms — Bab 3–5
- MIT 6.006 — Sorting, Hashing, Trees, and Heaps
- CLRS (Introduction to Algorithms) — Bagian II (Sorting and Order Statistics)
- Rincian lab & rubrik ujian: [SYLLABUS_DETAIL.md](../../SYLLABUS_DETAIL.md)
- Peta jalan fase: [README Fase](../README.md) · [ROADMAP.md](../../ROADMAP.md)
