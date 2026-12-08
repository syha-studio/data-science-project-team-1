# Ringkasan segmentasi pasien

Keputusan: membedakan pola pemakaian layanan pada 90 hari pertama. Bukan alat untuk menolak pasien.
Kunci: k = 8, silhouette uji 0.8370.
Scaler dan log1p dipasang hanya pada pasien latih. Pasien uji adalah pasien baru yang jendelanya utuh.
Ukuran uji kecil karena kalender 1 September–4 Desember 2019 hanya 95 hari: hanya kunjungan pertama 1–5 September yang punya 90 hari penuh. Pasien uji 409.
Cek tambahan, bukan pemilih k: jarak ke pusat klaster 0.415, jarak ke satu pusat 5.529.
