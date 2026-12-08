# Data Science Project — Kelompok 1 (Kelas MMI)

Tugas Project Pasca-UTS mata kuliah **Data Science** (Kelas Magister Manajemen Informasi / MMI).

### Anggota Kelompok
* Novita Kumishaela Wulandari
* Wenang Herdama Sugiyanto
* Syaujiliah Hadie Ahsana
* Dony Rahmad Agung Saputro

> **Disclaimer:** Repositori ini hanya digunakan untuk keperluan akademik. Data rekam medis mentah (*raw medical records*) tidak dipublikasikan di sini. Seluruh *output* dari ketiga *pipeline* **bukan** merupakan keputusan klinis (*clinical decision support*) dan tidak digunakan untuk triase, rujukan, maupun penolakan pasien.

---

## Ringkasan Proyek

Proyek ini mengimplementasikan **tiga *pipeline* independen** menggunakan data rekam medis rawat jalan **RS ABC** periode **5 Juli 2018 – 5 Desember 2019**.

* **Model Selection & Locking:** Mengadopsi arsitektur *pipeline* dari proyek sebelumnya. Pendekatan tambahan (*training mean baseline*, *linear regression*, dan *diagnosis co-occurrence*) berperan sebagai *baseline* atau lapisan analisis komplementer, bukan pengganti model utama yang telah dikunci (*locked model*).
* **Data Splitting (Temporal Split):**
  * **Validation Set (Model Selection & Tuning):** 1 Mei – 31 Agustus 2019
  * **Test Set (Hold-out / Final Evaluation):** 1 September – 5 Desember 2019

### Daftar Pipeline
1. **`01_patient_volume_forecasting`**  
   Melakukan *time-series forecasting* untuk memprediksi volume kunjungan harian (*next-day patient volume*) guna mendukung penjadwalan tenaga medis.
2. **`02_disease_comorbidity_profiling`**  
   Melakukan *clustering* untuk memetakan profil pasien dengan komorbiditas (multi-diagnosis). *Catatan: Analisis pasangan diagnosis (co-occurrence) dalam satu kunjungan merupakan layer terpisah, bukan pengganti hasil klasterisasi.*
3. **`03_patient_segmentation`**  
   Melakukan segmentasi perilaku utilisasi layanan pasien pada 90 hari pertama *(bukan instrumen untuk menolak pasien)*.

*(Metrik evaluasi dan ringkasan performa tiap pipeline terdokumentasi di berkas `RINGKASAN.md` pada masing-masing direktori).*

---

## Struktur & Eksekusi Notebook

Setiap *pipeline* terdiri dari **6 *notebook*** yang wajib dieksekusi secara sekuensial (*end-to-end*):

1. `01_data_cleaning.ipynb`
2. `02_eda.ipynb`
3. `03_feature_engineering.ipynb`
4. `04_modeling.ipynb`
5. `05_model_lock.ipynb`
6. `06_external_evaluation.ipynb`

### Ketentuan Eksekusi
* **Environment:** Jalankan pada kernel Python dengan dependensi `pandas`, `scikit-learn`, dan `xgboost`.
* **Working Directory:** Set direktori kerja ke *root* repositori ini agar *relative path* berjalan sesuai.
* **Struktur Internal Notebook:** Setiap *notebook* mengikuti pola **Sanity Check → Action Summary → Execution**.

---

## Akses & Skema Data

* **Lokasi Dataset:** Berkas kunjungan tersimpan secara lokal di `data/medis_jalan.csv` dan dikecualikan dari *version control* (`.gitignore`).
* **Data Dictionary:** Skema kolom mentah (*raw schema*) dan fitur hasil *preprocessing* didokumentasikan di `DATA.md`.
* **Permintaan Akses Data:** Hubungi `syauqillahhadieahsana@mail.ugm.ac.id`.
