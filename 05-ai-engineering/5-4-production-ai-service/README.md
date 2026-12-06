# Modul 5.4 — Production AI Service (FastAPI + Docker + Eval CI)

> **Fase 5 — AI Engineering & Sistem Produksi** · **Minggu 24** · **Lingkungan:** Lokal (coding) + GitHub Codespaces (build/test Docker) + HF Spaces / Render (deploy gratis)

**Ringkasan singkat:** Mengemas layanan AI (dari 5.1/5.2/5.3) menjadi API produksi dengan streaming, caching, suite evaluasi otomatis (LLM-as-judge), container Docker di GitHub Codespaces, CI, dan deployment publik gratis.

**Status:** ⬜ Belum dimulai · _[ubah menjadi 🟡 Sedang dikerjakan / ✅ Selesai setelah lulus]_

---

## Demo / Screenshot

_[isi setelah selesai: tempel screenshot terminal, grafik hasil, atau tautan demo publik di sini]_

---

## Fitur

### Fitur Wajib
- [ ] Backend FastAPI dengan endpoint streaming (SSE), rate limiting ringan, health check, dan response caching (in-memory/SQLite).
- [ ] Suite evaluasi otomatis: deterministic checks + LLM-as-judge (faithfulness & relevance) yang dijalankan di GitHub Actions.
- [ ] `Dockerfile` multi-stage ramping + `.dockerignore` + `.env.example` (tanpa rahasia di repo).
- [ ] Skrip load/latency test sederhana untuk mengukur p50/p95 latency sebelum dan sesudah caching.

### Fitur Tambahan (Opsional)
- _[isi setelah selesai: catat fitur stretch yang berhasil ditambahkan]_

---

## Cara Menjalankan

> Pastikan virtual environment dan file proyek selalu disimpan di drive `D:` agar drive `C:` tetap lega.

```powershell
# 1. Masuk ke folder proyek
cd "D:\LEARN CODING & AI\05-ai-engineering\5-4-production-ai-service"

# 2. Buat dan aktifkan virtual environment di D: (jika modul memakai paket tambahan)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Pasang dependensi (jika sudah ada requirements.txt)
# pip install -r requirements.txt

# 4. Jalankan program utama
uvicorn src.api:app --host 0.0.0.0 --port 8000  # atau docker compose up di Codespaces
```

_[isi setelah selesai: tambahkan variabel `.env` yang dibutuhkan atau tautan notebook Colab jika dijalankan di cloud]_

---

## Struktur Folder

```text
5-4-production-ai-service/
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
| Containerization | Image Docker berhasil di-build dan dijalankan di GitHub Codespaces | _[isi setelah selesai]_ | ⬜ |
| Eval CI | GitHub Actions menjalankan unit test + eval suite otomatis | _[isi setelah selesai]_ | ⬜ |
| p95 latency | Diukur dan dilaporkan; cache terbukti menurunkan latensi query berulang | _[isi setelah selesai]_ | ⬜ |
| Deploy & keamanan | URL publik aktif dan `.env` tidak pernah ter-commit ke Git | _[isi setelah selesai]_ | ⬜ |

_[isi setelah selesai: sertakan ringkasan pengamatan, tabel perbandingan, atau link grafik di sini]_

---

## Testing

```powershell
pytest -v
python src/run_eval.py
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

- Chip Huyen — Designing Machine Learning Systems & AI Engineering
- Made With ML — MLOps & Production Evaluation
- Dokumentasi resmi Docker — Get Started
- Full Stack Deep Learning — Deployment & Monitoring
- Rincian lab & rubrik ujian: [SYLLABUS_DETAIL.md](../../SYLLABUS_DETAIL.md)
- Peta jalan fase: [README Fase](../README.md) · [ROADMAP.md](../../ROADMAP.md)
