# Modul 4.5 — Mini-GPT Character-Level from Scratch

> **Fase 4 — Deep Learning & Arsitektur Modern** · **Minggu 20** · **Lingkungan:** Google Colab / Kaggle (GPU T4 gratis)

**Ringkasan singkat:** Mengimplementasikan arsitektur decoder-only Transformer (GPT mini) dari nol di PyTorch dan melatihnya pada korpus teks Bahasa Indonesia untuk memahami mekanisme attention secara mendalam.

**Status:** ⬜ Belum dimulai · _[ubah menjadi 🟡 Sedang dikerjakan / ✅ Selesai setelah lulus]_

---

## Demo / Screenshot

_[isi setelah selesai: tempel screenshot terminal, grafik hasil, atau tautan demo publik di sini]_

---

## Fitur

### Fitur Wajib
- [ ] Model baseline Bigram Language Model sebagai pembanding validation loss.
- [ ] Komponen Transformer dari nol: token & positional embedding, causal masked self-attention, multi-head attention, LayerNorm, residual connection, dan feed-forward MLP.
- [ ] Fungsi generasi teks dengan pengaturan `temperature` dan `top-k` sampling.
- [ ] Visualisasi heatmap bobot attention pada beberapa head dan contoh kalimat.

### Fitur Tambahan (Opsional)
- _[isi setelah selesai: catat fitur stretch yang berhasil ditambahkan]_

---

## Cara Menjalankan

> Pastikan virtual environment dan file proyek selalu disimpan di drive `D:` agar drive `C:` tetap lega.

```powershell
# 1. Masuk ke folder proyek
cd "D:\LEARN CODING & AI\04-deep-learning\4-5-mini-gpt-from-scratch"

# 2. Buat dan aktifkan virtual environment di D: (jika modul memakai paket tambahan)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Pasang dependensi (jika sudah ada requirements.txt)
# pip install -r requirements.txt

# 4. Jalankan program utama
python src/train_gpt.py --max-iters 3000  # jalankan di Colab GPU T4
```

_[isi setelah selesai: tambahkan variabel `.env` yang dibutuhkan atau tautan notebook Colab jika dijalankan di cloud]_

---

## Struktur Folder

```text
4-5-mini-gpt-from-scratch/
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
| Korpus Bahasa Indonesia | Korpus teks bersih (misal kumpulan berita/sastra domain publik Indonesia) | _[isi setelah selesai]_ | ⬜ |
| Validation loss vs bigram | Val loss Mini-GPT lebih rendah signifikan dari baseline bigram | _[isi setelah selesai]_ | ⬜ |
| Sampel generasi | Contoh output sebelum, tengah, dan akhir training + variasi temperature | _[isi setelah selesai]_ | ⬜ |
| Visualisasi attention | Heatmap bobot attention dari minimal 2 head berbeda | _[isi setelah selesai]_ | ⬜ |

_[isi setelah selesai: sertakan ringkasan pengamatan, tabel perbandingan, atau link grafik di sini]_

---

## Testing

```powershell
pytest -v  # uji causal mask & dimensi tensor attention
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

- Andrej Karpathy — Let's build GPT: from scratch, in code, spelled out
- Jay Alammar — The Illustrated Transformer
- Vaswani et al. (2017) — Attention Is All You Need
- Stanford CS224n — Transformers & Pretraining
- Rincian lab & rubrik ujian: [SYLLABUS_DETAIL.md](../../SYLLABUS_DETAIL.md)
- Peta jalan fase: [README Fase](../README.md) · [ROADMAP.md](../../ROADMAP.md)
