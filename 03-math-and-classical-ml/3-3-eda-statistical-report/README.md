# Modul 3.3 — EDA & Statistical Inference Report

> **Fase 3 — Matematika untuk AI & ML Klasik** · **Minggu 13** · **Lingkungan:** Lokal (Python 3.12 + pandas di D:, dataset < 50 MB) atau Google Colab

**Ringkasan singkat:** Melakukan Exploratory Data Analysis (EDA) dan inferensi statistik yang ketat pada dataset nyata menggunakan `pandas`, `scipy.stats`, dan visualisasi yang informatif.

**Status:** ⬜ Belum dimulai · _[ubah menjadi 🟡 Sedang dikerjakan / ✅ Selesai setelah lulus]_

---

## Demo / Screenshot

_[isi setelah selesai: tempel screenshot terminal, grafik hasil, atau tautan demo publik di sini]_

---

## Fitur

### Fitur Wajib
- [ ] Pembersihan data terdokumentasi: missing values, duplikat, tipe data, dan outlier.
- [ ] Visualisasi distribusi, korelasi, dan perbandingan antar kelompok yang rapi dan mudah dibaca.
- [ ] Minimal 3 uji hipotesis formal (t-test / Mann-Whitney / chi-square) lengkap dengan `H0`, `H1`, asumsi, `p-value`, dan effect size.
- [ ] Perhitungan confidence interval 95% (analitik dan bootstrap) serta simulasi Central Limit Theorem.

### Fitur Tambahan (Opsional)
- _[isi setelah selesai: catat fitur stretch yang berhasil ditambahkan]_

---

## Cara Menjalankan

> Pastikan virtual environment dan file proyek selalu disimpan di drive `D:` agar drive `C:` tetap lega.

```powershell
# 1. Masuk ke folder proyek
cd "D:\LEARN CODING & AI\03-math-and-classical-ml\3-3-eda-statistical-report"

# 2. Buat dan aktifkan virtual environment di D: (jika modul memakai paket tambahan)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Pasang dependensi (jika sudah ada requirements.txt)
# pip install -r requirements.txt

# 4. Jalankan program utama
python src/generate_report.py
```

_[isi setelah selesai: tambahkan variabel `.env` yang dibutuhkan atau tautan notebook Colab jika dijalankan di cloud]_

---

## Struktur Folder

```text
3-3-eda-statistical-report/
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
| Uji hipotesis | ≥ 3 hipotesis diuji lengkap dengan interpretasi praktis (bukan hanya p-value) | _[isi setelah selesai]_ | ⬜ |
| Confidence interval | CI 95% dilaporkan untuk setiap estimasi utama | _[isi setelah selesai]_ | ⬜ |
| Kualitas visualisasi | ≥ 6 grafik berlabel lengkap (judul, sumbu, satuan, legenda) | _[isi setelah selesai]_ | ⬜ |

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

- StatQuest with Josh Starmer — Statistics Fundamentals
- Seeing Theory (Brown University) — Visual Introduction to Probability & Statistics
- An Introduction to Statistical Learning with Python (ISLP) — Bab 1–2
- Rincian lab & rubrik ujian: [SYLLABUS_DETAIL.md](../../SYLLABUS_DETAIL.md)
- Peta jalan fase: [README Fase](../README.md) · [ROADMAP.md](../../ROADMAP.md)
