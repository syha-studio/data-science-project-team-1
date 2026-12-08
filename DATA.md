# Skema data

Berkas di bawah ini adalah rekam medis elektronik. Isi barisnya tidak dibagikan di repositori publik. Pemakaiannya terbatas pada tugas Project Pasca UTS mata kuliah Data Science, kelas MMI, oleh Kelompok 1: Novita Kumishaela Wulandari, Wenang Herdama Sugiyanto, Syaujiliah Hadie Ahsana, dan Dony Rahmad Agung Saputro. Salinan diminta lewat email ke syauqillahhadieahsana@mail.ugm.ac.id.

Letak lokal berkas mentah: `data/medis_jalan.csv`. Git mengabaikan seluruh isi `data/` kecuali penanda folder. Hasil pra-proses ditulis ke `hasil/` di dalam masing-masing pipeline dan juga diabaikan Git. Angka yang sudah dikunci dibaca dari `RINGKASAN.md` di tiap pipeline.

Potongan waktu yang dipakai kelima pipeline:

- Latih: 5 Juli 2018 sampai 30 April 2019
- Validasi: 1 Mei 2019 sampai 31 Agustus 2019
- Uji: 1 September 2019 sampai 5 Desember 2019

Kunjungan batal adalah baris dengan `FD_TGL_VOID` selain `3000-01-01`. Hanya kunjungan tidak batal yang dilanjutkan.

## Data mentah

Satu baris adalah satu registrasi rawat jalan. Kode identitas dibaca sebagai teks agar nol di depan tidak hilang. Tidak ada nilai pasien di dokumen ini.

| Kolom | Tipe | Arti | Contoh format |
|---|---|---|---|
| `FS_KD_REG` | teks | Kunci kunjungan | kode registrasi |
| `FD_TGL_MASUK` | tanggal | Tanggal masuk tercatat | `YYYY-MM-DD` |
| `FS_JAM_MASUK` | waktu | Jam masuk pada zona UTC | `HH:MM:SS` |
| `FS_KD_LAYANAN` | teks | Kode klinik | kode layanan |
| `FS_NM_LAYANAN` | teks | Nama klinik | nama layanan |
| `FS_KD_KELAS` | bilangan | Kelas perawatan | kode kelas |
| `FS_KD_TIPE_JAMINAN` | teks | Jenis jaminan | kode jaminan |
| `FS_KD_STATUS_PESERTA` | teks | Status peserta jaminan | kode status |
| `FS_KD_CARA_MASUK_DK` | teks | Cara masuk | kode cara masuk |
| `FS_KD_RUJUKAN` | teks | Kode rujukan | kode rujukan |
| `FS_KD_JENIS_INAP` | teks | Penanda jenis inap pada registrasi jalan | kode |
| `FS_REG_IBU` | teks | Registrasi terkait | kode |
| `FS_KD_SMF` | teks | Kode SMF | kode |
| `FS_KD_MEDIS` | teks | Kode dokter, audit, tidak masuk model | kode dokter |
| `FS_NOMOR_RUJUKAN` | teks | Nomor rujukan | nomor |
| `FD_TGL_RUJUKAN` | tanggal | Tanggal rujukan | `YYYY-MM-DD` |
| `FS_KD_ICD` | teks | Kode ICD bila terisi | kode |
| `FD_TGL_VOID` | tanggal | `3000-01-01` berarti tidak batal | `YYYY-MM-DD` |
| `FS_KD_PETUGAS_KELUAR_FIRST` | teks | Petugas keluar pertama | kode |
| `FS_MR` | teks | Nomor rekam medis, audit, tidak masuk model | nomor rekam medis |
| `FS_NM_PEG` | teks | Nama dokter. Tidak diekspor. Diganti inisial | nama |
| `FS_NM_PASIEN` | teks | Nama pasien. Tidak diekspor dan tidak masuk model | nama |
| `FS_DIAGNOSA` | teks | Diagnosis bebas, sering berisi HTML SIMRS | teks |
| `FS_ANAMNESA` | teks | Anamnesis | teks |
| `FS_TINDAKAN` | teks | Tindakan | teks |
| `FS_TERAPI` | teks | Terapi | teks |
| `FS_CATATAN_FISIK` | teks | Catatan fisik | teks |
| `FS_CARA_PULANG` | teks | Cara pulang | kode |
| `FS_DAFTAR_MASALAH` | teks | Daftar masalah | teks |
| `FS_PLANNING` | teks | Planning | teks |
| `FS_OBAT_PROLANIS` | teks | Penanda obat Prolanis | kode |

## Data pra-proses

Nama pasien dan nama lengkap dokter tidak ada di berkas hasil. `FS_MR` dan `FS_KD_MEDIS` disimpan untuk audit, tidak masuk matriks model.

### Volume kunjungan

`01_patient_volume_forecasting/hasil/01_kunjungan_bersih.csv`

Satu baris satu kunjungan tidak batal. Kolom: `FS_KD_REG`, `FS_MR`, `TANGGAL`, `JAM`, `JAM_HILANG`, `PINDAH_HARI`, `FS_KD_LAYANAN`, `FS_NM_LAYANAN`, `FS_KD_MEDIS`, `INISIAL_DOKTER`, `FS_KD_TIPE_JAMINAN`, `SPLIT`. `TANGGAL` dan `JAM` sudah digeser dari UTC ke GMT+7. `PINDAH_HARI` bernilai 1 bila pergeseran melewati tengah malam.

`01_fitur_harian.csv` satu baris satu hari pada satu seri (rumah sakit atau satu klinik). Kolom: `TANGGAL`, `SERI`, `y`, `lag_1`, `lag_7`, `lag_14`, `lag_28`, `rata_7`, `sin_hari`, `cos_hari`, `sin_bulan`, `cos_bulan`, `akhir_pekan`, `SPLIT`. Lag dan rata-rata 7 hari hanya memakai hari sebelum tanggal baris. Hari kosong diisi 0. Rumah sakit dan enam klinik tidak dijumlahkan bersama.

Kunci dipilih dari MAE validasi di antara XGBoost, naive lag 7, dan naive lag 1. XGBoost rumah sakit dan XGBoost enam klinik dilatih terpisah, hanya sampai 30 April 2019. Rata-rata latih dan regresi linear ada di `01_skor_validasi.csv` sebagai pembanding dan tidak mengunci pemenang. `01_kunci.csv` menyimpan alat terkunci. `01_skor_uji.csv` menyimpan MAE uji sekali, plus interval bootstrap, ukuran efek, MAPE hari buka, dan cakupan galat 20%. `01_prakiraan_28_hari.csv` adalah prakiraan 28 hari setelah hari lengkap terakhir dan tidak mengubah kunci.

### Komorbiditas

Ada dua pertanyaan.

Klaster pasien menjawab pasien multimorbid yang mirip. Satu baris di `02_vektor_pasien.csv` adalah satu pasien. Kelompok pasien mengikuti tanggal kunjungan pertama. Vektor berhenti di ujung partisi pasien itu. Kelompok di bawah 1% pasien latih komorbid dibuang. Tidak ada scaler. `02_kunci.csv` menyimpan `k`, persona, interval Wilson prevalensi, interval Newcombe untuk lift beda prevalensi, dan Cohen's h. `02_skor_uji.csv` menilai persona itu sekali.

Pasangan kunjungan menjawab diagnosis yang muncul bersama pada satu kunjungan. Persona bukan pasangan lift. `02_kunjungan_diagnosis.csv` memuat seluruh kunjungan tidak batal yang sudah dipetakan. `02_kunjungan_komorbid.csv` adalah kunjungan dengan minimal dua kelompok. `02_matriks_biner.csv` satu baris satu kunjungan komorbid; kolom diagnosis 0 atau 1; identitas pasien tidak ada. Kelompok dengan kurang dari 50 kunjungan latih dibuang hanya untuk lapisan ini. `02_pasangan_kunci.csv` adalah pasangan dengan lift validasi di atas 1 dan jumlah minimal 30, yang sudah terlihat di latih. `02_pasangan_uji.csv` menilai pasangan itu sekali.

Kamus ada di `src/kamus_diagnosa.csv`: 277 alias, 56 kelompok. Pencocokan alias terpanjang dulu, batas kata, alias pendek harus persis. Teks di luar kamus menjadi `TIDAK TERPETAKAN`.

### Segmentasi pasien

`03_patient_segmentation/hasil/03_kunjungan_bersih.csv` sama bentuknya dengan kunjungan bersih volume.

`03_fitur_pasien.csv` satu baris satu `FS_MR` yang jendela 90 harinya utuh di dalam satu partisi. Fitur hanya dari `[kunjungan pertama, kunjungan pertama + 90 hari)`: `JUMLAH_KUNJUNGAN`, `JUMLAH_POLI`, `JUMLAH_DOKTER`, `RASIO_UGD`, `RENTANG_HARI`. Kolom `POTONGAN` berisi `latih`, `validasi`, atau `uji`. Pasien uji adalah pasien baru, bukan pasien lama yang fiturnya dihitung ulang dari masa latih.

`log1p` dipakai pada empat hitungan, tidak pada `RASIO_UGD`. `StandardScaler` di-fit hanya pada latih dan disimpan di `03_scaler.csv`. `k` dipilih dari silhouette validasi. `03_kunci.csv` menyimpan `k` dan persona. `03_skor_uji.csv` menyimpan silhouette uji dan cek jarak terhadap satu kelompok. Cek jarak tidak memilih `k`.

### Jam sibuk

`04_peak_hour_analysis/hasil/04_kunjungan_bersih.csv` sama bentuknya dengan kunjungan bersih volume.

`04_klinik_terkunci.csv` memuat rumah sakit, enam klinik terbesar masa latih di luar unit gawat darurat, dan unit gawat darurat. Rumah sakit dan klinik dinilai pada jam 06–16. Unit gawat darurat dinilai 24 jam.

`04_fitur_jam.csv` satu baris satu jam pada satu seri. Fitur: `lag_24`, `lag_168`, `rata_24`, sinus dan kosinus jam, sinus dan kosinus hari. Jam kosong diisi 0. `04_kunci.csv` menyimpan pemenang MAE validasi di antara XGBoost, naive lag 168, dan naive lag 24. `04_skor_uji.csv` menilai kunci itu sekali. `04_prakiraan_7_hari.csv` adalah prakiraan tujuh hari dan tidak mengubah kunci.

### Beban dokter

`05_doctor_workload/hasil/05_kunjungan_bersih.csv` sama bentuknya dengan kunjungan bersih volume.

Enam poli ditetapkan sebelum uji: Syaraf, Anak, Gigi dan Mulut, Dalam, Paru, dan Jantung. `05_dokter_terkunci.csv` adalah dokter dengan minimal 30 hari praktik pada masa latih, plus pangsa dan persentil 90 latih. `05_fitur_praktik.csv` satu baris satu hari praktik. Fitur: jumlah hari praktik sebelumnya, jumlah hari yang sama minggu lalu, sinus dan kosinus hari. `05_kunci.csv` menyimpan satu metode untuk seluruh panel. `05_skor_uji.csv` menilai kunci itu sekali. `05_konsentrasi_uji.csv` mengecek apakah dokter tersibuk masa latih masih memegang lebih dari 60% kunjungan polinya. Peringkat dokter tidak dihitung ulang dari uji.
