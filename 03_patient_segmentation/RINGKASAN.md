# Ringkasan Evaluasi: Patient Segmentation (`03_patient_segmentation`)

> **Tujuan & Batasan Penggunaan:** Model ini dirancang untuk memetakan pola utilisasi layanan pasien pada **90 hari pertama** sejak kunjungan perdana (*cohort window*). Hasil segmentasi berfungsi untuk analisis perilaku layanan dan **bukan** instrumen untuk membatasi atau menolak pasien.

---

## Konfigurasi & Metrik Terkunci (*Locked Model*)

| Parameter / Metrik | Nilai / Spesifikasi | Keterangan |
| :--- | :--- | :--- |
| **Jumlah Klaster (`k`)** | `8` | Dipilih berdasarkan skor *Silhouette* tertinggi pada *validation set* |
| **Test Silhouette Score** | `0.8225` | Evaluasi tunggal pada *hold-out test set* |

---

## Metodologi & Pencegahan *Data Leakage*

* **Feature Transformation & Scaling:** Transformasi `log1p` dan fitting `StandardScaler` dilakukan secara eksklusif pada *training set* sebelum diterapkan ke *validation* dan *test set*.
* **Test Cohort Definition:** Evaluasi akhir dilakukan pada kohort pasien baru yang tercatat di periode uji dan memiliki jendela observasi 90 hari secara penuh (*complete observation window*).

---

## Diagnostik Tambahan (*Sanity Check*)

*(Metrik berikut digunakan sebagai validasi struktur klaster dan **tidak** dijadikan kriteria pemilihan `k`):*

* **Mean Intra-Cluster Distance (Jarak ke *Centroid* Klaster):** `0.452`
* **Mean Distance to Global Centroid (Jarak ke Satu Pusat):** `5.376`
