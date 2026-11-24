"""Pemuatan data: hasil analisis (CSV), hasil spasial (CSV), dan peta (GeoJSON)."""
import json
import re
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st

BASE = Path(__file__).resolve().parent.parent

KELOMPOK = {
    "HH (hotspot)": "Kelompok prioritas tinggi",
    "LL (coldspot)": "Kelompok prioritas rendah",
    "Tidak signifikan": "Tanpa pola khusus",
}


def kunci(teks):
    """'Batang Batang' -> 'BATANGBATANG' (kunci gabung antara data dan peta)."""
    return re.sub(r"[^A-Z]", "", str(teks).upper())


@st.cache_data
def muat_data():
    df = pd.read_csv(BASE / "data_final.csv")
    df["Kec_Key"] = df["Kecamatan"].map(kunci)
    df["Peringkat"] = df["Prioritas"].rank(ascending=False, method="min").astype(int)
    df["Level_Prioritas"] = np.select([df["Peringkat"] <= 9, df["Peringkat"] <= 18], ["Tinggi", "Sedang"], "Rendah")

    spasial_ok = False
    jalur = BASE / "hasil_spasial.csv"
    if jalur.exists():
        sp = pd.read_csv(jalur)
        sp["Kec_Key"] = sp["Kecamatan"].map(kunci)
        kolom = [c for c in ["Kec_Key", "LISA", "Gi", "Gi_z", "Gi_p",
                             "Prioritas_z", "Prioritas_lag"] if c in sp.columns]
        df = df.merge(sp[kolom], on="Kec_Key", how="left")
        spasial_ok = {"LISA", "Gi"}.issubset(df.columns)
        if spasial_ok:
            df["Kelompok"] = df["LISA"].map(KELOMPOK).fillna("Tanpa pola khusus")

    with open(BASE / "sumenep_kecamatan.geojson", encoding="utf-8") as f:
        geo = json.load(f)
    return df, geo, spasial_ok
