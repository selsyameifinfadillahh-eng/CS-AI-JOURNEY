# Fase 5 — AI Engineering & Sistem Produksi

> **Durasi:** Minggu 21–24 (±132 jam) · **Prasyarat masuk:** Lulus Fase 4 · **Target:** Membangun, mengevaluasi, mengoptimasi, dan men-deploy sistem LLM produksi (structured output, RAG, AI agents, FastAPI + Docker).

## Tujuan Fase

Mengubah pemahaman model menjadi keahlian **AI Engineer** modern mengacu pada *AI Engineering* & *Designing Machine Learning Systems* (Chip Huyen) serta praktik terbaik industri. Semua pemanggilan LLM dan embedding menggunakan **API gratis (Gemini API / Groq)** — tanpa hosting LLM lokal — dan build container Docker dijalankan di **GitHub Codespaces** agar ramah RAM 4 GB.

Jalur matematika paralel berfokus pada **statistika evaluasi sistem AI** — lihat [math-track/README.md](math-track/README.md).

> [!TIP]
> **Jika RAM sudah 12 GB:** Kamu bisa menjalankan Docker Desktop / WSL2 secara lokal untuk build & debug container pada Modul 5.4, serta menjalankan model embedding ringan (`sentence-transformers` mini) secara lokal di CPU. (Hosting LLM besar tetap disarankan via API.)

## Daftar Modul & Proyek

| ID | Minggu | Judul Modul | Proyek Portofolio | Status |
|---|---|---|---|---|
| 5.1 | W21 | LLM Engineering, Prompting & Structured Output | [5-1-llm-structured-extractor](5-1-llm-structured-extractor/README.md) | ⬜ |
| 5.2 | W22 | Retrieval-Augmented Generation (RAG) & Hybrid Search | [5-2-rag-document-qa](5-2-rag-document-qa/README.md) | ⬜ |
| 5.3 | W23 | AI Agents, Tool Use & ReAct dari Nol | [5-3-tool-using-agent](5-3-tool-using-agent/README.md) | ⬜ |
| 5.4 | W24 | Evaluasi AI, Optimasi Inferensi, FastAPI, Docker & Deploy | [5-4-production-ai-service](5-4-production-ai-service/README.md) | ⬜ |

- **Jalur Paralel:** [Jalur Statistika Evaluasi (Minggu 21–24)](math-track/README.md)

## Checklist Syarat Lulus Fase 5

Semua butir di bawah **wajib** terpenuhi sebelum masuk ke [Fase 6 — Capstone](../06-capstone/README.md):

- [ ] Seluruh 4 proyek (`5.1`–`5.4`) selesai dan memenuhi target metrik di `README.md` masing-masing.
- [ ] Seluruh latihan mingguan di [math-track/](math-track/README.md) (W21–W24) selesai.
- [ ] Skor Ujian Mandiri Modul 5.1–5.4 masing-masing **≥ 80%**.
- [ ] Tidak ada API key atau file `.env` yang pernah ter-commit ke riwayat Git.
- [ ] Layanan produksi (`5.4`) berhasil di-containerize dengan Docker di Codespaces, memiliki eval suite di CI, dan aktif di URL publik gratis.

## Tautan Terkait

- [ROADMAP.md — Fase 5](../ROADMAP.md#fase-5-ai-engineering--sistem-produksi)
- [SYLLABUS_DETAIL.md — Fase 5](../SYLLABUS_DETAIL.md#fase-5--ai-engineering--sistem-produksi)
- [Kembali ke README Utama](../README.md)
