# Jalur Matematika Paralel — Statistika Evaluasi AI (Minggu 21–24)

> **Alokasi waktu:** 45 menit per hari (Senin–Jumat), paralel dengan modul Fase 5.
> **Mengapa penting:** Di AI Engineering, perbedaan "prompt B terasa lebih bagus" vs "prompt B terbukti lebih akurat" ditentukan oleh ukuran sampel, interval kepercayaan, dan uji signifikansi.

## Jadwal Mingguan & Tugas Kode

Simpan skrip latihanmu di folder ini dengan nama `w21_...py` hingga `w24_...py`.

| Minggu | Topik Inti | Aplikasi pada Proyek | Tugas Kode Wajib | Status |
|---|---|---|---|---|
| **W21** | Sampling, ukuran sampel evaluasi & bias seleksi (stratified sampling) | Memilih 30 dokumen evaluasi yang mewakili kasus mudah, sedang, dan sulit di Modul 5.1 | `w21_sampling_power.py` — Hitung margin of error proporsi untuk `n = 10, 30, 100, 500`; buat fungsi stratified sampler berbasis kategori dokumen. | ⬜ |
| **W22** | Confidence interval (Wilson score vs normal approximation) & metrik ranking (`Recall@k`, `MRR`, `NDCG`) | Melaporkan ketidakpastian `recall@5` pada 30 QA di Modul 5.2 | `w22_retrieval_ci.py` — Implementasikan `recall_at_k`, `mrr`, dan Wilson 95% CI dari nol; buktikan mengapa normal approximation rusak saat akurasi mendekati 95% pada `n = 30`. | ⬜ |
| **W23** | Bootstrap resampling untuk membandingkan dua versi prompt/agent | Membandingkan dua strategi prompting atau konfigurasi tool di Modul 5.3 | `w23_bootstrap_compare.py` — Implementasikan paired bootstrap test (10.000 resample) untuk menghitung 95% CI selisih akurasi antara sistem A dan sistem B pada soal yang sama. | ⬜ |
| **W24** | Uji signifikansi A/B (McNemar test), kalibrasi LLM-as-judge (Cohen's kappa) & persentil latensi (`p50/p95/p99`) | Memvalidasi LLM-as-judge terhadap label manusia dan mengukur `p95` latency di Modul 5.4 | `w24_eval_stats_toolkit.py` — Hitung Cohen's kappa (kesepakatan judge vs manusia), p-value McNemar, serta `p50/p95/p99` latensi dengan kurva CDF. | ⬜ |
