# Jalur Matematika Paralel — Deep Learning (Minggu 16–20)

> **Alokasi waktu:** 45 menit per hari (Senin–Jumat), paralel dengan modul Fase 4.
> **Prinsip wajib:** Turunkan rumus di kertas terlebih dahulu, lalu verifikasi secara numerik dengan NumPy/PyTorch.

## Jadwal Mingguan & Tugas Kode

Simpan skrip latihanmu di folder ini dengan nama `w16_...py` hingga `w20_...py` (atau file catatan `.md`/foto coretan kertas).

| Minggu | Topik Inti | Fokus Pemahaman | Tugas Kode Wajib | Status |
|---|---|---|---|---|
| **W16** | Chain rule multivariabel & backpropagation dengan tangan | Menelusuri `dL/dW`, `dL/db`, `dL/dX` pada jaringan 2 layer kecil secara manual | `w16_manual_backprop.py` — Hitung gradien MLP 2-2-1 di kertas untuk 1 sampel, lalu bandingkan dengan central difference NumPy (`rel_err < 1e-6`). | ⬜ |
| **W17** | Kalkulus matriks & Jacobian (VJP — Vector-Jacobian Product) | Memahami mengapa autograd menyimpan gradien mundur bukan matriks Jacobian penuh | `w17_jacobian_vjp.py` — Bandingkan Jacobian penuh vs VJP untuk `y = Wx + b` dan aktivasi `tanh`/`relu`; ukur perbedaan memori & waktu. | ⬜ |
| **W18** | Stabilitas numerik Softmax + Cross-Entropy (log-sum-exp trick) & geometri dimensi konvolusi | Mencegah `NaN`/`inf` pada eksponensial besar dan menghitung rumus output `conv2d` | `w18_stable_softmax_ce.py` — Buktikan naive softmax overflow di logits `[1000, 1001, 999]`, implementasikan versi stabil, dan verifikasi gradien sederhana `p - y`. | ⬜ |
| **W19** | Teori informasi: Entropi Shannon, Cross-Entropy, Perplexity & KL Divergence | Mengaitkan nilai loss bahasa (perplexity) dengan ketidakpastian distribusi probabilitas | `w19_entropy_kl.py` — Implementasikan `entropy`, `cross_entropy`, `kl_divergence`, dan `perplexity`; buktikan `KL(P || Q) >= 0` dan asimetri `KL(P||Q) != KL(Q||P)`. | ⬜ |
| **W20** | Varians inisialisasi, penskalaan `1 / sqrt(d_k)` pada attention & LayerNorm | Mengapa dot product `QKᵀ` perlu dibagi `√d_k` agar softmax tidak jenuh | `w20_attention_scaling.py` — Simulasikan varians `q · k` untuk `d_k = [8, 64, 512, 2048]` sebelum dan sesudah dibagi `√d_k`; plot entropi output softmax. | ⬜ |
