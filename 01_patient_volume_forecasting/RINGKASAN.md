# Ringkasan Evaluasi: Patient Volume Forecasting (`01_patient_volume_forecasting`)

> **Tujuan & Batasan Penggunaan:** Model *time-series forecasting* ini memprediksi volume kunjungan pasien hari berikutnya (*next-day patient volume*) untuk mendukung penyusunan jadwal jaga tenaga medis.

---

## Metodologi Seleksi & Penguncian Model

* **Kriteria Pemilihan (*Model Selection*):** Model pemenang untuk tiap entitas (`SERI`) dipilih berdasarkan nilai **MAE validasi** terendah di antara tiga kandidat utama: **XGBoost**, **Naive Lag-7**, dan **Naive Lag-1**.
* **Benchmark Tambahan:** *Training mean baseline* dan *Linear Regression* disertakan hanya sebagai pembanding dan tidak masuk dalam seleksi penguncian model.
* **Frozen Model Rule:** Model terpilih dikunci (*locked*) dan tidak dilatih ulang (*no retraining*) selama periode evaluasi uji maupun peramalan ke depan; model XGBoost tetap menggunakan bobot hasil pelatihan hingga **30 April 2019**.

---

## Performa Model Terkunci (*Hold-out Test Set*)

Evaluasi tunggal pada periode uji **1 September – 4 Desember 2019** (satuan MAE dalam jumlah kunjungan per hari):

| Entitas (`SERI`) | Model Terkunci (*Locked Model*) | Test MAE (kunjungan/hari) |
| :--- | :--- | ---: |
| `ANAK` | XGBoost | `7.03` |
| `DALAM` | XGBoost | `5.47` |
| `GIGI DAN MULUT` | XGBoost | `6.49` |
| `KULIT DAN KELAMIN` | XGBoost | `5.92` |
| `PARU` | XGBoost | `7.23` |
| `RUMAH_SAKIT` | Naive Lag-7 | `39.03` |
| `SYARAF` | XGBoost | `8.86` |

---

## Proyeksi Ke Depan (*Out-of-Sample Forecast*)

* **Horizon Peramalan:** 28 hari ke depan, dimulai sejak **5 Desember 2019** (`2019-12-05`).
* **Konfigurasi:** Menggunakan masing-masing model terkunci di atas tanpa pembaruan parameter (*no retraining*).
