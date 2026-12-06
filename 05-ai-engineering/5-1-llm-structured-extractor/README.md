# Modul 5.1 — LLM Structured Extractor

> **Fase 5 — AI Engineering & Sistem Produksi** · **Minggu 21** · **Lingkungan:** Lokal (Python 3.12 di D:) + API Gemini / Groq (free tier)

**Ringkasan singkat:** Membangun pipeline ekstraksi informasi terstruktur (misal invoice, lowongan kerja, atau berita) menggunakan API LLM gratis (Gemini/Groq), validasi skema Pydantic, retry otomatis, dan logging biaya/latensi.

**Status:** ⬜ Belum dimulai · _[ubah menjadi 🟡 Sedang dikerjakan / ✅ Selesai setelah lulus]_

---

## Demo / Screenshot

_[isi setelah selesai: tempel screenshot terminal, grafik hasil, atau tautan demo publik di sini]_

---

## Fitur

### Fitur Wajib
- [ ] Skema output ketat menggunakan Pydantic v2 beserta validator field.
- [ ] Integrasi API Gemini (`google-genai`) atau Groq dengan konfigurasi API key lewat `.env`.
- [ ] Mekanisme retry dengan backoff + umpan balik error validasi saat output melanggar skema.
- [ ] Harness evaluasi pada 30 dokumen berlabel yang mencatat akurasi per-field, jumlah token, estimasi biaya, dan latensi.

### Fitur Tambahan (Opsional)
- _[isi setelah selesai: catat fitur stretch yang berhasil ditambahkan]_

---

## Cara Menjalankan

> Pastikan virtual environment dan file proyek selalu disimpan di drive `D:` agar drive `C:` tetap lega.

```powershell
# 1. Masuk ke folder proyek
cd "D:\LEARN CODING & AI\05-ai-engineering\5-1-llm-structured-extractor"

# 2. Buat dan aktifkan virtual environment di D: (jika modul memakai paket tambahan)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Pasang dependensi (jika sudah ada requirements.txt)
# pip install -r requirements.txt

# 4. Jalankan program utama
python src/extract.py --input eval_docs/sample.txt
```

_[isi setelah selesai: tambahkan variabel `.env` yang dibutuhkan atau tautan notebook Colab jika dijalankan di cloud]_

---

## Struktur Folder

```text
5-1-llm-structured-extractor/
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
| Akurasi per-field | ≥ 90% pada 30 dokumen berlabel ground-truth | _[isi setelah selesai]_ | ⬜ |
| Validitas skema JSON | 100% output valid terhadap skema Pydantic (termasuk mekanisme retry) | _[isi setelah selesai]_ | ⬜ |
| Observabilitas | Rata-rata token input/output, estimasi biaya, dan latensi dicatat | _[isi setelah selesai]_ | ⬜ |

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

- Chip Huyen — AI Engineering (Bab Prompt Engineering & Sampling)
- Dokumentasi resmi Gemini API — Structured Outputs
- Dokumentasi Pydantic v2
- Rincian lab & rubrik ujian: [SYLLABUS_DETAIL.md](../../SYLLABUS_DETAIL.md)
- Peta jalan fase: [README Fase](../README.md) · [ROADMAP.md](../../ROADMAP.md)
