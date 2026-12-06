# Jalur Matematika Paralel — Pra-ML (Minggu 6–10)

> **Alokasi waktu:** 45 menit per hari (Senin–Jumat), paralel dengan modul Fase 2.
> **Prinsip wajib:** Setiap konsep matematika **langsung ditulis menjadi kode Python** pada hari yang sama — bukan hanya ditonton atau dibaca.

## Mengapa Jalur Ini Ada?

Fase 3 memadatkan aljabar linear, kalkulus gradien, probabilitas, dan ML klasik dalam 5 minggu. Pemanasan 45 menit per hari selama Fase 2 membuatmu sudah terbiasa dengan notasi vektor, fungsi, logaritma, sigma, matriks, dan turunan numerik sebelum masuk ke teori penuh.

## Jadwal Mingguan & Tugas Kode

Simpan skrip latihanmu di folder ini dengan nama `w06_...py` hingga `w10_...py`.

| Minggu | Topik Inti | Referensi Ringkas | Tugas Kode Wajib (Python) | Status |
|---|---|---|---|---|
| **W6** | Aljabar dasar, manipulasi persamaan, sistem persamaan linear 2–3 variabel | Khan Academy (Algebra 1 & Linear Equations) | `w06_linear_solver.py` — Solver persamaan linear 1 & 2 variabel (`ax + b = 0`, aturan Cramer / substitusi untuk 2×2) + cek kasus tidak ada solusi / tak hingga solusi. | ⬜ |
| **W7** | Fungsi, domain/kodomain, grafik, eksponen, dan logaritma (kaitan `log₂ n` dengan binary search) | Khan Academy (Exponents & Logarithms) | `w07_functions_log_plot.py` — Plot `y = x`, `y = x²`, `y = 2ˣ`, dan `y = log₂(x)` memakai `matplotlib`; bandingkan jumlah langkah binary search aktual vs `ceil(log₂ n)`. | ⬜ |
| **W8** | Notasi sigma (∑), deret aritmetika/geometri, faktorial, permutasi, dan kombinatorika (`nCr`) | MIT 6.042J / Khan Academy (Series & Counting) | `w08_sigma_combinatorics.py` — Implementasikan `sum_series`, `factorial`, `nPr`, dan `nCr` dari nol; verifikasi rumus deret tertutup `n(n+1)/2` dan segitiga Pascal. | ⬜ |
| **W9** | Vektor 2D/3D, panjang (norm), jarak Euclidean/Manhattan, perkalian titik (dot product), dan sudut | 3Blue1Brown (Essence of Linear Algebra Ep. 1–2, 9) | `w09_vectors_pure_python.py` — Operasi vektor 2D/3D dengan Python murni (`add`, `sub`, `scale`, `dot`, `norm_l2`, `cosine_similarity`, `euclidean_distance`) + plot panah vektor 2D. | ⬜ |
| **W10** | Intuisi matriks sebagai transformasi ruang, laju perubahan rata-rata vs sesaat (kemiringan garis singgung), pengantar turunan numerik | 3Blue1Brown (Linear Algebra Ep. 3; Calculus Ep. 1–2) | `w10_matrix_and_slope.py` — Kalikan titik grid 2D dengan matriks 2×2 untuk melihat rotasi/scaling; tulis `numerical_derivative(f, x, h=1e-5)` dan plot garis singgung `f(x) = x²` dan `sin(x)`. | ⬜ |

## Aturan Pengerjaan

1. Tonton/baca materi maksimal **20 menit**, lalu langsung tulis kode **25 menit**.
2. Sertakan minimal 3 `assert` di bagian bawah setiap skrip untuk membuktikan hasilmu benar.
3. Simpan hasil plot (jika ada) di `plots/` dalam folder ini dan lakukan commit di akhir hari.
