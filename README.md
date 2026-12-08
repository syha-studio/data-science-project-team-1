# Data science project team 1

Tugas Project Pasca UTS mata kuliah Data Science, kelas MMI. Kelompok 1.

Anggota kelompok:

- Novita Kumishaela Wulandari
- Wenang Herdama Sugiyanto
- Syaujiliah Hadie Ahsana
- Dony Rahmad Agung Saputro

Disclaimer: repositori ini dipakai hanya untuk tugas tersebut. Rekam medis tidak dibagikan di sini. Keluaran kelima pipeline bukan keputusan klinis dan tidak dipakai untuk mengatur pasien, mengarahkan pasien ke klinik, atau menolak pasien.

Lima pipeline mandiri untuk rekam medis rawat jalan RS ABC, 5 Juli 2018 sampai 5 Desember 2019. Metode yang mengunci pemenang mengikuti pipeline matang proyek sebelumnya. Lapisan tambahan (rata-rata latih, regresi linear, dan pasangan diagnosis) tidak mengganti kunci.

1. `01_patient_volume_forecasting` memperkirakan jumlah kunjungan hari berikutnya untuk jadwal jaga.
2. `02_disease_comorbidity_profiling` mengelompokkan pasien dengan lebih dari satu penyakit. Pasangan diagnosis pada satu kunjungan adalah lapisan terpisah, bukan pengganti klaster.
3. `03_patient_segmentation` membedakan pola pemakaian layanan pada 90 hari pertama. Ini bukan alat untuk menolak pasien.
4. `04_peak_hour_analysis` memperkirakan kedatangan per jam untuk jaga loket dan ruang.
5. `05_doctor_workload` memperkirakan pasien pada hari praktik dokter yang dikunci, dan mencatat poli yang bertumpu pada satu dokter.

Setiap pipeline punya enam notebook, dijalankan dari atas ke bawah pada kernel yang memuat `pandas`, `scikit-learn`, dan `xgboost`. Folder kerja adalah akar repositori ini.

```text
01_data_cleaning.ipynb
02_eda.ipynb
03_feature_engineering.ipynb
04_modeling.ipynb
05_model_lock.ipynb
06_external_evaluation.ipynb
```

Urutan di dalam notebook: cek, ringkasan tindakan, baru tindakan. Model dipilih di masa validasi (1 Mei–31 Agustus 2019) dan dinilai sekali di masa uji (1 September–5 Desember 2019). Angka kunci tiap pipeline ada di `RINGKASAN.md` di folder itu.

## Data

Berkas kunjungan adalah rekam medis. Berkas itu ada di mesin lokal pada `data/medis_jalan.csv` dan tidak masuk Git. Skema kolom mentah dan hasil pra-proses ada di [DATA.md](DATA.md).

Permintaan data dikirim ke syauqillahhadieahsana@mail.ugm.ac.id.
