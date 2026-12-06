# Modul 3.2 — Gradient Descent & Optimization Lab

> **Fase 3 — Matematika untuk AI & ML Klasik** · **Minggu 12** · **Lingkungan:** Lokal (Python 3.12 + NumPy & matplotlib di D:)

**Ringkasan singkat:** Mengimplementasikan turunan numerik, gradien analitik, dan variasi Gradient Descent dari nol untuk memvisualisasikan proses optimasi pada fungsi 1D, 2D, dan regresi linear.

**Status:** ⬜ Belum dimulai · _[ubah menjadi 🟡 Sedang dikerjakan / ✅ Selesai setelah lulus]_

---

## Demo / Screenshot

_[isi setelah selesai: tempel screenshot terminal, grafik hasil, atau tautan demo publik di sini]_

---

## Fitur

### Fitur Wajib
- [ ] Modul diferensiasi numerik (central difference) dan pengecek gradien analitik.
- [ ] Implementasi Batch, Mini-batch, dan Stochastic Gradient Descent (plus Momentum opsional) dari nol.
- [ ] Regresi linear multivariat dengan MSE loss dibandingkan terhadap solusi closed-form Normal Equation.
- [ ] Plot kurva loss dan lintasan kontur untuk 3 learning rate (terlalu kecil, optimal, terlalu besar/divergen).

### Fitur Tambahan (Opsional)
- _[isi setelah selesai: catat fitur stretch yang berhasil ditambahkan]_

---

## Cara Menjalankan

> Pastikan virtual environment dan file proyek selalu disimpan di drive `D:` agar drive `C:` tetap lega.

```powershell
# 1. Masuk ke folder proyek
cd "D:\LEARN CODING & AI\03-math-and-classical-ml\3-2-gradient-descent-lab"

# 2. Buat dan aktifkan virtual environment di D: (jika modul memakai paket tambahan)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Pasang dependensi (jika sudah ada requirements.txt)
# pip install -r requirements.txt

# 4. Jalankan program utama
python src/run_experiments.py
```

_[isi setelah selesai: tambahkan variabel `.env` yang dibutuhkan atau tautan notebook Colab jika dijalankan di cloud]_

---

## Struktur Folder

```text
3-2-gradient-descent-lab/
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
| Konvergensi vs closed-form | Selisih parameter `w, b` ≤ `1e-3` dari solusi Normal Equation | _[isi setelah selesai]_ | ⬜ |
| Eksperimen learning rate | Plot loss untuk minimal 3 learning rate disertai analisis | _[isi setelah selesai]_ | ⬜ |
| Gradient check | Selisih gradien analitik vs numerik < `1e-6` | _[isi setelah selesai]_ | ⬜ |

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

- 3Blue1Brown — Essence of Calculus
- Mathematics for Machine Learning (Deisenroth) — Bab 5 & 7
- Stanford CS229 Lecture Notes — Linear Regression & Gradient Descent
- Rincian lab & rubrik ujian: [SYLLABUS_DETAIL.md](../../SYLLABUS_DETAIL.md)
- Peta jalan fase: [README Fase](../README.md) · [ROADMAP.md](../../ROADMAP.md)
