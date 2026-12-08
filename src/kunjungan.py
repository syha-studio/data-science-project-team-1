"""Pembersihan kunjungan rawat jalan yang dipakai bersama.

Langkahnya tetap berurutan: buang duplikat kunci, buang batal, paksa teks,
geser jam UTC ke GMT+7, ganti nama dokter dengan inisial. Berkas mentah tidak
ditulis ulang. Nama pasien dan nama lengkap dokter tidak ikut diekspor.
"""

from __future__ import annotations

import re
from pathlib import Path

import pandas as pd

AWAL = pd.Timestamp("2018-07-05")
AKHIR_LATIH = pd.Timestamp("2019-04-30")
AKHIR_VALIDASI = pd.Timestamp("2019-08-31")
AKHIR_UJI = pd.Timestamp("2019-12-05")
N_BASELINE = 120_989

GELAR = {"DR", "DRG", "H", "HJ", "PROF", "NY", "NN", "TN"}
KOLOM_EKSPOR = [
    "FS_KD_REG",
    "FS_MR",
    "TANGGAL",
    "JAM",
    "JAM_HILANG",
    "PINDAH_HARI",
    "FS_KD_LAYANAN",
    "FS_NM_LAYANAN",
    "FS_KD_MEDIS",
    "INISIAL_DOKTER",
    "FS_KD_TIPE_JAMINAN",
]


def cari_root(awal: Path | None = None) -> Path:
    sini = (awal or Path.cwd()).resolve()
    for kandidat in [sini, *sini.parents]:
        if (kandidat / "DATA.md").exists():
            return kandidat
    raise FileNotFoundError("Jalankan dari dalam repositori data-science-project-team-1.")


def potongan(tanggal: pd.Series) -> pd.Series:
    split = pd.Series("uji", index=tanggal.index)
    split = split.mask(tanggal <= AKHIR_LATIH, "latih")
    split = split.mask((tanggal > AKHIR_LATIH) & (tanggal <= AKHIR_VALIDASI), "validasi")
    return split


def _token_gelar(token: str) -> bool:
    return token in GELAR or token.startswith("SP") or token in {"MSC", "MKES", "MPH", "KES", "SC", "MM"}


def _inisial_dari_nama(teks: str) -> str:
    bersih = re.sub(r"[^A-Za-z\s]", " ", str(teks).upper())
    token = bersih.split()
    while token and _token_gelar(token[0]):
        token.pop(0)
    nama = []
    for bagian in token:
        if _token_gelar(bagian):
            break
        nama.append(bagian)
    huruf = "".join(bagian[0] for bagian in nama)
    return huruf or "XX"


def _nama_utama(nilai: pd.Series) -> str:
    isi = nilai.fillna("").astype(str).str.strip()
    isi = isi[isi.ne("")]
    if isi.empty:
        return ""
    return str(isi.mode().iloc[0])


def _susun_inisial(frame: pd.DataFrame) -> pd.Series:
    dasar = frame.groupby("FS_KD_MEDIS", dropna=False)["FS_NM_PEG"].agg(_nama_utama).map(_inisial_dari_nama)
    pakai = {}
    hitung = {}
    for kode in sorted(dasar.index, key=str):
        label = dasar.loc[kode]
        hitung[label] = hitung.get(label, 0) + 1
        nomor = hitung[label]
        pakai[kode] = label if nomor == 1 else f"{label}{nomor}"
    return frame["FS_KD_MEDIS"].map(pakai)


def _geser_gmt7(frame: pd.DataFrame) -> pd.DataFrame:
    tanggal_asli = pd.to_datetime(frame["FD_TGL_MASUK"], errors="coerce")
    jam = pd.to_datetime(frame["FS_JAM_MASUK"], errors="coerce", format="mixed")
    punya_jam = jam.notna() & tanggal_asli.notna()
    stempel = (
        tanggal_asli
        + pd.to_timedelta(jam.dt.hour.fillna(0), unit="h")
        + pd.to_timedelta(jam.dt.minute.fillna(0), unit="m")
        + pd.to_timedelta(jam.dt.second.fillna(0), unit="s")
    )
    geser = stempel + pd.Timedelta(hours=7)
    keluar = frame.copy()
    keluar["TANGGAL"] = tanggal_asli.dt.normalize()
    keluar.loc[punya_jam, "TANGGAL"] = geser.loc[punya_jam].dt.normalize()
    keluar["JAM"] = pd.Series(pd.NA, index=keluar.index, dtype="Int64")
    keluar.loc[punya_jam, "JAM"] = geser.loc[punya_jam].dt.hour.astype("Int64")
    keluar["PINDAH_HARI"] = 0
    keluar.loc[punya_jam, "PINDAH_HARI"] = (
        geser.loc[punya_jam].dt.normalize().ne(tanggal_asli.loc[punya_jam].dt.normalize())
    ).astype(int)
    keluar["JAM_HILANG"] = (~jam.notna()).astype(int)
    return keluar


def siapkan_kunjungan(root: Path, simpan_diagnosa: bool = False) -> pd.DataFrame:
    """Baca data mentah dan kembalikan kunjungan tidak batal. Tidak menulis data mentah."""
    dtype_kunci = {
        "FS_KD_REG": str,
        "FS_MR": str,
        "FS_KD_LAYANAN": str,
        "FS_KD_MEDIS": str,
        "FS_KD_TIPE_JAMINAN": str,
    }
    mentah = pd.read_csv(root / "data" / "medis_jalan.csv", dtype=dtype_kunci)
    df = mentah.drop_duplicates(subset=["FS_KD_REG"], keep="first").reset_index(drop=True)
    df["FD_TGL_VOID"] = df["FD_TGL_VOID"].astype(str).str.strip()
    df = df[df["FD_TGL_VOID"] == "3000-01-01"].copy()
    for kolom in ["FS_MR", "FS_KD_MEDIS", "FS_NM_LAYANAN", "FS_NM_PEG", "FS_KD_REG", "FS_KD_LAYANAN"]:
        df[kolom] = df[kolom].fillna("").astype(str).str.strip().str.replace(r"\.0$", "", regex=True)
    df = df[~df["FS_MR"].isin(["", "nan", "NaN", "None", "0"])].copy()
    df = _geser_gmt7(df)
    df["INISIAL_DOKTER"] = _susun_inisial(df)
    df = df.dropna(subset=["TANGGAL"]).copy()
    kolom = list(KOLOM_EKSPOR)
    if simpan_diagnosa:
        df["FS_DIAGNOSA"] = df["FS_DIAGNOSA"].fillna("").astype(str)
        kolom = kolom + ["FS_DIAGNOSA"]
    if "FS_NM_PASIEN" in kolom or "FS_NM_PEG" in kolom:
        raise RuntimeError("Nama lengkap tidak boleh diekspor.")
    bersih = df[kolom].copy()
    bersih["FS_NM_LAYANAN"] = bersih["FS_NM_LAYANAN"].str.replace(r"\s+", " ", regex=True).str.strip()
    if len(bersih) != N_BASELINE or int(bersih["JAM_HILANG"].sum()) != 0:
        raise RuntimeError(
            f"Baseline berubah: baris {len(bersih)}, jam hilang {int(bersih['JAM_HILANG'].sum())}."
        )
    if bersih["TANGGAL"].min() != AWAL or bersih["TANGGAL"].max() != AKHIR_UJI:
        raise RuntimeError("Rentang tanggal tidak sesuai baseline.")
    if bersih["FS_KD_REG"].duplicated().any():
        raise RuntimeError("Kunci kunjungan masih ganda.")
    bersih["SPLIT"] = potongan(bersih["TANGGAL"])
    return bersih
