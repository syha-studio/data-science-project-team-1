# Ringkasan Evaluasi: Disease Comorbidity Profiling (`02_disease_comorbidity_profiling`)

> **Tujuan & Batasan Penggunaan:** Model ini memetakan pola komorbiditas pada pasien dengan lebih dari satu kelompok penyakit (*multimorbidity*). Hasil profil dan asosiasi diagnosis bersifat eksploratif dan **bukan** instrumen untuk triase maupun mengarahkan pasien ke poliklinik tertentu.

---

## 1. Klasterisasi Profil Pasien (*Patient-Level Clustering*)

### Konfigurasi & Metrik Terkunci (*Locked Model*)

| Parameter / Metrik | Nilai / Spesifikasi | Keterangan |
| :--- | :--- | :--- |
| **Jumlah Klaster (`k`)** | `7` | Model klasterisasi pasien multimorbid yang dikunci |
| **Validation Silhouette Score** | `0.1707` | Evaluasi pada *validation set* |
| **Test Silhouette Score** | `0.1767` | Evaluasi tunggal pada *hold-out test set* |

### Persona Klaster yang Konsisten pada *Test Set*
Kombinasi diagnosis dominan (*feature set*) yang tetap identik saat dievaluasi pada *test set*:
* `HIPERTENSI + PENYAKIT JANTUNG KORONER + STROKE`
* `NEKROSIS PULPA GIGI + KARIES GIGI + PULPITIS`

---

## 2. Lapisan Ko-okurensi Kunjungan (*Visit-Level Co-occurrence*)

*(Lapisan analisis terpisah yang mengevaluasi kemunculan pasangan diagnosis dalam satu kunjungan; **bukan** pengganti maupun representasi persona klaster pasien).*

* **Stabilitas Asosiasi (*Lift Retention*):** **33 dari 39** pasangan diagnosis terkunci (*locked pairs*) tetap mempertahankan nilai **Lift lebih dari 1** saat dievaluasi pada *hold-out test set*.
