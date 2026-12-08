# Ringkasan volume kunjungan

Keputusan: perkiraan jumlah kunjungan hari berikutnya untuk jadwal jaga.
Kunci dipilih dari MAE validasi di antara XGBoost, naive lag 7, dan naive lag 1.
Rata-rata latih dan regresi linear hanya pembanding.

| Seri | Alat terkunci | MAE uji |
|---|---|---:|
| ANAK | XGBoost | 7.03 |
| DALAM | XGBoost | 5.47 |
| GIGI DAN MULUT | XGBoost | 6.49 |
| KULIT DAN KELAMIN | XGBoost | 5.92 |
| PARU | XGBoost | 7.23 |
| RUMAH_SAKIT | Naive lag 7 | 39.03 |
| SYARAF | XGBoost | 8.86 |

MAE uji adalah kunjungan per hari pada 1 September–5 Desember 2019. Alat tidak diganti di periode itu.
Prakiraan 28 hari dimulai 2019-12-05 dan mengikuti alat terkunci. XGBoost tetap dilatih sampai 30 April 2019.
