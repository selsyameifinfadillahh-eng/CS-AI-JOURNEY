# Modul 3.5 — Customer Segmentation (Unsupervised ML)

> **Fase 3 — Matematika untuk AI & ML Klasik** · **Minggu 15** · **Lingkungan:** Lokal (Python 3.12 + scikit-learn di D:) atau Google Colab

**Ringkasan singkat:** Menerapkan K-Means (termasuk implementasi dari nol), PCA untuk reduksi dimensi, dan feature engineering (RFM, scaling, encoding) untuk menghasilkan segmen pelanggan yang dapat ditindaklanjuti.

**Status:** ⬜ Belum dimulai · _[ubah menjadi 🟡 Sedang dikerjakan / ✅ Selesai setelah lulus]_

---

## Demo / Screenshot

_[isi setelah selesai: tempel screenshot terminal, grafik hasil, atau tautan demo publik di sini]_

---

## Fitur

### Fitur Wajib
- [ ] Feature engineering (misal Recency, Frequency, Monetary / rasio perilaku) dan penanganan skewness + scaling.
- [ ] Implementasi K-Means sederhana dari nol (verifikasi terhadap `sklearn.cluster.KMeans`).
- [ ] Pemilihan jumlah cluster `k` dengan elbow method dan silhouette score.
- [ ] Reduksi dimensi PCA (2D/3D) dengan scree plot explained variance dan dokumentasi persona tiap segmen.

### Fitur Tambahan (Opsional)
- _[isi setelah selesai: catat fitur stretch yang berhasil ditambahkan]_

---

## Cara Menjalankan

> Pastikan virtual environment dan file proyek selalu disimpan di drive `D:` agar drive `C:` tetap lega.

```powershell
# 1. Masuk ke folder proyek
cd "D:\LEARN CODING & AI\03-math-and-classical-ml\3-5-customer-segmentation"

# 2. Buat dan aktifkan virtual environment di D: (jika modul memakai paket tambahan)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Pasang dependensi (jika sudah ada requirements.txt)
# pip install -r requirements.txt

# 4. Jalankan program utama
python src/segment.py
```

_[isi setelah selesai: tambahkan variabel `.env` yang dibutuhkan atau tautan notebook Colab jika dijalankan di cloud]_

---

## Struktur Folder

```text
3-5-customer-segmentation/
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
| Silhouette score | Dilaporkan untuk `k = 2..8` dan alasan pemilihan `k` terbaik | _[isi setelah selesai]_ | ⬜ |
| Explained variance PCA | Rasio varians kumulatif dilaporkan dalam plot & tabel | _[isi setelah selesai]_ | ⬜ |
| Persona segmen | Deskripsi karakteristik + rekomendasi bisnis untuk setiap segmen | _[isi setelah selesai]_ | ⬜ |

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

- ISLP — Bab 12 (Unsupervised Learning)
- Hands-On Machine Learning (Géron) — Bab 8–9
- Scikit-learn User Guide — Clustering & PCA
- Rincian lab & rubrik ujian: [SYLLABUS_DETAIL.md](../../SYLLABUS_DETAIL.md)
- Peta jalan fase: [README Fase](../README.md) · [ROADMAP.md](../../ROADMAP.md)
