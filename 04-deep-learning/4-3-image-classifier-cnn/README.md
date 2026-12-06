# Modul 4.3 — Image Classifier CNN + Transfer Learning

> **Fase 4 — Deep Learning & Arsitektur Modern** · **Minggu 18** · **Lingkungan:** Google Colab / Kaggle (GPU T4) + Hugging Face Spaces (deploy demo Gradio)

**Ringkasan singkat:** Melatih arsitektur Convolutional Neural Network (CNN) sederhana lalu membandingkannya dengan transfer learning (ResNet) pada dataset gambar pilihan, serta mempublikasikan demo web Gradio.

**Status:** ⬜ Belum dimulai · _[ubah menjadi 🟡 Sedang dikerjakan / ✅ Selesai setelah lulus]_

---

## Demo / Screenshot

_[isi setelah selesai: tempel screenshot terminal, grafik hasil, atau tautan demo publik di sini]_

---

## Fitur

### Fitur Wajib
- [ ] Perbandingan baseline CNN buatan sendiri vs fine-tuning ResNet18 pretrained.
- [ ] Pipeline data augmentation (`RandomHorizontalFlip`, `RandomRotation`, `ColorJitter`, normalisasi ImageNet).
- [ ] Evaluasi mendalam: confusion matrix, precision/recall per kelas, dan inspeksi kesalahan terburuk.
- [ ] Aplikasi web demo Gradio interaktif (unggah gambar -> top-3 prediksi probabilitas) di Hugging Face Spaces.

### Fitur Tambahan (Opsional)
- _[isi setelah selesai: catat fitur stretch yang berhasil ditambahkan]_

---

## Cara Menjalankan

> Pastikan virtual environment dan file proyek selalu disimpan di drive `D:` agar drive `C:` tetap lega.

```powershell
# 1. Masuk ke folder proyek
cd "D:\LEARN CODING & AI\04-deep-learning\4-3-image-classifier-cnn"

# 2. Buat dan aktifkan virtual environment di D: (jika modul memakai paket tambahan)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Pasang dependensi (jika sudah ada requirements.txt)
# pip install -r requirements.txt

# 4. Jalankan program utama
python src/app.py  # atau jalankan notebook training di Colab
```

_[isi setelah selesai: tambahkan variabel `.env` yang dibutuhkan atau tautan notebook Colab jika dijalankan di cloud]_

---

## Struktur Folder

```text
4-3-image-classifier-cnn/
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
| Akurasi test set | ≥ 85% pada dataset pilihan (≥ 5 kelas) | _[isi setelah selesai]_ | ⬜ |
| Confusion matrix | Plot & analisis 2 pasangan kelas yang paling sering tertukar | _[isi setelah selesai]_ | ⬜ |
| Demo publik | Tautan aktif Gradio di Hugging Face Spaces | _[isi setelah selesai]_ | ⬜ |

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

- Stanford CS231n — Convolutional Neural Networks for Visual Recognition
- Dive into Deep Learning (d2l.ai) — Modern CNNs (ResNet)
- Dokumentasi torchvision & Gradio
- Rincian lab & rubrik ujian: [SYLLABUS_DETAIL.md](../../SYLLABUS_DETAIL.md)
- Peta jalan fase: [README Fase](../README.md) · [ROADMAP.md](../../ROADMAP.md)
