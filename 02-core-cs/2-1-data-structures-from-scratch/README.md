# Modul 2.1 — Data Structures from Scratch

> **Fase 2 — Inti Ilmu Komputer (Core CS)** · **Minggu 6** · **Lingkungan:** Lokal (Python 3.12 + matplotlib di D:)

**Ringkasan singkat:** Mengimplementasikan struktur data linear fundamental dari nol dan membuktikan kompleksitas Big-O secara empiris melalui benchmark serta grafik.

**Status:** ⬜ Belum dimulai · _[ubah menjadi 🟡 Sedang dikerjakan / ✅ Selesai setelah lulus]_

---

## Demo / Screenshot

_[isi setelah selesai: tempel screenshot terminal, grafik hasil, atau tautan demo publik di sini]_

---

## Fitur

### Fitur Wajib
- [ ] Implementasi `DynamicArray` (simulasi kapasitas & resize), `SinglyLinkedList`, `DoublyLinkedList`, `Stack`, dan `Queue` (circular/linked).
- [ ] Operasi lengkap: insert (awal/tengah/akhir), delete, search, peek, iterasi, dan `len()`.
- [ ] Skrip benchmark menggunakan `time.perf_counter()` untuk membandingkan waktu operasi terhadap ukuran input `n`.
- [ ] Grafik perbandingan pertumbuhan empiris vs kurva teoretis `O(1)` dan `O(n)`.

### Fitur Tambahan (Opsional)
- _[isi setelah selesai: catat fitur stretch yang berhasil ditambahkan]_

---

## Cara Menjalankan

> Pastikan virtual environment dan file proyek selalu disimpan di drive `D:` agar drive `C:` tetap lega.

```powershell
# 1. Masuk ke folder proyek
cd "D:\LEARN CODING & AI\02-core-cs\2-1-data-structures-from-scratch"

# 2. Buat dan aktifkan virtual environment di D: (jika modul memakai paket tambahan)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Pasang dependensi (jika sudah ada requirements.txt)
# pip install -r requirements.txt

# 4. Jalankan program utama
python src/benchmark.py
```

_[isi setelah selesai: tambahkan variabel `.env` yang dibutuhkan atau tautan notebook Colab jika dijalankan di cloud]_

---

## Struktur Folder

```text
2-1-data-structures-from-scratch/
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
| Cakupan unit test | Semua operasi dasar & edge case (kosong, 1 elemen, indeks salah) lulus `pytest` | _[isi setelah selesai]_ | ⬜ |
| Plot benchmark empiris | Grafik tersimpan dan memperlihatkan kecocokan dengan Big-O teoretis | _[isi setelah selesai]_ | ⬜ |
| Analisis kompleksitas | Tabel Big-O waktu & ruang untuk tiap metode di README | _[isi setelah selesai]_ | ⬜ |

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

- Grokking Algorithms — Bab 1–2
- MIT 6.006 Introduction to Algorithms — Lecture 1–2
- MIT 6.042J Mathematics for Computer Science (logika, himpunan, induksi)
- Rincian lab & rubrik ujian: [SYLLABUS_DETAIL.md](../../SYLLABUS_DETAIL.md)
- Peta jalan fase: [README Fase](../README.md) · [ROADMAP.md](../../ROADMAP.md)
