# Data Dictionary & Schema (`DATA.md`)

Dokumentasi ini menjelaskan skema dataset mentah (*raw schema*), aturan pembersihan (*data cleaning*), serta struktur *feature matrix* dan artefak evaluasi di ketiga *pipeline*.

> **Privasi & Ketentuan Penggunaan:** Dataset ini berasal dari rekam medis elektronik (*Electronic Medical Records / EMR*). Data aktual tidak dipublikasikan di repositori publik. Penggunaan dataset terbatas untuk tugas Project Pasca-UTS mata kuliah **Data Science** (Kelas MMI — Kelompok 1: Novita Kumishaela Wulandari, Wenang Herdama Sugiyanto, Syaujiliah Hadie Ahsana, dan Dony Rahmad Agung Saputro). Permintaan akses salinan data dapat dikirimkan ke `syauqillahhadieahsana@mail.ugm.ac.id`.

---

## 1. Manajemen Penyimpanan & Temporal Split

### Struktur Direktori & Version Control
* **Raw Dataset:** Tersimpan secara lokal di `data/medis_jalan.csv` (dikecualikan oleh `.gitignore`).
* **Output & Artefak:** Seluruh hasil *preprocessing*, *feature matrix*, dan *scoring* disimpan ke direktori `hasil/` di masing-masing folder *pipeline* (dikecualikan oleh `.gitignore`).
* **Locked Metrics:** Nilai metrik evaluasi final yang telah dikunci terdokumentasi di `RINGKASAN.md` pada tiap *pipeline*.

### Pembagian Dataset (*Temporal Split*)
Ketiga *pipeline* menggunakan batasan tanggal yang konsisten untuk mencegah *data leakage*:
* **Training Set:** 5 Juli 2018 – 30 April 2019
* **Validation Set:** 1 Mei 2019 – 31 Agustus 2019
* **Hold-out Test Set:** 1 September 2019 – 5 Desember 2019

### Aturan Filter Dasar
* **Valid Visits Only:** Kunjungan yang dibatalkan (*void*) ditandai oleh nilai `FD_TGL_VOID` selain `3000-01-01`. Seluruh baris *void* dieliminasi sebelum tahap *preprocessing* lanjutan.

---

## 2. Raw Schema (`data/medis_jalan.csv`)

Setiap baris merepresentasikan **satu registrasi kunjungan rawat jalan**. Seluruh kolom kode identitas wajib dibaca sebagai `string` (*text*) saat proses *ingestion* untuk mempertahankan *leading zeros*. Dokumen ini tidak memuat nilai data pasien aktual.

| Nama Kolom | Tipe Data | Deskripsi | Format / Catatan |
| :--- | :--- | :--- | :--- |
| `FS_KD_REG` | `string` | Primary key registrasi kunjungan | Kode registrasi |
| `FD_TGL_MASUK` | `date` | Tanggal registrasi masuk | `YYYY-MM-DD` |
| `FS_JAM_MASUK` | `time` | Waktu registrasi masuk (zona UTC) | `HH:MM:SS` |
| `FS_KD_LAYANAN` | `string` | Kode unit/poliklinik | Kode layanan |
| `FS_NM_LAYANAN` | `string` | Nama unit/poliklinik | Nama layanan |
| `FS_KD_KELAS` | `integer` | Kelas perawatan | Kode kelas |
| `FS_KD_TIPE_JAMINAN` | `string` | Jenis penjamin / metode pembayaran | Kode jaminan |
| `FS_KD_STATUS_PESERTA` | `string` | Status kepesertaan jaminan | Kode status |
| `FS_KD_CARA_MASUK_DK` | `string` | Metode/jalur masuk pasien | Kode cara masuk |
| `FS_KD_RUJUKAN` | `string` | Kode asal rujukan | Kode rujukan |
| `FS_KD_JENIS_INAP` | `string` | Flag jenis rawat pada registrasi jalan | Kode |
| `FS_REG_IBU` | `string` | Referensi nomor registrasi terkait | Kode |
| `FS_KD_SMF` | `string` | Kode Staf Medis Fungsional (SMF) | Kode |
| `FS_KD_MEDIS` | `string` | Kode dokter (*audit key*, dikecualikan dari fitur model) | Kode dokter |
| `FS_NOMOR_RUJUKAN` | `string` | Nomor surat rujukan | Nomor |
| `FD_TGL_RUJUKAN` | `date` | Tanggal surat rujukan | `YYYY-MM-DD` |
| `FS_KD_ICD` | `string` | Kode diagnosis ICD (jika terisi) | Kode ICD |
| `FD_TGL_VOID` | `date` | Status pembatalan (`3000-01-01` = valid / tidak batal) | `YYYY-MM-DD` |
| `FS_KD_PETUGAS_KELUAR_FIRST` | `string` | Kode petugas administrasi keluar pertama | Kode |
| `FS_MR` | `string` | Nomor Rekam Medis (*audit key*, dikecualikan dari fitur model) | Nomor RM |
| `FS_NM_PEG` | `string` | Nama lengkap dokter (*di-anonymize* menjadi inisial saat ekspor) | Nama |
| `FS_NM_PASIEN` | `string` | Nama pasien (*di-drop* dan tidak pernah diekspor) | Nama |
| `FS_DIAGNOSA` | `string` | Teks diagnosis bebas (sering mengandung tag HTML bawaan SIMRS) | Free text |
| `FS_ANAMNESA` | `string` | Catatan anamnesis | Free text |
| `FS_TINDAKAN` | `string` | Catatan tindakan medis | Free text |
| `FS_TERAPI` | `string` | Catatan terapi | Free text |
| `FS_CATATAN_FISIK` | `string` | Catatan pemeriksaan fisik | Free text |
| `FS_CARA_PULANG` | `string` | Status/kondisi keluar pasien | Kode |
| `FS_DAFTAR_MASALAH` | `string` | Daftar masalah klinis | Free text |
| `FS_PLANNING` | `string` | Rencana tindak lanjut klinis | Free text |
| `FS_OBAT_PROLANIS` | `string` | Indikator peresepan obat Prolanis | Kode |

---

## 3. Preprocessed Data & Feature Schema

Untuk menjaga anonimitas, nama pasien dan nama lengkap dokter dihapus sepenuhnya dari berkas hasil. Kolom `FS_MR` dan `FS_KD_MEDIS` hanya dipertahankan sebagai *audit keys* dan tidak dimasukkan ke dalam matriks pelatihan model.

### A. Pipeline 1: Patient Volume Forecasting (`01_patient_volume_forecasting/hasil/`)

* **`01_kunjungan_bersih.csv`**  
  Data kunjungan valid (non-void) tingkat transaksional.
  * **Kolom:** `FS_KD_REG`, `FS_MR`, `TANGGAL`, `JAM`, `JAM_HILANG`, `PINDAH_HARI`, `FS_KD_LAYANAN`, `FS_NM_LAYANAN`, `FS_KD_MEDIS`, `INISIAL_DOKTER`, `FS_KD_TIPE_JAMINAN`, `SPLIT`.
  * **Transformasi Waktu:** `TANGGAL` dan `JAM` telah dikonversi dari UTC ke **GMT+7 (WIB)**. Flag `PINDAH_HARI` bernilai `1` jika konversi zona waktu melewati tengah malam.

* **`01_fitur_harian.csv`**  
  Agregasi *time-series* harian per entitas (`SERI`: agregat rumah sakit atau masing-masing dari 6 poliklinik, tanpa penjumlahan silang).
  * **Kolom:** `TANGGAL`, `SERI`, `y`, `lag_1`, `lag_7`, `lag_14`, `lag_28`, `rata_7`, `sin_hari`, `cos_hari`, `sin_bulan`, `cos_bulan`, `akhir_pekan`, `SPLIT`.
  * **Aturan Fitur:** Fitur *lag* dan *rolling mean* 7 hari (`rata_7`) dihitung secara ketat menggunakan observasi sebelum tanggal baris terkait (*strictly causal*). Tanggal tanpa kunjungan di-impute dengan nilai `0`.

* **Artefak Model & Evaluasi:**
  * `01_skor_validasi.csv`: Hasil evaluasi validasi. Model pemenang dipilih berdasarkan **MAE validasi** terendah di antara *XGBoost* (dilatih terpisah untuk RS dan 6 poli hingga 30 April 2019), *Naive Lag-7*, dan *Naive Lag-1*. *Training mean* dan *Linear Regression* disertakan hanya sebagai *benchmark* tambahan.
  * `01_kunci.csv`: Menyimpan spesifikasi model terpilih (*locked model*).
  * `01_skor_uji.csv`: Evaluasi tunggal pada *test set* (MAE uji, *bootstrap confidence interval*, *effect size*, MAPE hari operasional, dan cakupan galat kurang dari 20%).
  * `01_prakiraan_28_hari.csv`: Proyeksi *out-of-sample* 28 hari ke depan setelah hari lengkap terakhir (tidak memengaruhi penguncian model).

---

### B. Pipeline 2: Disease Comorbidity Profiling (`02_disease_comorbidity_profiling/hasil/`)

Pipeline ini menjawab dua permasalahan analitis yang terpisah:

#### 1. Klasterisasi Profil Pasien (*Patient-Level Clustering*)
* **Kamus Pemetaan (`src/kamus_diagnosa.csv`):** Berisi **277 alias** yang dipetakan ke **56 kelompok penyakit**. Pencocokan teks menggunakan aturan *longest-match first* dengan batas kata (*word boundaries*), sementara alias pendek wajib *exact match*. Teks di luar kamus dilabeli `TIDAK TERPETAKAN`.
* **`02_vektor_pasien.csv`:** Representasi vektor per pasien multimorbid. Keanggotaan *split* pasien ditentukan berdasarkan tanggal kunjungan pertamanya, dan agregasi fitur berhenti pada batas akhir partisi pasien tersebut. Kelompok penyakit dengan prevalensi di bawah 1% pada pasien *training* komorbid dieliminasi. Tidak menggunakan *feature scaling*.
* **`02_kunci.csv` & `02_skor_uji.csv`:** Menyimpan jumlah klaster (`k`), definisi persona klaster, *Wilson confidence interval* untuk prevalensi, *Newcombe interval* untuk *prevalence lift*, dan *Cohen's h*, beserta evaluasi tunggalnya pada *test set*.

#### 2. Analisis Ko-okurensi Diagnosis (*Visit-Level Co-occurrence*)
*(Lapisan analisis terpisah untuk melihat diagnosis yang muncul bersamaan dalam satu kunjungan; bukan pengganti persona klaster).*
* **`02_kunjungan_diagnosis.csv` & `02_kunjungan_komorbid.csv`:** Seluruh kunjungan valid yang telah terpetakan ke kamus, serta subset kunjungan yang memiliki minimal 2 kelompok diagnosis.
* **`02_matriks_biner.csv`:** Matriks biner (*one-hot/multi-hot encoding*, nilai `0`/`1`) tingkat kunjungan komorbid tanpa identitas pasien. Kelompok penyakit dengan frekuensi kurang dari 50 kunjungan pada *training set* dieliminasi khusus untuk lapisan ini.
* **`02_pasangan_kunci.csv` & `02_pasangan_uji.csv`:** Menyimpan pasangan diagnosis yang lolos seleksi validasi (*lift* lebih dari 1, frekuensi minimal 30, dan sudah muncul pada *training set*), beserta hasil evaluasi tunggalnya pada *test set*.

---

### C. Pipeline 3: Patient Segmentation (`03_patient_segmentation/hasil/`)

* **`03_kunjungan_bersih.csv`**  
  Memiliki skema dan aturan pembersihan yang identik dengan `01_kunjungan_bersih.csv`.

* **`03_fitur_pasien.csv`**  
  Agregasi perilaku utilisasi tingkat pasien (`FS_MR`) yang memiliki jendela observasi penuh selama 90 hari di dalam satu partisi yang sama.
  * **Observation Window:** `[kunjungan_pertama, kunjungan_pertama + 90 hari)`
  * **Kolom Fitur:** `JUMLAH_KUNJUNGAN`, `JUMLAH_POLI`, `JUMLAH_DOKTER`, `RASIO_UGD`, `RENTANG_HARI`, dan `POTONGAN` (`latih`, `validasi`, `uji`).
  * **Cohort Rule:** Pasien pada partisi `uji` merupakan kohort pasien baru yang muncul pada periode uji, bukan pasien lama dari masa latih yang dihitung ulang fiturnya.

* **Transformasi & Artefak Evaluasi:**
  * **Preprocessing:** Transformasi `log1p` diterapkan pada empat fitur hitungan (`JUMLAH_KUNJUNGAN`, `JUMLAH_POLI`, `JUMLAH_DOKTER`, `RENTANG_HARI`), kecuali `RASIO_UGD`. Parameter `StandardScaler` di-*fit* secara eksklusif pada *training set* dan disimpan di `03_scaler.csv`.
  * **`03_kunci.csv` & `03_skor_uji.csv`:** Jumlah klaster (`k`) optimal dipilih berdasarkan skor *Silhouette* tertinggi pada *validation set*, lalu dikunci bersama deskripsi persona di `03_kunci.csv`. Evaluasi akhir dicatat di `03_skor_uji.csv` menggunakan *Silhouette* uji dan pemeriksaan jarak (*distance check*) terhadap klaster referensi (hanya sebagai diagnostik, tidak digunakan untuk memilih `k`).
