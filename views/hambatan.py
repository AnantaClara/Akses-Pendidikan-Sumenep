import streamlit as st

from utils.charts import hambatan_pulau, indikator_wilayah, ranking_semua, sebaran_wilayah
from utils.content import DEFINISI
from utils.helpers import bandingkan, fmt
from utils.theme import BLUE, SCALE_HAMBATAN, bagian, definisi, insight, judul, kartu, kpi
from views._umum import CFG_PLOT, peta_dan_panel


def show(ctx):
    df = ctx["df"]
    h = bandingkan(df, "Skor_Hambatan")
    teratas = df.sort_values("Skor_Hambatan", ascending=False)["Kecamatan"].head(3).tolist()
    judul("Hambatan geografis",
          f"Kecamatan kepulauan jauh lebih sulit dijangkau; paling sulit: {', '.join(teratas)}.",
          BLUE, "Halaman 2 · Hambatan", "hero_pulau.jpg")
    d = ctx["dff"]
    kpi([("🌊", "Rata-rata skor", fmt(d["Skor_Hambatan"].mean(), 2), BLUE),
         ("🏝️", "Total pulau", f"{int(d['Jumlah_Pulau'].sum())}", "#16A2B8"),
         ("⛵", "Paling sulit", d.loc[d["Skor_Hambatan"].idxmax(), "Kecamatan"], "#C2552B"),
         ("🚗", "Paling mudah", d.loc[d["Skor_Hambatan"].idxmin(), "Kecamatan"], "#1E8E6B")])
    definisi(DEFINISI["Hambatan"])

    peta_dan_panel(ctx, "Hambatan", "Skor_Hambatan", "Hambatan", SCALE_HAMBATAN,
                   "Sebaran hambatan geografis", "Makin biru tua, makin sulit dijangkau.")

    with kartu("urut"):
        bagian("Urutan semua kecamatan", "Dari yang paling sulit ke paling mudah dijangkau. Kecamatan terpilih diberi warna penuh.")
        st.plotly_chart(ranking_semua(ctx["dff"], "Skor_Hambatan", "Skor hambatan", BLUE,
                                      ctx["kec"] if ctx["kec"] != "Semua" else None, [0, 1.05]),
                        use_container_width=True, config=CFG_PLOT)

    with kartu("indikator"):
        bagian("Rata-rata tiap indikator", "Tiga hal yang membentuk skor hambatan.")
        st.plotly_chart(indikator_wilayah(df, {"Jumlah_Pulau": "Jumlah pulau", "Jarak_Ibu Kota": "Jarak ke ibu kota (km)",
                                                "Luas_Wilayah": "Luas wilayah (km²)"}),
                        use_container_width=True, config=CFG_PLOT)

    a, b = st.columns(2, gap="medium")
    with a:
        with kartu("banding"):
            bagian("Daratan dibanding kepulauan")
            st.plotly_chart(sebaran_wilayah(df, "Skor_Hambatan", "Skor hambatan"),
                            use_container_width=True, config=CFG_PLOT)
            st.caption(f"Rata-rata daratan {fmt(h['mean_daratan'], 2)}, kepulauan {fmt(h['mean_kepulauan'], 2)}.")
    with b:
        with kartu("pulau"):
            bagian("Penyebab utama: jumlah pulau")
            st.plotly_chart(hambatan_pulau(df), use_container_width=True, config=CFG_PLOT)
    r = df["Skor_Hambatan"].corr(df["Jumlah_Pulau"])
    insight("Cara membaca grafik pulau",
            f"Skor hambatan disusun dari jumlah pulau, jarak ke ibu kota, dan luas wilayah, tetapi jumlah pulau paling "
            f"menentukan (korelasi {fmt(r, 2)}, maksimal 1). Artinya kecamatan yang punya banyak pulau "
            "otomatis berskor tinggi. Jadi besarnya selisih daratan dan kepulauan di sini menggambarkan kondisi "
            "geografis, bukan temuan tambahan.", "biru", "i")
