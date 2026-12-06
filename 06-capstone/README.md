# Fase 6 — Proyek Capstone & Poles Portofolio

> **Durasi:** Minggu 25–26 (±66 jam, termasuk cadangan waktu untuk penyempurnaan) · **Prasyarat masuk:** Lulus Fase 1–5 · **Output:** 1 produk AI end-to-end siap dipresentasikan ke rekruter/klien + portofolio GitHub, CV, dan LinkedIn yang dipoles.

## Tujuan Capstone

Menggabungkan seluruh kompetensi dari Fase 1 hingga Fase 5 ke dalam **satu produk AI end-to-end** yang memecahkan masalah nyata, memiliki evaluasi terukur, dokumentasi arsitektur yang jelas, pengujian otomatis, Docker container, dan URL demo publik yang dapat langsung dicoba.

## Pilihan Ide Proyek (atau ajukan masalah nyata pilihanmu)

1. **Asisten Riset / Dokumen Hukum & Kebijakan Indonesia (Hybrid RAG + Agent):** pencarian PDF/Markdown bersitasi, ekstraksi klausa terstruktur, pengecekan kontradiksi, dan evaluasi faithfulness otomatis.
2. **Analis Keuangan / UMKM Cerdas (SQL + ML Klasik + LLM Agent):** database SQLite transaksi, model prediksi kategori/anomali (scikit-learn), dan agent ReAct yang bisa menjawab pertanyaan analitis lewat query SQL read-only yang aman.
3. **Sistem Triage Tiket / Ulasan Pelanggan Multi-Model:** klasifikasi sentimen/topik (fine-tuned/LSTM atau sklearn cepat) + LLM structured extractor untuk urgensi + RAG rekomendasi balasan + dashboard metrik evaluasi.

## Spesifikasi Teknis Wajib

- **Rekayasa Perangkat Lunak (Fase 1):** kode modular di `src/`, type hints, linting `ruff` bersih, alur Git feature branch + Pull Request, GitHub Actions CI hijau.
- **Core CS & Backend (Fase 2):** penyimpanan persisten SQLite (skema ternormalisasi & terindeks) atau struktur data efisien, backend REST API FastAPI dengan dokumentasi OpenAPI.
- **Data / ML / DL (Fase 3–4):** minimal satu komponen analitik/evaluasi statistik atau model ML/DL terukur (bukan sekadar membungkus satu panggilan API LLM).
- **AI Engineering & Produksi (Fase 5):** structured output Pydantic, RAG dengan sitasi atau agent multi-tool ber-guardrail, response caching, eval suite otomatis (≥ 40 kasus uji + p95 latency), `Dockerfile` teruji di Codespaces, dan deploy publik gratis (Hugging Face Spaces / Render).
- **Dokumentasi:** diagram arsitektur (Mermaid), trade-off desain di `docs/architecture.md`, video/GIF demo singkat (≤ 2 menit), dan cara menjalankan ulang.

> [!TIP]
> **Jika RAM sudah 12 GB:** Kamu dapat menjalankan build Docker Compose lokal (API + UI + SQLite/Postgres) sebelum deployment ke cloud.

## Rubrik Penilaian Capstone (Total 100 Poin — Lulus ≥ 80)

| Kriteria | Bobot | Indikator Nilai Penuh |
|---|---|---|
| **1. Kejelasan Masalah & Arsitektur** | 15 | Masalah nyata, scope realistis, diagram arsitektur & catatan trade-off jelas di `docs/`. |
| **2. Kualitas Kode & Testing** | 20 | Modular, `ruff` 0 error, `pytest` coverage ≥ 75%, CI GitHub Actions hijau, tidak ada secret di repo. |
| **3. Kedalaman AI / Data** | 20 | Minimal ada baseline pembanding, penanganan kasus gagal/out-of-scope, dan guardrail aktif. |
| **4. Evaluasi & Observabilitas** | 20 | Eval set ≥ 40 contoh berlabel, metrik utama + 95% CI, trace/logging, pengukuran p95 latency & dampak cache. |
| **5. Deployment & Kemudahan Coba** | 15 | Docker reproducible, URL publik dapat diakses, instruksi setup lokal di `D:` akurat. |
| **6. Dokumentasi & Demo** | 10 | README tajam (masalah, hasil angka di atas lipatan, screenshot/GIF demo, refleksi keterbatasan). |

## Struktur Folder

```text
06-capstone/
├── README.md              # Dokumentasi utama capstone (ganti bagian spesifikasi saat selesai)
├── docs/
│   └── .gitkeep           # architecture.md, eval-report.md, screenshot/diagram
├── src/
│   └── .gitkeep           # Kode produksi (API, pipeline AI, database)
└── tests/
    └── .gitkeep           # Unit test, integration test, eval harness
```

## Checklist Poles Portofolio (Akhir Minggu 26)

- [ ] **GitHub Profile README:** ringkas, mencantumkan target peran (AI Engineer Junior), stack utama, dan tautan kontak.
- [ ] **Pin 6 Repositori / Proyek Terbaik:** Capstone + 5 proyek terkuat lintas fase (misal `4-1-numpy-neural-network`, `4-5-mini-gpt-from-scratch`, `5-2-rag-document-qa`, `5-3-tool-using-agent`, `5-4-production-ai-service`).
- [ ] **Audit README:** setiap proyek punya screenshot/grafik, angka metrik nyata (bukan placeholder), dan bebas file `.env` / bobot model besar.
- [ ] **CV (1 halaman, ATS-friendly):** soroti 3–4 proyek dengan format *Aksi + Teknologi + Metrik terukur*.
- [ ] **Profil LinkedIn:** headline jelas, bagian *Projects* ditautkan ke GitHub/demo live, dan 1–2 tulisan ringkas tentang pelajaran membangun sistem AI dari nol.
- [ ] **Simulasi wawancara teknis:** mampu menjelaskan Big-O, data leakage, backpropagation, attention, RAG recall vs faithfulness, dan trade-off arsitektur capstone tanpa membaca skrip.

## Tautan Terkait

- [ROADMAP.md — Fase 6](../ROADMAP.md#fase-6-capstone--poles-portofolio)
- [SYLLABUS_DETAIL.md — Fase 6](../SYLLABUS_DETAIL.md#fase-6--capstone)
- [Kembali ke README Utama](../README.md)
