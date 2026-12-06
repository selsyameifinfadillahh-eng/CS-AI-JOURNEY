# Modul 5.2 — RAG Document Q&A with Citations

> **Fase 5 — AI Engineering & Sistem Produksi** · **Minggu 22** · **Lingkungan:** Lokal (Python 3.12 + FAISS CPU di D:) + API Embedding/LLM Gemini atau Groq

**Ringkasan singkat:** Membangun sistem Retrieval-Augmented Generation (RAG) dari nol tanpa framework berat: chunking, vector search (FAISS), hybrid BM25, reranking ringan, sitasi sumber, dan evaluasi recall@5.

**Status:** ⬜ Belum dimulai · _[ubah menjadi 🟡 Sedang dikerjakan / ✅ Selesai setelah lulus]_

---

## Demo / Screenshot

_[isi setelah selesai: tempel screenshot terminal, grafik hasil, atau tautan demo publik di sini]_

---

## Fitur

### Fitur Wajib
- [ ] Ingestion dokumen (PDF/Markdown/TXT) dengan chunking overlap dan metadata (nama file, halaman/bagian).
- [ ] Hybrid retrieval: pencarian vektor `faiss-cpu` + keyword `BM25` digabung memakai Reciprocal Rank Fusion (RRF).
- [ ] Generasi jawaban bersitasi (`[dokumen:bagian]`) dan abstention (menjawab 'tidak tahu' bila konteks tidak mendukung).
- [ ] Skrip evaluasi retrieval (`recall@5`, `MRR`) pada 30 pasangan QA (termasuk pertanyaan di luar dokumen).

### Fitur Tambahan (Opsional)
- _[isi setelah selesai: catat fitur stretch yang berhasil ditambahkan]_

---

## Cara Menjalankan

> Pastikan virtual environment dan file proyek selalu disimpan di drive `D:` agar drive `C:` tetap lega.

```powershell
# 1. Masuk ke folder proyek
cd "D:\LEARN CODING & AI\05-ai-engineering\5-2-rag-document-qa"

# 2. Buat dan aktifkan virtual environment di D: (jika modul memakai paket tambahan)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Pasang dependensi (jika sudah ada requirements.txt)
# pip install -r requirements.txt

# 4. Jalankan program utama
python src/ask.py --question "Bagaimana kebijakan cuti tahunan?"
```

_[isi setelah selesai: tambahkan variabel `.env` yang dibutuhkan atau tautan notebook Colab jika dijalankan di cloud]_

---

## Struktur Folder

```text
5-2-rag-document-qa/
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
| Eval set | 30 pasangan QA berlabel (minimal 5 pertanyaan out-of-scope) | _[isi setelah selesai]_ | ⬜ |
| Recall@5 | ≥ 0,80 pada eval set | _[isi setelah selesai]_ | ⬜ |
| Sitasi sumber | 100% jawaban dalam-dokumen menyertakan rujukan chunk/sumber valid | _[isi setelah selesai]_ | ⬜ |
| Abstention | Menjawab 'tidak tahu' secara akurat untuk pertanyaan di luar dokumen | _[isi setelah selesai]_ | ⬜ |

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

- Chip Huyen — AI Engineering (Bab RAG & Agents)
- Hugging Face LLM Course — Semantic Search & FAISS
- Dokumentasi FAISS & rank-bm25
- Rincian lab & rubrik ujian: [SYLLABUS_DETAIL.md](../../SYLLABUS_DETAIL.md)
- Peta jalan fase: [README Fase](../README.md) · [ROADMAP.md](../../ROADMAP.md)
