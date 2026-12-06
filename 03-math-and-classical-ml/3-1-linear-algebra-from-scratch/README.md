# Modul 3.1 — Linear Algebra from Scratch

> **Fase 3 — Matematika untuk AI & ML Klasik** · **Minggu 11** · **Lingkungan:** Lokal (Python 3.12 + NumPy & matplotlib di D:)

**Ringkasan singkat:** Membangun kelas `Vector` dan `Matrix` dalam Python murni untuk memahami operasi aljabar linear di balik NumPy dan machine learning, lengkap dengan visualisasi transformasi geometri 2D.

**Status:** ⬜ Belum dimulai · _[ubah menjadi 🟡 Sedang dikerjakan / ✅ Selesai setelah lulus]_

---

## Demo / Screenshot

_[isi setelah selesai: tempel screenshot terminal, grafik hasil, atau tautan demo publik di sini]_

---

## Fitur

### Fitur Wajib
- [ ] Operasi vektor: penjumlahan, perkalian skalar, dot product, norm (L1/L2), cosine similarity, dan proyeksi.
- [ ] Operasi matriks: transpose, perkalian matriks (`@`), determinan, eliminasi Gauss-Jordan, penyelesaian `Ax = b`, dan invers matriks.
- [ ] Validasi otomatis terhadap `numpy` pada matriks dan vektor acak berbagai ukuran.
- [ ] Visualisasi transformasi linear 2D (rotasi, scaling, shear, refleksi) dan ilustrasi arah eigenvector.

### Fitur Tambahan (Opsional)
- _[isi setelah selesai: catat fitur stretch yang berhasil ditambahkan]_

---

## Cara Menjalankan

> Pastikan virtual environment dan file proyek selalu disimpan di drive `D:` agar drive `C:` tetap lega.

```powershell
# 1. Masuk ke folder proyek
cd "D:\LEARN CODING & AI\03-math-and-classical-ml\3-1-linear-algebra-from-scratch"

# 2. Buat dan aktifkan virtual environment di D: (jika modul memakai paket tambahan)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Pasang dependensi (jika sudah ada requirements.txt)
# pip install -r requirements.txt

# 4. Jalankan program utama
python src/visualize_transforms.py
```

_[isi setelah selesai: tambahkan variabel `.env` yang dibutuhkan atau tautan notebook Colab jika dijalankan di cloud]_

---

## Struktur Folder

```text
3-1-linear-algebra-from-scratch/
├── README.md
├── requirements.txt       # _[buat saat mulai modul]_
├── src/
│   └── .gitkeep
├── tests/
│   └── .gitkeep
├── labs/
│   └── .gitkeep
├── notebooks/
│   └── .gitkeep
└── data/
    └── .gitkeep
```

---

## Hasil & Metrik

| Metrik | Target Wajib | Hasil Aktual | Status |
|---|---|---|---|
| Akurasi vs NumPy | Selisih absolut ≤ `1e-9` pada uji matriks acak | _[isi setelah selesai]_ | ⬜ |
| Visualisasi 2D | Minimal 4 plot transformasi linear 2D tersimpan & dijelaskan | _[isi setelah selesai]_ | ⬜ |
| Benchmark kecepatan | Perbandingan waktu matmul Python murni vs `np.matmul` | _[isi setelah selesai]_ | ⬜ |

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

- 3Blue1Brown — Essence of Linear Algebra
- Mathematics for Machine Learning (Deisenroth) — Bab 2–4
- Dokumentasi resmi NumPy — Linear algebra (`numpy.linalg`)
- Rincian lab & rubrik ujian: [SYLLABUS_DETAIL.md](../../SYLLABUS_DETAIL.md)
- Peta jalan fase: [README Fase](../README.md) · [ROADMAP.md](../../ROADMAP.md)
