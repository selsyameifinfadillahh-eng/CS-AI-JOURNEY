# Modul 3.4 — Supervised ML Pipeline (Scratch + Scikit-Learn)

> **Fase 3 — Matematika untuk AI & ML Klasik** · **Minggu 14** · **Lingkungan:** Lokal (Python 3.12 + scikit-learn di D:) atau Google Colab untuk grid search besar

**Ringkasan singkat:** Membangun Logistic Regression dari nol dengan NumPy lalu membandingkan beberapa model klasifikasi menggunakan `scikit-learn` `Pipeline` bebas data leakage.

**Status:** ⬜ Belum dimulai · _[ubah menjadi 🟡 Sedang dikerjakan / ✅ Selesai setelah lulus]_

---

## Demo / Screenshot

_[isi setelah selesai: tempel screenshot terminal, grafik hasil, atau tautan demo publik di sini]_

---

## Fitur

### Fitur Wajib
- [ ] Implementasi Logistic Regression (sigmoid, binary cross-entropy, regularisasi L2) dari nol dengan NumPy.
- [ ] Perbandingan baseline (`DummyClassifier`), Logistic Regression, kNN, Decision Tree, Random Forest, dan Gradient Boosting.
- [ ] Validasi silang Stratified 5-Fold dengan seluruh preprocessing berada di dalam `sklearn.pipeline.Pipeline`.
- [ ] Analisis error (confusion matrix, kurva ROC/PR, feature importance) dan penyimpanan model terbaik.

### Fitur Tambahan (Opsional)
- _[isi setelah selesai: catat fitur stretch yang berhasil ditambahkan]_

---

## Cara Menjalankan

> Pastikan virtual environment dan file proyek selalu disimpan di drive `D:` agar drive `C:` tetap lega.

```powershell
# 1. Masuk ke folder proyek
cd "D:\LEARN CODING & AI\03-math-and-classical-ml\3-4-supervised-ml-pipeline"

# 2. Buat dan aktifkan virtual environment di D: (jika modul memakai paket tambahan)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Pasang dependensi (jika sudah ada requirements.txt)
# pip install -r requirements.txt

# 4. Jalankan program utama
python src/train.py
```

_[isi setelah selesai: tambahkan variabel `.env` yang dibutuhkan atau tautan notebook Colab jika dijalankan di cloud]_

---

## Struktur Folder

```text
3-4-supervised-ml-pipeline/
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
| Logistic Regression dari nol | Selisih akurasi ≤ 2% dibanding `sklearn.linear_model.LogisticRegression` | _[isi setelah selesai]_ | ⬜ |
| Validasi silang | Stratified 5-Fold di dalam `Pipeline` tanpa data leakage | _[isi setelah selesai]_ | ⬜ |
| Metrik evaluasi | Baseline, F1-score, dan ROC-AUC dilaporkan (mean ± std per fold) | _[isi setelah selesai]_ | ⬜ |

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

- Andrew Ng — Machine Learning Specialization & Stanford CS229 Notes
- Hands-On Machine Learning (Aurélien Géron) — Bab 2–4 & 6–7
- Scikit-learn User Guide — Pipelines & Cross-validation
- Rincian lab & rubrik ujian: [SYLLABUS_DETAIL.md](../../SYLLABUS_DETAIL.md)
- Peta jalan fase: [README Fase](../README.md) · [ROADMAP.md](../../ROADMAP.md)
