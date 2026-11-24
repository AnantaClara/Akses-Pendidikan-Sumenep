"""Bagian yang dipakai bersama oleh halaman: peta + panel."""
import streamlit as st

from utils.maps import peta_choropleth
from utils.panel import panel
from utils.theme import bagian, kartu

CFG_PLOT = {"displayModeBar": False}


def peta_dan_panel(ctx, fokus, kolom, label, skala, judul_peta, catatan, tambahan=None):
    """Peta di kiri, panel rincian di kanan. `tambahan` = fungsi opsional yang mengembalikan
    (kolom_peta, label, skala/peta_warna) untuk tampilan alternatif."""
    df, dff = ctx["df"], ctx["dff"]
    kiri, kanan = st.columns([3, 2], gap="medium")
    with kiri:
        with kartu("peta"):
            bagian(judul_peta, catatan)
            kol, lab, sk, pw = kolom, label, skala, None
            if tambahan is not None:
                kol, lab, sk, pw = tambahan(kol, lab, sk)
            nama = st.toggle("Tampilkan nama kecamatan", value=True, key=f"nama_{fokus}")
            sorot = ctx["kec_key"] if ctx["kec"] != "Semua" else None
            st.plotly_chart(
                peta_choropleth(dff, ctx["geo"], kol, lab, skala=sk, peta_warna=pw, tinggi=520, sorot=sorot, nama=nama),
                use_container_width=True, config=CFG_PLOT)
    with kanan:
        panel(ctx, fokus, df, kolom, dff)
