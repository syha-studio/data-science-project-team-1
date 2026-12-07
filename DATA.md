# Skema data

Berkas di bawah ini adalah rekam medis elektronik. Isi barisnya tidak dibagikan di repositori publik. Pemakaiannya terbatas pada tugas Project Pasca UTS mata kuliah Data Science, kelas MMI, oleh Kelompok 1: Novita Kumishaela Wulandari, Wenang Herdama Sugiyanto, Syaujiliah Hadie Ahsana, dan Dony Rahmad Agung Saputro. Salinan diminta lewat email ke syauqillahhadieahsana@mail.ugm.ac.id.

Letak lokal berkas mentah: `data/medis_jalan.csv`. Git mengabaikan seluruh isi `data/` kecuali penanda folder. Hasil pra-proses ditulis ke `hasil/` di dalam masing-masing pipeline dan juga diabaikan Git.

Potongan waktu yang dipakai ketiga pipeline:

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

Nama pasien dan nama lengkap dokter tidak ada di berkas ini. `FS_MR` dan `FS_KD_MEDIS` disimpan untuk audit.

### Volume kunjungan

`01_patient_volume_forecasting/hasil/01_kunjungan_bersih.csv`

Satu baris satu kunjungan tidak batal. Kolom: `FS_KD_REG`, `FS_MR`, `TANGGAL`, `JAM`, `JAM_HILANG`, `PINDAH_HARI`, `FS_KD_LAYANAN`, `FS_NM_LAYANAN`, `FS_KD_MEDIS`, `INISIAL_DOKTER`, `FS_KD_TIPE_JAMINAN`. `TANGGAL` dan `JAM` sudah digeser dari UTC ke GMT+7. `PINDAH_HARI` bernilai 1 bila pergeseran melewati tengah malam. `JAM_HILANG` bernilai 1 bila jam gagal diurai.

`01_patient_volume_forecasting/hasil/01_fitur_harian.csv`

Satu baris satu hari pada satu seri (rumah sakit atau satu klinik). Kolom: `TANGGAL`, `SERI`, `y`, `lag_1`, `lag_7`, `rata_7`, `HARI`, `SPLIT`. `y` adalah jumlah kunjungan hari itu. Lag dan rata-rata 7 hari hanya memakai hari sebelum tanggal baris. `SPLIT` berisi `latih`, `validasi`, atau `uji`.

`01_skor_validasi.csv` menyimpan MAE tiap alat pada masa validasi. `01_kunci.csv` menyimpan alat yang dikunci per seri. `01_skor_uji.csv` menyimpan MAE uji sekali.

### Komorbiditas

`02_disease_comorbidity_profiling/hasil/02_kunjungan_komorbid.csv`

Kunjungan tidak batal yang punya minimal dua kelompok diagnosis terpetakan. Kolom kunjungan bersih ditambah `FS_DIAGNOSA_CLEAN`, `FS_DIAGNOSA_STANDARD`, `JUMLAH_DIAGNOSA`. Kelompok berasal dari `src/kamus_diagnosa.csv`.

`02_matriks_biner.csv` satu baris satu kunjungan latih atau validasi. Kolom diagnosis bernilai 0 atau 1, ditambah `TANGGAL` dan `SPLIT`. Identitas pasien tidak ada di matriks.

`02_pasangan_validasi.csv` berisi `DIAGNOSA_A`, `DIAGNOSA_B`, `DUKUNGAN`, `KEYAKINAN`, `LIFT` pada masa validasi. `02_pasangan_kunci.csv` adalah pasangan yang lolos ambang validasi. `02_skor_uji.csv` menilai pasangan itu sekali, tanpa pasangan baru.

### Segmentasi pasien

`03_patient_segmentation/hasil/03_kunjungan_bersih.csv` sama bentuknya dengan kunjungan bersih volume.

`03_fitur_pasien.csv` satu baris satu `FS_MR`. Fitur dihitung hanya dari kunjungan sampai 30 April 2019: `JUMLAH_KUNJUNGAN`, `JUMLAH_POLI`, `JUMLAH_DOKTER`, `RASIO_UGD`, `RENTANG_HARI`. Kolom `SPLIT` menandai pasien yang punya kunjungan di jendela latih, validasi, atau uji, tetapi fitur ketiga kelompok memakai jendela latih yang sama. `FS_MR` disimpan terpisah dari matriks model.

`03_skor_k.csv` menyimpan jarak validasi untuk tiap jumlah kelompok. `03_kunci.csv` menyimpan `k`, scaler, dan persona. `03_skor_uji.csv` menyimpan jarak uji sekali.
