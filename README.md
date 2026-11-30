# Optimasi Penentuan Interval Fuzzy Time Series Menggunakan Algoritma Genetika untuk Peramalan Harga Cabai Rawit Merah Berbasis Web

Proyek Akhir Mata Kuliah Kecerdasan Buatan
Program Studi S1 Informatika, Fakultas Ilmu Komputer, Universitas Jember

Kategori algoritma: forecasting (peramalan), dengan Fuzzy Time Series sebagai model dan Algoritma Genetika sebagai metode optimasi.

---

## Daftar Isi

1. Ringkasan Proyek
2. Struktur Proyek
3. Fungsi Setiap Folder dan File
4. Alur Kerja Sistematis
5. Penjelasan Algoritma dan Parameternya
6. Protokol Evaluasi
7. Hasil
8. Aplikasi Web
9. Cara Menjalankan Ulang
10. Pembagian Tugas Tim
11. Keterbatasan
12. Sumber Data dan Catatan Penggunaan
13. Glosarium

---

## 1. Ringkasan Proyek

### 1.1 Latar Belakang

Harga cabai rawit merah di Jawa Timur sangat bergejolak. Pada data yang digunakan (1.745 hari kerja yang telah dibersihkan), koefisien variasi harga mencapai 48,4%, harga tertinggi sekitar 10,8 kali harga terendah, dan sekitar 9% hari mengalami perubahan lebih dari 10% dari pencatatan sebelumnya. Peramalan harga jangka pendek berguna bagi pihak yang memantau atau mengambil keputusan terkait harga cabai, misalnya petani, pedagang, pelaku usaha kuliner, rumah tangga, dan pihak yang memantau harga pangan di tingkat daerah.

### 1.2 Masalah yang Diangkat

Akurasi Fuzzy Time Series sangat bergantung pada cara semesta harga dibagi menjadi interval. Pada praktik umum, interval dibagi sama panjang atau ditentukan secara manual, padahal letak batas interval sebenarnya adalah masalah optimasi. Proyek ini menguji apakah Algoritma Genetika dapat mencari batas interval yang lebih baik daripada pembagian sama panjang, dan membandingkannya secara adil dengan pembagian lain pada jumlah interval yang sama.

### 1.3 Rumusan Masalah

1. Bagaimana meramalkan harga harian cabai rawit merah di Jawa Timur dengan Fuzzy Time Series?
2. Bagaimana Algoritma Genetika dipakai untuk mencari batas interval Fuzzy Time Series yang optimal?
3. Seberapa besar perbaikan akurasi yang diberikan Fuzzy Time Series berinterval hasil optimasi dibandingkan interval sama panjang dan model pembanding lain?
4. Bagaimana model terbaik dikemas menjadi sistem berbasis web?

### 1.4 Pendekatan

- Data: harga harian cabai rawit merah di pasar tradisional Provinsi Jawa Timur dari Pusat Informasi Harga Pangan Strategis (PIHPS) Nasional, Bank Indonesia, dari 1 Januari 2020 sampai 10 November 2026.
- Model: Fuzzy Time Series model Chen orde satu yang ditulis dari nol (tanpa pustaka khusus).
- Optimasi: Algoritma Genetika dengan kromosom berupa proporsi lebar interval.
- Pembanding: interval sama panjang, interval berfrekuensi sama (kuantil), pencarian acak dengan jumlah evaluasi yang sama, naive, moving average, regresi linear, perceptron berlapis, dan ARIMA.
- Evaluasi: pembagian data berurutan waktu (latih, validasi, uji), peramalan satu langkah, metrik MAPE, RMSE, dan MAE, serta uji Diebold-Mariano.
- Penerapan: aplikasi web Streamlit dengan lima tab.

### 1.5 Hasil Utama

Pada data uji (263 hari kerja, 7 November 2025 sampai 10 November 2026):

| Model | MAPE (%) | Keterangan |
|---|---|---|
| Regresi linear (lag 7) | 3,67 | Terbaik |
| ARIMA(3,1,2) | 3,71 | |
| Naive (mengulang harga sebelumnya) | 3,86 | Patokan |
| GA-FTS (K = 20) | 5,31 | Model yang diterapkan pada aplikasi web, 1,38 kali MAPE naive |
| Fuzzy Time Series interval sama panjang (K = 20) | 5,95 | |
| Fuzzy Time Series kuantil (K = 20) | 6,70 | |

Kesimpulan ringkas:

1. Algoritma Genetika menurunkan MAPE Fuzzy Time Series dibanding interval sama panjang pada keempat jumlah interval yang diuji (K = 7, 10, 15, dan 20), yaitu sebesar 14,35%, 22,09%, 25,97%, dan 10,76%.
2. Algoritma Genetika juga menghasilkan MAPE lebih rendah daripada pembagian berfrekuensi sama pada keempat K (turun 32,85%, 18,48%, 25,05%, dan 20,75%).
3. Pada K = 20, uji Diebold-Mariano menunjukkan GA-FTS lebih baik secara nyata daripada pembagian kuantil (p = 0,0021), tetapi belum berbeda nyata dari interval sama panjang (p = 0,054).
4. Hasilnya tidak searah pada semua ukuran. Menurut RMSE, GA-FTS lebih buruk daripada interval sama panjang pada K = 7 dan K = 20.
5. Seluruh Fuzzy Time Series pada K sampai 20, termasuk hasil optimasi, tetap lebih buruk daripada naive, ARIMA, dan regresi linear. Nilai proyek ini terletak pada eksperimen optimasi yang dilakukan secara terkontrol dan pada aturan fuzzy yang dapat dibaca, bukan pada akurasi yang melampaui model sederhana.

---

## 2. Struktur Proyek

```
KB_Final_Project/
|-- App/
|   +-- app.py
|-- Catatan/
|-- Dataset/
|   |-- Raw/
|   |   +-- dataset_harga_cabai_rawit_merah_jatim_pihps.xlsx
|   +-- Clean/
|       |-- harga_cabai_rawit_merah_bersih.csv
|       |-- catatan_pembersihan.csv
|       +-- pembagian_data.csv
|-- Model/
|   |-- konfigurasi_baseline.json
|   |-- hasil_baseline_validasi.csv
|   |-- hasil_eksperimen_ga.csv
|   |-- batas_ga_per_seed.json
|   |-- hasil_ga_vs_baseline_validasi.csv
|   |-- konfigurasi_ga.json
|   |-- hasil_ga_uji_per_seed.csv
|   |-- model_ga_akhir.json
|   |-- hasil_uji_akhir.csv
|   |-- stabilitas_ga_uji.csv
|   |-- uji_diebold_mariano.csv
|   +-- paket_model_web.json
|-- Notebook/
|   |-- config.py
|   |-- 1_problem_understanding.ipynb
|   |-- 2_data_collection.ipynb
|   |-- 3_preprocessing_eda.ipynb
|   |-- 4_baseline_modeling.ipynb
|   |-- 5_ga_fts_modeling.ipynb
|   |-- 6_evaluation.ipynb
|   |-- 7_deployment_preparation.ipynb
|   +-- 8_interpretation_limitations.ipynb
|-- src/
|   |-- __init__.py
|   |-- data_utils.py
|   |-- metrics.py
|   |-- fts.py
|   |-- ga.py
|   +-- ramalan.py
|-- xLain_Lain/
|   +-- img/
|-- .gitignore
|-- requirements.txt
+-- README.md
```

Folder `z_kb_fp/` (virtual environment lokal) tidak termasuk repositori karena diabaikan oleh `.gitignore`.

---

## 3. Fungsi Setiap Folder dan File

### 3.1 Tingkat Utama

| Berkas atau folder | Fungsi |
|---|---|
| `README.md` | Dokumentasi proyek (dokumen ini). |
| `requirements.txt` | Daftar paket Python yang dibutuhkan beserta versinya, dipakai untuk memasang lingkungan kerja yang sama. |
| `.gitignore` | Menentukan berkas yang tidak diikutkan ke repositori, yaitu virtual environment, cache Python, titik simpan Jupyter, berkas rahasia, dan berkas sementara. |
| `z_kb_fp/` | Virtual environment lokal. Tidak di-commit. |

### 3.2 Folder `App/`

| Berkas | Fungsi |
|---|---|
| `app.py` | Aplikasi web Streamlit. Memuat paket model dan riwayat harga, lalu menampilkan lima tab: Prediksi, Riwayat dan Ramalan, Aturan Fuzzy, Perbandingan Model, dan Tentang. Aplikasi tidak melatih ulang model. |

### 3.3 Folder `Catatan/`

Tempat catatan kerja tim (draf, bahan rapat, dan catatan pribadi). Tidak dipakai oleh kode.

### 3.4 Folder `Dataset/`

| Berkas | Fungsi |
|---|---|
| `Raw/dataset_harga_cabai_rawit_merah_jatim_pihps.xlsx` | Berkas mentah dari PIHPS. Berbentuk tabel lebar: dua baris komoditas (Cabai Rawit sebagai baris induk dan Cabai Rawit Merah sebagai komoditas yang diteliti) dan 1.790 kolom tanggal. Harga tersimpan sebagai teks dengan koma pemisah ribuan, dan data kosong ditandai tanda hubung. Berkas ini tidak boleh diedit. |
| `Clean/harga_cabai_rawit_merah_bersih.csv` | Data harga setelah pembersihan. Kolom: `tanggal`, `harga`. Berisi 1.745 baris. Dihasilkan oleh Notebook 3. |
| `Clean/catatan_pembersihan.csv` | Jejak pembersihan. Kolom: `tanggal`, `alasan`, `nilai_asli`. Berisi 45 baris, yaitu 44 hari kosong dan 1 anomali (21 Agustus 2020). Dihasilkan oleh Notebook 3. |
| `Clean/pembagian_data.csv` | Pembagian data berurutan waktu. Kolom: `tanggal`, `harga`, `subset` (latih, validasi, atau uji). Berisi 1.221 hari latih, 261 hari validasi, dan 263 hari uji. Dihasilkan oleh Notebook 3. |

### 3.5 Folder `Model/`

Berisi seluruh keluaran perhitungan yang dipakai lintas notebook dan aplikasi.

| Berkas | Dihasilkan oleh | Isi | Dipakai oleh |
|---|---|---|---|
| `konfigurasi_baseline.json` | Notebook 4 | Konfigurasi terkunci model dasar: jendela moving average, lag regresi, lag perceptron, K Fuzzy Time Series, dan orde ARIMA. | Notebook 5, 6 |
| `hasil_baseline_validasi.csv` | Notebook 4 | MAPE, RMSE, dan MAE model dasar pada data validasi. | Notebook 5, 8 |
| `hasil_eksperimen_ga.csv` | Notebook 5 | Hasil 30 seed untuk tiap K dan tiap metode (sama panjang, kuantil, pencarian acak, Algoritma Genetika) pada data latih dan validasi. | Notebook 5, 8 |
| `batas_ga_per_seed.json` | Notebook 5 | Batas interval hasil Algoritma Genetika untuk setiap seed dan setiap K (data latih). | Notebook 5 |
| `hasil_ga_vs_baseline_validasi.csv` | Notebook 5 | Posisi GA-FTS terhadap seluruh model dasar pada data validasi. | Notebook 8 |
| `konfigurasi_ga.json` | Notebook 5 | Parameter Algoritma Genetika, daftar K, jumlah seed, K terpilih menurut validasi, seed terbaik menurut MAPE latih, dan batasnya. | Notebook 6 |
| `hasil_ga_uji_per_seed.csv` | Notebook 6 | MAPE pelatihan akhir dan MAPE uji untuk 30 seed pada tiap K. | Notebook 8 |
| `model_ga_akhir.json` | Notebook 6 | Model Algoritma Genetika hasil pelatihan ulang pada data latih dan validasi: seed, MAPE pelatihan akhir, dan batas interval untuk tiap K. | Notebook 7 |
| `hasil_uji_akhir.csv` | Notebook 6 | MAPE, RMSE, dan MAE seluruh model (18 model) pada data uji. | Notebook 7, 8 |
| `stabilitas_ga_uji.csv` | Notebook 6 | Sebaran MAPE uji Algoritma Genetika pada 30 seed untuk tiap K. | Notebook 8 |
| `uji_diebold_mariano.csv` | Notebook 6 | Hasil uji Diebold-Mariano GA-FTS (K = 20) terhadap empat pembanding. | Notebook 8 |
| `paket_model_web.json` | Notebook 7 | Paket model untuk aplikasi: batas, titik ramal, aturan, jumlah data, parameter, dan ringkasan evaluasi. | `App/app.py`, `src/ramalan.py` |

### 3.6 Folder `Notebook/`

Seluruh notebook harus dijalankan dengan folder `Notebook/` sebagai direktori kerja, karena mengimpor `config.py`.

| Berkas | Fungsi | Masukan utama | Keluaran utama |
|---|---|---|---|
| `config.py` | Menyimpan lokasi folder (Raw, Clean, Model, gambar), nama berkas mentah, nama komoditas, dan seed bawaan (42). Membuat folder keluaran bila belum ada. | Tidak ada | Konstanta untuk seluruh notebook |
| `1_problem_understanding.ipynb` | Latar belakang, bukti awal dari data, perumusan masalah, konteks penggunaan, gambaran metode, ruang lingkup, serta rancangan evaluasi dan kriteria keberhasilan. | Berkas mentah | Gambar awal, rancangan penelitian |
| `2_data_collection.ipynb` | Dokumentasi sumber data, jejak berkas (SHA-256), pemeriksaan struktur dan keutuhan berkas mentah, kamus data. | Berkas mentah | Pemeriksaan keutuhan |
| `3_preprocessing_eda.ipynb` | Penanganan hari kosong (tiga opsi dibandingkan, dipilih menghapus), deteksi anomali sesaat, penyimpanan data bersih, pembagian data 70%, 15%, 15%, dan eksplorasi pola (hari dalam minggu, harga identik, autokorelasi, sebaran harga). | Berkas mentah | Berkas pada `Dataset/Clean/` |
| `4_baseline_modeling.ipynb` | Pengujian fungsi metrik, model naive, moving average, regresi linear, perceptron berlapis, ARIMA, dan Fuzzy Time Series interval sama panjang. Seluruhnya diukur pada data validasi. | `pembagian_data.csv` | `konfigurasi_baseline.json`, `hasil_baseline_validasi.csv` |
| `5_ga_fts_modeling.ipynb` | Rancangan dan pengujian Algoritma Genetika, satu kali jalan contoh (K = 15), eksperimen 30 seed untuk K = 7, 10, 15, dan 20, diagnosis hasil, dan perbandingan dengan model dasar. | Data latih dan validasi | `hasil_eksperimen_ga.csv`, `konfigurasi_ga.json`, dan berkas lain pada `Model/` |
| `6_evaluation.ipynb` | Evaluasi akhir pada data uji (dibuka sekali): pelatihan ulang seluruh model pada data latih dan validasi, hasil MAPE, RMSE, dan MAE, rincian galat menurut hari, hari harga berubah, dan uji Diebold-Mariano. | Seluruh data dan konfigurasi terkunci | `model_ga_akhir.json`, `hasil_uji_akhir.csv`, `uji_diebold_mariano.csv` |
| `7_deployment_preparation.ipynb` | Rancangan sistem web, pengemasan model, pengujian modul peramalan dan kasus tepi, serta dokumentasi menjalankan aplikasi. | `model_ga_akhir.json` | `paket_model_web.json` |
| `8_interpretation_limitations.ipynb` | Lembar angka kunci, ringkasan temuan, dua belas pertanyaan yang mungkin diajukan penguji beserta jawabannya, keterbatasan, dan saran pengembangan. | Berkas pada `Model/` | Bahan laporan dan presentasi |

### 3.7 Folder `src/`

Modul Python yang dipakai bersama oleh notebook dan aplikasi.

| Berkas | Isi |
|---|---|
| `__init__.py` | Menandai `src` sebagai paket Python. Kosong. |
| `data_utils.py` | Fungsi `muat_pihps_lebar` (membaca berkas mentah PIHPS berbentuk lebar menjadi deret harga) dan `muat_data_bersih` (membaca CSV data bersih). |
| `metrics.py` | Fungsi `mape`, `rmse`, `mae`, dan `ringkas_metrik`. |
| `fts.py` | Fungsi `interval_sama_panjang` dan `fuzzifikasi`, serta kelas `FuzzyTimeSeriesChen`. |
| `ga.py` | Fungsi `jalankan_ga` (Algoritma Genetika), `mape_fts`, `lebar_ke_batas`, `perbaiki`, `batas_kuantil`, dan `pencarian_acak`. |
| `ramalan.py` | Kelas `PaketModel` (memuat paket model dan meramalkan), fungsi `hari_kerja_berikutnya`, dan konstanta `NAMA_HARI`. Dipakai oleh aplikasi web. |

### 3.8 Folder `xLain_Lain/img/`

Gambar hasil yang dihasilkan notebook, dipakai untuk laporan dan presentasi. Penamaan diawali nomor notebook asal, misalnya `1_harga_harian_dan_sebaran_perubahan.png`, `4_validasi_baseline.png`, `5_eksperimen_berulang.png`, `6_mape_uji_semua_model.png`, dan `6_ramalan_uji.png`.

---

## 4. Alur Kerja Sistematis

Pekerjaan dilakukan berurutan dan setiap tahap menghasilkan berkas yang dipakai tahap berikutnya.

1. Pemahaman masalah (Notebook 1): merumuskan masalah, tujuan, hipotesis, ruang lingkup, dan kriteria keberhasilan sebelum membuat model.
2. Pengumpulan data (Notebook 2): mengunduh data PIHPS, mencatat jejak berkas, dan memeriksa keutuhannya.
3. Pra-pemrosesan dan eksplorasi (Notebook 3): menghapus 44 hari kosong, mengeluarkan satu anomali, menyimpan data bersih, membagi data berurutan waktu, dan mengeksplorasi pola menggunakan data latih saja.
4. Model dasar (Notebook 4): menguji fungsi metrik, membangun seluruh model pembanding, dan mengukurnya pada data validasi.
5. Optimasi Algoritma Genetika (Notebook 5): merancang algoritma dengan parameter yang ditetapkan sebelum eksperimen, menguji modulnya, menjalankan 30 seed untuk tiap K, dan mendiagnosis hasilnya.
6. Evaluasi akhir (Notebook 6): mengunci protokol dan ekspektasi, melatih ulang seluruh model pada data latih dan validasi, membuka data uji satu kali, lalu mengukur dan menguji secara statistik.
7. Penerapan web (Notebook 7 dan `App/app.py`): mengemas model akhir, menguji modul peramalan, dan menjalankan aplikasi.
8. Analisis dan keterbatasan (Notebook 8): menyusun lembar angka kunci, pertanyaan penguji, keterbatasan, dan saran.

---

## 5. Penjelasan Algoritma dan Parameternya

### 5.1 Fuzzy Time Series Model Chen Orde Satu

Fuzzy Time Series mengubah deret harga menjadi deret himpunan fuzzy, mempelajari pola perpindahan antarhimpunan dari data latih, lalu memakai pola itu untuk meramalkan.

Langkah kerja (diimplementasikan pada `src/fts.py`):

1. Menentukan semesta pembicaraan, yaitu rentang dari harga terendah sampai tertinggi pada data latih.
2. Membagi semesta menjadi K interval berurutan. Setiap interval menjadi satu himpunan fuzzy bernama A1 sampai AK (dari harga paling rendah ke paling tinggi). Batas interval adalah K ditambah satu titik yang menaik tegas.
3. Fuzzifikasi: setiap harga dipetakan ke himpunan yang intervalnya memuat harga tersebut. Harga di luar semesta dipetakan ke himpunan terdekat (paling bawah atau paling atas).
4. Membentuk hubungan logika fuzzy (FLR) dari urutan himpunan pada data latih, misalnya himpunan A3 pada hari tertentu diikuti himpunan A4 pada pencatatan berikutnya.
5. Mengelompokkan FLR yang memiliki himpunan awal sama menjadi grup hubungan logika fuzzy (FLRG). Setiap himpunan tujuan dicatat satu kali (tanpa memperhatikan frekuensi), sesuai model Chen asli.
6. Meramalkan dan defuzzifikasi: untuk harga pencatatan sebelumnya, dicari himpunannya, lalu diambil grup FLRG-nya. Titik ramal adalah rata-rata titik tengah interval dari semua himpunan tujuan. Bila suatu himpunan tidak memiliki aturan, titik ramalnya adalah titik tengah himpunan itu sendiri.

Masukan dan keluaran:

| Komponen | Parameter | Penjelasan |
|---|---|---|
| `interval_sama_panjang(data, jumlah_interval, margin=0.0)` | `data`: deret harga latih. `jumlah_interval`: nilai K. `margin`: tambahan di bawah minimum dan di atas maksimum (bawaan 0). | Mengembalikan K ditambah satu titik batas sama panjang. |
| `fuzzifikasi(nilai, batas)` | `nilai`: satu atau banyak harga. `batas`: titik batas. | Mengembalikan indeks himpunan (mulai 0). |
| `FuzzyTimeSeriesChen(batas)` | `batas`: titik batas yang menaik tegas, minimal dua interval. | Membuat model. Menolak batas yang tidak sah. |
| `.fit(data_latih)` | `data_latih`: deret harga latih berurutan waktu. | Menghitung jumlah data per himpunan, jumlah transisi, FLRG, dan titik ramal. |
| `.ramal(nilai_kemarin)` | `nilai_kemarin`: harga pencatatan sebelumnya (satu atau banyak). | Mengembalikan ramalan harga pencatatan berikutnya. |
| `.tabel_aturan()` | Tidak ada. | Tabel himpunan, batas, jumlah data, jumlah transisi, himpunan tujuan, dan titik ramal. |

Sifat yang perlu dipahami:

- Peramalan hanya dapat berupa rata-rata titik tengah himpunan, sehingga akurasi dibatasi lebar interval. Karena itu menambah K menurunkan kesalahan (pada data validasi, K = 150 mencapai MAPE 4,72%), tetapi model menjadi tidak lagi bermakna sebagai himpunan fuzzy yang dapat dibaca.
- Titik ramal sering berada di tepi interval karena himpunan tujuan yang jarang terjadi ikut menarik rata-rata (model Chen asli tidak memakai bobot frekuensi).
- Himpunan pada harga tertinggi memiliki data yang sedikit sehingga aturannya kurang kuat.

### 5.2 Algoritma Genetika untuk Optimasi Batas Interval

Algoritma Genetika (`src/ga.py`, fungsi `jalankan_ga`) mencari batas interval yang meminimalkan MAPE Fuzzy Time Series pada data latih untuk jumlah interval K tertentu. Fungsi tujuannya patah-patah dan tidak dapat diturunkan (menggeser batas sedikit dapat tidak mengubah apa pun, lalu tiba-tiba memindahkan beberapa data ke himpunan lain), sehingga metode berbasis gradien tidak cocok.

#### 5.2.1 Representasi (Kromosom)

Kromosom adalah K proporsi lebar interval yang berjumlah satu. Ujung semesta tetap (harga latih terendah dan tertinggi), dan batas diperoleh dari penjumlahan kumulatif lebar (fungsi `lebar_ke_batas`). Dengan representasi ini batas selalu terurut dan selalu menutup seluruh semesta.

Setiap lebar harus minimal `faktor_lebar_min` dibagi K, artinya setiap interval minimal selebar 25% dari lebar pembagian sama panjang. Pelanggaran diperbaiki oleh fungsi `perbaiki`, yang mengubah lebar sehingga memenuhi batas minimum dan jumlah tepat satu.

#### 5.2.2 Fungsi Kecocokan (Fitness)

Fitness adalah MAPE Fuzzy Time Series pada data latih (diminimalkan), dihitung oleh fungsi cepat `mape_fts`. Fungsi ini telah diuji menghasilkan nilai identik dengan kelas `FuzzyTimeSeriesChen` pada K = 7, 10, 15, dan 20.

#### 5.2.3 Tahapan Algoritma

1. Populasi awal: sejumlah `ukuran_populasi` individu. Individu pertama adalah pembagian sama panjang, dan sisanya diambil acak dari distribusi Dirichlet (konsentrasi 4,0, konstanta internal) lalu diperbaiki agar memenuhi lebar minimum.
2. Evaluasi: menghitung MAPE latih setiap individu, lalu mengurutkan populasi.
3. Seleksi turnamen: untuk setiap kursi induk, diambil `ukuran_turnamen` individu acak dan dipilih yang MAPE-nya terkecil.
4. Crossover aritmetika: dengan peluang `peluang_crossover`, dua induk digabung menjadi anak dengan bobot acak (anak sama dengan alfa dikali induk pertama ditambah satu dikurangi alfa dikali induk kedua, dengan alfa acak antara 0 dan 1). Bila tidak terjadi crossover, anak menyalin induk pertama.
5. Mutasi: setiap lebar pada anak dengan peluang `peluang_mutasi` dikalikan faktor satu ditambah bilangan acak normal berrata-rata nol dan simpangan baku `sigma_mutasi`. Hasilnya diperbaiki agar memenuhi batasan.
6. Elitisme: sejumlah `elitisme` individu terbaik generasi sebelumnya disalin utuh ke generasi baru.
7. Pengulangan sampai `jumlah_generasi` generasi selesai (tanpa penghentian dini berdasarkan data validasi).
8. Keluaran: individu terbaik pada generasi terakhir.

Karena individu sama panjang masuk populasi awal dan elitisme dipakai, MAPE latih hasil Algoritma Genetika tidak pernah lebih buruk daripada interval sama panjang. Yang diuji pada data validasi dan uji adalah apakah keunggulan itu bertahan.

#### 5.2.4 Parameter Masukan `jalankan_ga`

| Parameter | Bawaan | Nilai yang dipakai | Penjelasan dan pengaruh |
|---|---|---|---|
| `data_latih` | wajib | harga latih (atau latih ditambah validasi pada evaluasi akhir) | Deret harga berurutan waktu. Menentukan ujung semesta dan fungsi kecocokan. |
| `k` | wajib | 7, 10, 15, 20 | Jumlah interval (himpunan fuzzy). Semakin besar, kesalahan cenderung menurun tetapi aturan makin banyak dan makin sulit dibaca. |
| `data_validasi` | tidak ada | hanya untuk diagnostik | Bila diisi, nilai validasi individu terbaik dicatat per generasi. Tidak memengaruhi evolusi. |
| `acuan_validasi` | tidak ada | hanya untuk diagnostik | Harga pencatatan sebelumnya untuk data validasi. Wajib bila `data_validasi` diisi. |
| `ukuran_populasi` | 60 | 60 | Jumlah individu per generasi. Lebih besar memperluas pencarian tetapi memperlama perhitungan. |
| `jumlah_generasi` | 150 | 150 | Jumlah putaran evolusi. Jumlah evaluasi fitness per jalan sama dengan `ukuran_populasi` dikali (`jumlah_generasi` ditambah satu), yaitu 9.060. |
| `peluang_crossover` | 0,9 | 0,9 | Peluang dua induk digabung. Nilai tinggi mempercepat pencampuran solusi. |
| `peluang_mutasi` | 0,2 | 0,2 | Peluang tiap lebar diubah. Menjaga keragaman populasi. |
| `sigma_mutasi` | 0,25 | 0,25 | Besar perubahan relatif saat mutasi. Terlalu besar membuat pencarian acak, terlalu kecil membuatnya macet. |
| `ukuran_turnamen` | 3 | 3 | Jumlah peserta tiap turnamen. Lebih besar berarti tekanan seleksi lebih kuat. |
| `elitisme` | 2 | 2 | Jumlah individu terbaik yang dijaga. |
| `faktor_lebar_min` | 0,25 | 0,25 | Lebar minimum interval sebagai pecahan dari lebar sama panjang. |
| `seed` | 42 | 42 sampai 71 | Pengacak bilangan. Mengubah seed mengubah jalannya pencarian. Hasil dengan seed sama dapat diulang persis. |

Seluruh parameter di atas ditetapkan sebelum eksperimen dan tidak disetel mengikuti hasil validasi. Mengubahnya berarti seluruh evaluasi harus diulang.

Keluaran `jalankan_ga` berupa kamus berisi:

| Kunci | Isi |
|---|---|
| `batas` | K ditambah satu titik batas terbaik. |
| `lebar` | K proporsi lebar terbaik. |
| `mape_latih` | MAPE latih individu terbaik. |
| `riwayat` | Tabel per generasi: `mape_latih_terbaik`, `mape_latih_rata2`, dan (bila diagnostik diaktifkan) `mape_validasi_terbaik`. |

Contoh pemanggilan:

```python
from src.ga import jalankan_ga

hasil = jalankan_ga(data_latih, k=20, ukuran_populasi=60, jumlah_generasi=150, seed=69)
batas_terbaik = hasil["batas"]
```

#### 5.2.5 Fungsi Pendukung pada `src/ga.py`

| Fungsi | Parameter | Fungsi |
|---|---|---|
| `mape_fts(batas, data_latih, acuan, aktual)` | `batas`: titik batas. `data_latih`: data untuk mempelajari aturan. `acuan`: harga pencatatan sebelumnya. `aktual`: harga hari itu. | MAPE Fuzzy Time Series cara cepat. |
| `lebar_ke_batas(lebar, bawah, atas)` | `lebar`: proporsi lebar. `bawah`, `atas`: ujung semesta. | Mengubah proporsi lebar menjadi titik batas. |
| `perbaiki(lebar, lebar_min)` | `lebar`: satu atau banyak kromosom. `lebar_min`: lebar minimum proporsional. | Memastikan lebar minimum terpenuhi dan jumlah satu. |
| `batas_kuantil(data_latih, k)` | `data_latih`, `k`. | Batas berfrekuensi sama (tiap interval berisi jumlah data latih yang kira-kira sama). Menolak batas yang tidak menaik tegas. |
| `pencarian_acak(data_latih, k, jumlah_sampel, seed=42, faktor_lebar_min=0.25)` | `jumlah_sampel`: banyak pembagian acak yang dicoba. | Pembanding tanpa evolusi: mengambil pembagian acak terbaik pada data latih. Dipakai dengan anggaran evaluasi yang sama dengan Algoritma Genetika (9.000 sampel). |

### 5.3 Model Pembanding

| Model | Cara kerja | Parameter yang dipilih (dengan data validasi) | Nilai terpilih |
|---|---|---|---|
| Naive | Harga berikutnya sama dengan harga pencatatan sebelumnya. | Tidak ada | Tidak ada |
| Moving average | Rata-rata k pencatatan terakhir. | k dari 2, 3, 5, 7, 10, 14 | 2 |
| Regresi linear | Regresi linear pada harga L pencatatan sebelumnya. | L dari 1, 2, 3, 5, 7, 10 | 7 |
| Perceptron berlapis | Satu lapis tersembunyi 16 neuron, masukan dan target dinormalisasi memakai rata-rata dan simpangan baku data latih, lima seed (42 sampai 46) dirata-ratakan, iterasi maksimum 3.000. | Lag | 5 |
| ARIMA | Dicocokkan pada data latih. Peramalan satu langkah memakai parameter tetap (tanpa pencocokan ulang). | p dari 0 sampai 3, q dari 0 sampai 2, d dari 0 atau 1 (dengan konstanta bila d = 0). Orde dipilih menurut AIC pada tiap d, lalu antar d menurut MAPE validasi. | (3,1,2) |
| FTS interval sama panjang | Fuzzy Time Series dengan pembagian sama panjang. | K dari 5, 7, 10, 15, 20, 30, 40, 60, 80, 100, 150. | K = 15 (rentang rancangan), K = 150 (rujukan batas atas) |
| FTS kuantil | Fuzzy Time Series dengan pembagian berfrekuensi sama. | K sama dengan Algoritma Genetika | K = 7, 10, 15, 20 |
| Pencarian acak | Mencoba 9.000 pembagian acak dan mengambil yang terbaik pada data latih. | Jumlah sampel | 9.000 |

### 5.4 Metrik dan Pengujian Statistik

Metrik (`src/metrics.py`):

| Metrik | Definisi | Satuan |
|---|---|---|
| MAPE | Rata-rata dari selisih mutlak harga aktual dan prediksi dibagi harga aktual, dinyatakan dalam persen. | Persen |
| RMSE | Akar dari rata-rata kuadrat selisih harga aktual dan prediksi. Lebih menghukum kesalahan besar. | Rupiah per kilogram |
| MAE | Rata-rata selisih mutlak harga aktual dan prediksi. | Rupiah per kilogram |

Uji Diebold-Mariano (Notebook 6):

- Kerugian yang dibandingkan adalah kesalahan persentase absolut (APE) tiap hari uji.
- Varians jangka panjang dihitung dengan metode Newey-West (lag sama dengan pembulatan ke bawah dari 4 dikali (n dibagi 100) pangkat 2 per 9, yaitu 4 untuk n = 263) dengan koreksi Harvey untuk sampel kecil, dan nilai p dua sisi dari distribusi t.
- Pembandingan: GA-FTS (K = 20) terhadap naive, ARIMA, Fuzzy Time Series sama panjang, dan Fuzzy Time Series kuantil.
- Ambang signifikansi 0,05 dikoreksi dengan Bonferroni menjadi 0,0125 untuk empat pembandingan.
- Selisih APE negatif berarti GA-FTS memiliki kesalahan lebih kecil.

---

## 6. Protokol Evaluasi

1. Pembagian data berurutan waktu (tidak diacak): 70% latih (1.221 hari, 2 Januari 2020 sampai 6 November 2024), 15% validasi (261 hari, 7 November 2024 sampai 6 November 2025), dan 15% uji (263 hari, 7 November 2025 sampai 10 November 2026).
2. Peramalan satu langkah: harga setiap hari diramalkan dari harga aktual pencatatan sebelumnya. Model tidak dilatih ulang selama pengukuran.
3. Data latih dipakai untuk mempelajari aturan dan menghitung kecocokan Algoritma Genetika. Data validasi dipakai untuk memilih konfigurasi model dasar dan jumlah interval. Data uji dibuka satu kali pada Notebook 6.
4. Parameter Algoritma Genetika ditetapkan sebelum eksperimen dan data validasi tidak memengaruhi evolusi.
5. Seed terbaik dipilih menurut MAPE pada data pelatihan, bukan menurut data validasi atau uji.
6. Pada evaluasi akhir, seluruh model dilatih ulang pada gabungan data latih dan validasi (1.482 hari).
7. Ekspektasi hasil dicatat sebelum data uji dibuka (Notebook 6, bagian 0.3), dan dilaporkan apa adanya setelah hasil diketahui.
8. Keputusan yang diambil setelah melihat sebagian hasil dicatat secara terbuka pada Notebook 8 bagian 3.6.

---

## 7. Hasil

### 7.1 Data Validasi (Notebook 4 dan 5)

| Model | MAPE validasi (%) |
|---|---|
| ARIMA(3,1,2) | 3,67 |
| Regresi linear (lag 7) | 3,76 |
| Naive | 3,85 |
| FTS interval sama panjang (K = 150, rujukan) | 4,72 |
| Perceptron berlapis | 4,97 |
| Moving average (k = 2) | 5,22 |
| FTS interval sama panjang (K = 15) | 8,51 |

MAPE validasi rata-rata 30 seed per K:

| K | Sama panjang | Kuantil | Pencarian acak | Algoritma Genetika | Perbaikan GA terhadap sama panjang |
|---|---|---|---|---|---|
| 7 | 12,15 | 10,75 | 9,61 | 9,86 | 18,79% |
| 10 | 8,77 | 6,27 | 8,06 | 7,56 | 13,84% |
| 15 | 8,51 | 6,87 | 6,81 | 6,42 | 24,59% |
| 20 | 9,14 | 6,09 | 6,52 | 6,08 | 33,45% |

Temuan penting pada data validasi: Algoritma Genetika berhasil mengoptimasi data latih (MAPE latih lebih baik daripada kuantil pada seluruh seed di semua K), tetapi keunggulannya atas pembagian kuantil tidak konsisten pada data validasi (unggul pada K = 7 dan 15, imbang pada K = 20, kalah pada K = 10).

### 7.2 Data Uji (Notebook 6)

| Model | MAPE (%) | RMSE | MAE |
|---|---|---|---|
| Regresi linear (lag 7) | 3,67 | 4.019,05 | 2.250,89 |
| ARIMA(3,1,2) | 3,71 | 4.037,17 | 2.271,98 |
| Naive | 3,86 | 4.071,29 | 2.305,32 |
| Perceptron berlapis | 4,58 | 4.504,80 | 2.757,71 |
| FTS interval sama panjang (K = 150) | 4,59 | 4.397,43 | 2.733,11 |
| Moving average (k = 2) | 5,19 | 4.929,94 | 3.076,90 |
| GA-FTS (K = 20) | 5,31 | 4.863,81 | 3.191,96 |
| GA-FTS (K = 15) | 5,50 | 4.783,57 | 3.267,76 |
| FTS interval sama panjang (K = 20) | 5,95 | 4.756,68 | 3.404,82 |
| GA-FTS (K = 10) | 6,21 | 5.372,80 | 3.891,91 |
| FTS kuantil (K = 20) | 6,70 | 5.181,93 | 3.919,90 |
| FTS kuantil (K = 15) | 7,34 | 5.753,71 | 4.447,42 |
| FTS interval sama panjang (K = 15) | 7,43 | 5.555,17 | 4.091,77 |
| FTS kuantil (K = 10) | 7,62 | 6.640,28 | 4.838,62 |
| FTS interval sama panjang (K = 10) | 7,97 | 5.758,99 | 4.474,89 |
| GA-FTS (K = 7) | 9,43 | 8.574,30 | 6.206,28 |
| FTS interval sama panjang (K = 7) | 11,02 | 7.305,04 | 5.867,40 |
| FTS kuantil (K = 7) | 14,05 | 10.116,24 | 8.064,45 |

GA-FTS dibandingkan pembagian lain pada K yang sama (data uji):

| K | MAPE GA-FTS | MAPE sama panjang | MAPE kuantil | Turun terhadap sama panjang | Turun terhadap kuantil | RMSE GA lebih baik | MAE GA lebih baik |
|---|---|---|---|---|---|---|---|
| 7 | 9,43 | 11,02 | 14,05 | 14,35% | 32,85% | Tidak | Tidak |
| 10 | 6,21 | 7,97 | 7,62 | 22,09% | 18,48% | Ya | Ya |
| 15 | 5,50 | 7,43 | 7,34 | 25,97% | 25,05% | Ya | Ya |
| 20 | 5,31 | 5,95 | 6,70 | 10,76% | 20,75% | Tidak | Ya |

Stabilitas Algoritma Genetika pada data uji (30 seed per K):

| K | MAPE uji rata-rata | Simpangan baku | Minimum | Maksimum | Seed terpilih (menurut MAPE latih) |
|---|---|---|---|---|---|
| 7 | 9,33 | 0,30 | 8,35 | 9,68 | 9,43 |
| 10 | 6,48 | 0,30 | 5,87 | 7,36 | 6,21 |
| 15 | 5,41 | 0,22 | 5,00 | 5,96 | 5,50 |
| 20 | 5,16 | 0,24 | 4,60 | 5,64 | 5,31 |

Uji Diebold-Mariano, GA-FTS (K = 20):

| Pembanding | Rata-rata selisih APE (poin) | Statistik DM | Nilai p | Kesimpulan (ambang 0,0125) |
|---|---|---|---|---|
| Naive | 1,4528 | 5,9860 | mendekati 0 | GA-FTS lebih buruk |
| ARIMA(3,1,2) | 1,5967 | 6,7298 | mendekati 0 | GA-FTS lebih buruk |
| FTS sama panjang (K = 20) | -0,6399 | -1,9336 | 0,0542 | Tidak berbeda nyata |
| FTS kuantil (K = 20) | -1,3896 | -3,1092 | 0,0021 | GA-FTS lebih baik |

MAPE uji menurut hari pencatatan (%):

| Hari | GA-FTS (K = 20) | Naive |
|---|---|---|
| Senin | 7,56 | 6,81 |
| Selasa | 5,24 | 3,53 |
| Rabu | 5,31 | 3,50 |
| Kamis | 4,42 | 2,79 |
| Jumat | 3,99 | 2,62 |

Sebanyak 16 dari 263 hari uji (6,1%) berharga sama dengan pencatatan sebelumnya. Bila hanya hari harga berubah yang dihitung, MAPE naive 4,11% dan GA-FTS 5,42%, sehingga kesimpulan tidak berubah.

### 7.3 Pemeriksaan Ekspektasi yang Dikunci Sebelum Data Uji Dibuka

| Ekspektasi | Hasil |
|---|---|
| GA-FTS lebih baik daripada interval sama panjang pada K yang sama | Terbukti sebagian: terbukti menurut MAPE pada keempat K, tetapi secara statistik pada K = 20 belum nyata (p = 0,054), dan menurut RMSE tidak pada K = 7 dan K = 20. |
| GA-FTS tidak berbeda nyata dari kuantil pada K = 20 | Tidak terbukti: GA-FTS lebih baik secara nyata (p = 0,0021). |
| GA-FTS lebih buruk daripada naive dan ARIMA | Terbukti pada keduanya. |
| Hari Senin menghasilkan galat terbesar pada seluruh model | Terbukti pada empat dari lima model yang dirinci. Pengecualiannya Fuzzy Time Series interval sama panjang. |

---

## 8. Aplikasi Web

Aplikasi dibangun dengan Streamlit (`App/app.py`) dan memakai modul `src/ramalan.py`. Aplikasi memakai model yang sama dengan model yang dievaluasi dan tidak melatih ulang apa pun.

Lima tab pada aplikasi:

| Tab | Fungsi |
|---|---|
| Prediksi | Pengguna memasukkan tanggal dan harga pencatatan terakhir. Aplikasi menampilkan prediksi pencatatan hari kerja berikutnya, himpunan fuzzy dan aturan yang dipakai, perkiraan rentang kesalahan tipikal (berdasarkan MAPE pengujian), pembanding naive, dan peringatan khusus bila hari berikutnya adalah Senin atau harga berada di luar rentang yang dikenal model. |
| Riwayat dan Ramalan | Grafik harga aktual dan ramalan satu langkah, dengan pilihan jumlah hari dan tampilan batas interval. |
| Aturan Fuzzy | Tabel 20 himpunan beserta batas, jumlah data pelatihan, himpunan tujuan, dan titik ramal, serta grafik jumlah data per himpunan. |
| Perbandingan Model | Tabel dan grafik hasil uji seluruh model, serta MAPE tiap hari pencatatan. |
| Tentang | Sumber data, metode, evaluasi, dan keterbatasan. |

Penjelasan perilaku aplikasi:

- Tanggal prediksi selalu hari kerja berikutnya setelah tanggal yang dimasukkan. Sumber data hanya mencatat hari kerja, sehingga tidak ada prediksi untuk Sabtu dan Minggu. Hari libur nasional tidak dikenali.
- Riwayat data pada aplikasi berakhir pada 10 November 2026 (akhir data yang diunduh). Untuk meramalkan hari yang lebih baru, pengguna memasukkan tanggal dan harga terbaru secara manual.
- Hari Senin diberi peringatan karena pada data, perubahan harga dari Jumat ke Senin jauh lebih besar daripada hari lain.
- Aplikasi menampilkan secara terbuka bahwa model naive lebih akurat daripada GA-FTS pada data uji.

Cara menjalankan: lihat bagian 9.

---

## 9. Cara Menjalankan Ulang

### 9.1 Prasyarat

- Python 3.13 (versi yang digunakan pada pengembangan: 3.13.11).
- Paket pada `requirements.txt`, antara lain numpy, pandas, matplotlib, scipy, statsmodels, scikit-learn, streamlit, openpyxl, psutil, dan ipykernel.
- Berkas mentah `dataset_harga_cabai_rawit_merah_jatim_pihps.xlsx` pada folder `Dataset/Raw/`.

### 9.2 Pemasangan Lingkungan

Dari folder utama proyek:

```
python -m venv z_kb_fp
```

Aktifkan lingkungan:

- Windows PowerShell: `z_kb_fp\Scripts\Activate.ps1`
- Windows Command Prompt: `z_kb_fp\Scripts\activate.bat`
- Linux atau macOS: `source z_kb_fp/bin/activate`

Pasang paket:

```
pip install -r requirements.txt
```

### 9.3 Menjalankan Notebook

1. Buka notebook dengan folder `Notebook/` sebagai direktori kerja (pengaturan bawaan Jupyter atau VS Code bila notebook dibuka dari folder tersebut).
2. Jalankan berurutan dari Notebook 1 sampai 8. Setiap notebook bergantung pada berkas yang dihasilkan notebook sebelumnya.
3. Perkiraan waktu pada komputer pengembangan: eksperimen berulang pada Notebook 5 sekitar 4 menit, dan pelatihan ulang Algoritma Genetika pada Notebook 6 sekitar 2 menit. Notebook lain berjalan dalam hitungan detik.
4. Notebook 6 membuka data uji. Notebook ini dirancang untuk dijalankan sekali setelah seluruh konfigurasi terkunci. Menjalankannya berulang sambil mengubah konfigurasi menggugurkan keabsahan evaluasi.

### 9.4 Menjalankan Aplikasi Web

Setelah Notebook 7 selesai (berkas `Model/paket_model_web.json` terbentuk), dari folder utama proyek dengan lingkungan aktif:

```
streamlit run App/app.py
```

Aplikasi terbuka pada alamat lokal yang ditampilkan di terminal. Bila `paket_model_web.json` dibuat ulang, muat ulang aplikasi.

### 9.5 Reproduksibilitas

- Seed bawaan: 42 (`Notebook/config.py`).
- Algoritma Genetika: seed 42 sampai 71 (30 seed) untuk tiap K. Pencarian acak memakai seed yang digeser 1.000 agar saling bebas dari Algoritma Genetika.
- Perceptron berlapis: seed 42 sampai 46.
- Sidik digital SHA-256 berkas mentah dicatat pada Notebook 2. Bila nilainya berbeda, berkas mentah telah berubah dan seluruh hasil harus dijalankan ulang.

### 9.6 Masalah yang Sering Terjadi

| Gejala | Penyebab dan penanganan |
|---|---|
| Kesalahan saat mengimpor `config` atau `src` | Notebook tidak dijalankan dengan `Notebook/` sebagai direktori kerja, atau `src/__init__.py` tidak ada. |
| Kesalahan impor `statsmodels` | Paket belum terpasang. Jalankan pemasangan dari `requirements.txt`. |
| Sel Notebook 5 atau 6 tidak menemukan variabel | Kernel dimulai ulang di tengah notebook. Jalankan ulang sel dari awal notebook tersebut. |
| Aplikasi menampilkan berkas tidak ditemukan | Notebook 3 sampai 7 belum dijalankan. |

---

## 10. Pembagian Tugas Tim

Tim terdiri atas lima anggota. Pembagian ini dimaksudkan agar setiap anggota mempelajari secara mendalam tahap yang menjadi tanggung jawabnya dan dapat mempertanggungjawabkannya, sekaligus memahami seluruh alur proyek. Penilaian presentasi dan tanya jawab bersifat individu, sehingga setiap anggota harus mampu menjelaskan bagian tanggung jawabnya tanpa bantuan, dan mampu menjelaskan alur keseluruhan.

### 10.1 Prinsip

1. Setiap tahap memiliki satu penanggung jawab utama (PIC) dan satu pendamping. Pendamping memeriksa pekerjaan PIC dan harus mampu menjelaskan tahap tersebut bila PIC berhalangan.
2. Setiap anggota menjadi PIC pada satu kelompok tahap dan pendamping pada kelompok tahap lain.
3. Setiap anggota wajib memahami alur keseluruhan (bagian 4), angka-angka utama (bagian 1.5 dan 7), dan keterbatasan (bagian 11).
4. Setiap anggota wajib mampu menjalankan ulang notebook dan berkas yang menjadi tanggung jawabnya dari awal dan menjelaskan setiap sel.
5. Kontribusi dicatat melalui riwayat commit Git atas nama masing-masing pada berkas tahap tanggung jawabnya.

### 10.2 Ringkasan Pembagian

| Tahap | Notebook dan berkas | PIC | Pendamping |
|---|---|---|---|
| 1. Pemahaman masalah, rumusan, rancangan evaluasi | Notebook 1 | Gerald | Rafael |
| 2. Pengumpulan data, pra-pemrosesan, eksplorasi | Notebook 2 dan 3, `src/data_utils.py`, `Dataset/` | Vincent | Gerald |
| 3. Metrik, model dasar, dan Fuzzy Time Series | Notebook 4, `src/metrics.py`, `src/fts.py` | David | Andro |
| 4. Algoritma Genetika dan eksperimen | Notebook 5, `src/ga.py` | Andro | David |
| 5. Evaluasi akhir, uji statistik, dan penerapan web | Notebook 6 dan 7, `src/ramalan.py`, `App/app.py` | Rafael | Vincent |
| 6. Analisis, dokumentasi, laporan, dan presentasi | Notebook 8, `README.md`, laporan, slide | Bersama (koordinator: Gerald) | Seluruh anggota |

### 10.3 Rincian per Anggota

#### Gerald

- Tanggung jawab utama: Notebook 1 (pemahaman masalah). Koordinator proyek, penjaga konsistensi dokumentasi (README, laporan, slide), dan pendamping tahap pengumpulan serta pra-pemrosesan data.
- Yang wajib dikuasai:
  - Latar belakang, rumusan masalah, tujuan, hipotesis kerja, dan konteks penggunaan sistem.
  - Ruang lingkup, asumsi, dan batasan.
  - Kriteria keberhasilan, protokol evaluasi, dan ekspektasi yang dikunci sebelum data uji dibuka.
  - Klaim akhir yang dapat dipertanggungjawabkan dan keterbatasannya.
- Pertanyaan penguji yang menjadi tanggung jawabnya (Notebook 8, bagian 2.2): pertanyaan 1 (mengapa memakai Fuzzy Time Series dan Algoritma Genetika bila model sederhana lebih akurat), pertanyaan 2 (keunikan proyek), dan pertanyaan 9 (generalisasi ke komoditas atau wilayah lain).
- Bukti pertanggungjawaban: mampu menjalankan ulang Notebook 1 dan menjelaskan setiap angka bukti awalnya (koefisien variasi, rasio harga, persentase hari berubah lebih dari 10%).

#### Vincent

- Tanggung jawab utama: Notebook 2 dan 3, `src/data_utils.py`, dan folder `Dataset/`. Pendamping tahap evaluasi akhir dan penerapan web.
- Yang wajib dikuasai:
  - Sumber data PIHPS, parameter pengunduhan, struktur berkas lebar, dan pemeriksaan keutuhan (tanggal, hari kerja, sel kosong).
  - Tiga opsi penanganan hari kosong (hapus, isi harga sebelumnya, interpolasi) dan alasan memilih menghapus.
  - Aturan deteksi anomali sesaat (ambang 0,20 dan 0,10) dan alasan mengeluarkan titik 21 Agustus 2020.
  - Pembagian data 70%, 15%, 15% berurutan waktu dan alasan tidak diacak.
  - Temuan eksplorasi: efek hari Senin, rentetan harga identik, autokorelasi, dan sebaran harga yang condong ke kanan.
- Pertanyaan penguji yang menjadi tanggung jawabnya: pertanyaan 7 (satu langkah dan hari kerja saja), pertanyaan 8 (hari Senin), dan pertanyaan 11 (hari berharga sama).
- Bukti pertanggungjawaban: mampu membangun ulang `harga_cabai_rawit_merah_bersih.csv`, `catatan_pembersihan.csv`, dan `pembagian_data.csv` dari berkas mentah.

#### David

- Tanggung jawab utama: Notebook 4, `src/metrics.py`, dan `src/fts.py`. Pendamping tahap Algoritma Genetika.
- Yang wajib dikuasai:
  - Definisi dan perbedaan MAPE, RMSE, dan MAE, serta protokol peramalan satu langkah.
  - Cara kerja dan hasil naive, moving average, regresi linear, perceptron berlapis, dan ARIMA, termasuk alasan hasilnya hampir sama dengan naive.
  - Fuzzy Time Series model Chen langkah demi langkah: semesta, interval, fuzzifikasi, FLR, FLRG, dan defuzzifikasi, serta cara membaca tabel aturan.
  - Alasan kesalahan menurun saat K membesar, sifat titik ramal di tepi interval, dan alasan K = 150 hanya menjadi rujukan.
- Pertanyaan penguji yang menjadi tanggung jawabnya: pertanyaan 5 (mengapa MAPE) dan pertanyaan 6 (mengapa K = 20 dan mengapa tidak lebih banyak interval).
- Bukti pertanggungjawaban: mampu menghitung dengan tangan satu contoh Fuzzy Time Series kecil (misalnya enam harga dan empat interval) dan mencocokkannya dengan keluaran `FuzzyTimeSeriesChen`.

#### Andro

- Tanggung jawab utama: Notebook 5 dan `src/ga.py`. Pendamping tahap metrik, model dasar, dan Fuzzy Time Series.
- Yang wajib dikuasai:
  - Representasi kromosom (proporsi lebar), fungsi kecocokan, dan seluruh operator (inisialisasi, seleksi turnamen, crossover aritmetika, mutasi, elitisme, perbaikan).
  - Seluruh parameter `jalankan_ga` (bagian 5.2.4), pengaruh masing-masing, dan alasan parameter ditetapkan sebelum eksperimen.
  - Pembanding yang adil (sama panjang, kuantil, pencarian acak) dan alasan diperlukan.
  - Hasil eksperimen 30 seed, diagnosis MAPE latih dibandingkan validasi, gejala overfitting ringan, sebaran lebar pada K = 10, dan prosedur memilih seed menurut MAPE latih.
- Pertanyaan penguji yang menjadi tanggung jawabnya: pertanyaan 3 (apakah Algoritma Genetika berguna) dan pertanyaan 4 (pencegahan kebocoran data dan overfitting).
- Bukti pertanggungjawaban: mampu menjalankan `jalankan_ga` dengan seed berbeda dan menjelaskan kurva evolusi yang dihasilkan, serta menjelaskan setiap baris fungsinya.

#### Rafael

- Tanggung jawab utama: Notebook 6 dan 7, `src/ramalan.py`, dan `App/app.py`. Pendamping tahap pemahaman masalah.
- Yang wajib dikuasai:
  - Alasan data uji dibuka satu kali, pelatihan ulang pada data latih dan validasi, dan pemilihan seed tanpa melihat data uji.
  - Seluruh hasil uji (bagian 7.2), perbedaan hasil menurut MAPE, RMSE, dan MAE, dan pemeriksaan ekspektasi.
  - Uji Diebold-Mariano: tujuan, kerugian yang dipakai, koreksi Newey-West, Harvey, dan Bonferroni, serta cara membaca nilai p (termasuk p = 0,054).
  - Rincian galat menurut hari dan hari harga berubah.
  - Pengemasan model menjadi `paket_model_web.json`, cara kerja `PaketModel`, kasus tepi, struktur dan fitur aplikasi, serta cara menjalankannya.
- Pertanyaan penguji yang menjadi tanggung jawabnya: pertanyaan 10 (arti p = 0,054) dan pertanyaan 12 (manfaat praktis dan pencegahan pengguna tertipu).
- Bukti pertanggungjawaban: mampu menjalankan aplikasi dari awal pada komputer lain dan memperagakan seluruh tab, termasuk peringatan hari Senin dan harga di luar rentang.

### 10.4 Kewajiban Bersama

1. Seluruh anggota membaca bagian 1, 4, 6, 7, dan 11 dan mampu menjelaskannya secara ringkas.
2. Sebelum presentasi, dilakukan sesi saling mengajar: setiap PIC menjelaskan tahapnya kepada anggota lain selama sekitar 10 menit, lalu pendampingnya mengajukan pertanyaan.
3. Dilakukan simulasi tanya jawab memakai dua belas pertanyaan pada Notebook 8 bagian 2.2, dengan penanya bukan penanggung jawab pertanyaan tersebut.
4. Setiap anggota menyiapkan jawaban atas pertanyaan tentang seluruh tahap, bukan hanya tahapnya sendiri, karena penguji dapat menanyakan bagian mana pun kepada siapa pun.
5. Penulisan laporan dibagi mengikuti tahap tanggung jawab masing-masing (lihat rancangan bab laporan), dan setiap bab ditinjau oleh pendamping tahap terkait.

---

## 11. Keterbatasan

Data:

1. Hanya satu komoditas, satu wilayah, dan satu sumber (PIHPS), tanpa verifikasi silang ke sumber lain.
2. Pencatatan hanya pada hari kerja. Hari libur memuat data kosong atau, sejak 2023 diduga, pengulangan harga terakhir.
3. Satu titik (21 Agustus 2020) dikeluarkan sebagai anomali tanpa dapat memverifikasi harga aslinya.

Metode:

4. Hanya Fuzzy Time Series model Chen orde satu asli tanpa pembobotan frekuensi.
5. Fitness Algoritma Genetika adalah MAPE data latih, sehingga hasilnya tidak searah pada RMSE dan MAE.
6. Parameter Algoritma Genetika sengaja tidak disetel. Pada data validasi K = 10, sebagian seed tampak berhenti pada pembagian yang lebih buruk (diduga akibat konvergensi dini, tidak diselidiki).
7. Jumlah interval dibatasi pada K = 7, 10, 15, dan 20.

Evaluasi:

8. Hanya satu periode uji (263 hari).
9. Uji statistik hanya dilakukan pada K = 20 dengan empat pembandingan. Penurunan MAPE pada K lain dan selisih kecil antara naive, ARIMA, dan regresi linear tidak diuji.
10. Hasil validasi dan uji tidak sepenuhnya searah, sehingga kesimpulan antar periode belum stabil.

Penerapan:

11. Riwayat data pada aplikasi berakhir pada 10 November 2026 dan tidak diperbarui otomatis.
12. Aplikasi tidak melatih ulang model dan tidak mengenali hari libur nasional.
13. Aplikasi belum diuji oleh pengguna sebenarnya.

---

## 12. Sumber Data dan Catatan Penggunaan

- Sumber data: Pusat Informasi Harga Pangan Strategis (PIHPS) Nasional, Bank Indonesia (bi.go.id/hargapangan).
- Parameter pengunduhan: menu Tabel Harga, Pasar Tradisional, Berdasarkan Daerah; komoditas Cabai Rawit Merah; Provinsi Jawa Timur; laporan harian; 1 Januari 2020 sampai 10 November 2026; satuan rupiah per kilogram.
- Proyek ini dibuat untuk keperluan akademik. Hasil peramalan bukan saran perdagangan atau investasi. Model yang paling akurat pada data uji adalah regresi linear, ARIMA, dan naive, sehingga untuk keputusan yang menuntut akurasi, model tersebut lebih layak dipertimbangkan daripada GA-FTS.

---

## 13. Glosarium

| Istilah | Penjelasan |
|---|---|
| Semesta pembicaraan | Rentang harga yang dibagi menjadi interval, dari harga latih terendah sampai tertinggi. |
| Himpunan fuzzy | Satu interval harga yang diberi nama (A1 sampai AK). |
| Fuzzifikasi | Memetakan harga ke himpunan fuzzy yang memuatnya. |
| FLR | Hubungan logika fuzzy: himpunan pada satu pencatatan diikuti himpunan tertentu pada pencatatan berikutnya. |
| FLRG | Kumpulan FLR dengan himpunan awal yang sama. |
| Defuzzifikasi | Mengubah himpunan tujuan menjadi angka harga ramalan (rata-rata titik tengah). |
| Kromosom | Satu kandidat solusi pada Algoritma Genetika (K proporsi lebar interval). |
| Fitness | Ukuran kualitas kromosom (di sini MAPE latih, makin kecil makin baik). |
| Seleksi turnamen | Memilih induk dengan mengadu beberapa individu acak. |
| Crossover | Menggabungkan dua induk menjadi anak. |
| Mutasi | Mengubah sebagian gen secara acak untuk menjaga keragaman. |
| Elitisme | Menjaga individu terbaik agar tidak hilang antargenerasi. |
| Seed | Bilangan awal pembangkit acak yang membuat hasil dapat diulang. |
| Data latih, validasi, uji | Bagian data untuk membangun model, memilih konfigurasi, dan menilai akhir (satu kali). |
| MAPE, RMSE, MAE | Ukuran kesalahan peramalan (lihat bagian 5.4). |
| Naive | Model pembanding yang mengulang harga pencatatan sebelumnya. |
| Overfitting | Model terlalu cocok dengan data latih sehingga kurang baik pada data baru. |
| Uji Diebold-Mariano | Uji statistik untuk membandingkan akurasi peramalan dua model. |
| Koreksi Bonferroni | Penyesuaian ambang signifikansi bila beberapa pengujian dilakukan sekaligus. |
