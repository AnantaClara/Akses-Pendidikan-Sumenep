import importlib

import streamlit as st

from utils.data import muat_data
from utils.theme import inject_css, logo_html

st.set_page_config(
    page_title="Akses Pendidikan Kabupaten Sumenep",
    page_icon=None,
    layout="wide",
)
inject_css()

df, geo, spasial_ok = muat_data()

HALAMAN = {
    "Ketersediaan sekolah": "views.ketersediaan",
    "Hambatan geografis": "views.hambatan",
    "Prioritas": "views.prioritas",
}

SUMBER_DATA = ("Data pendidikan dan kependudukan Kabupaten Sumenep per kecamatan. "
               "Sumber dan tahun data dijelaskan pada laporan.")

with st.sidebar:
    st.markdown(logo_html(), unsafe_allow_html=True)
    st.markdown('<div class="side-title">Akses Pendidikan<br>Kabupaten Sumenep</div>'
                '<div class="side-sub">Daratan dan kepulauan · BRIDA Jawa Timur × UNESA</div>',
                unsafe_allow_html=True)
    menu = st.radio("Halaman", list(HALAMAN.keys()), label_visibility="collapsed")
    st.markdown('<div class="filter-label">Filter</div>', unsafe_allow_html=True)
    status = st.selectbox("Status wilayah", ["Semua", "Daratan", "Kepulauan"])
    pilihan = df if status == "Semua" else df[df["Status_Wilayah"] == status]
    kec = st.selectbox("Kecamatan", ["Semua"] + sorted(pilihan["Kecamatan"]))
    st.write("")
    with st.expander("Cara membaca skor"):
        st.markdown(
            "**Ketersediaan** (0–1): kelengkapan sekolah dan guru. Makin tinggi makin baik.\n\n"
            "**Hambatan** (0–1): sulitnya wilayah dijangkau. Makin tinggi makin sulit.\n\n"
            "**Prioritas** (0–1): gabungan keduanya. Makin tinggi makin perlu didahulukan.\n\n"
            "Kategori Rendah, Sedang, dan Tinggi dibentuk otomatis dari sebaran skor.")
    with st.expander("Tentang dashboard"):
        st.markdown(
            f"{SUMBER_DATA}\n\n"
            "**Metode.** Skor disusun dengan Entropy Weight dan TOPSIS. Pola antar wilayah diuji dengan "
            "Moran's I, LISA, Getis-Ord Gi*, serta regresi spasial.\n\n"
            "**Perlu diingat.** Ketersediaan hanya mengukur jumlah sekolah dan guru, bukan kualitasnya. "
            "Skor hambatan sangat dipengaruhi jumlah pulau. Analisis mencakup 27 kecamatan, sehingga hasil "
            "statistik dibaca sebagai indikasi.\n\n"
            "Mahasiswa Sains Data, Universitas Negeri Surabaya.")

dff = pilihan
kec_key = dff.loc[dff["Kecamatan"] == kec, "Kec_Key"].iloc[0] if kec != "Semua" else None
ctx = {"df": df, "dff": dff, "geo": geo, "spasial_ok": spasial_ok, "status": status, "kec": kec,
       "kec_key": kec_key}
importlib.import_module(HALAMAN[menu]).show(ctx)
