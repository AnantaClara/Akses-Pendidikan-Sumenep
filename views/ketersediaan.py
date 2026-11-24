import streamlit as st

from utils.charts import indikator_wilayah, ranking_semua, sebaran_wilayah
from utils.content import DEFINISI
from utils.helpers import bandingkan, fmt, fmt_p
from utils.theme import GREEN, SCALE_KETERSEDIAAN, bagian, definisi, insight, judul, kartu, kpi
from views._umum import CFG_PLOT, peta_dan_panel


def show(ctx):
    df = ctx["df"]
    h = bandingkan(df, "Skor_Ketersediaan")
    sama = h["p"] > 0.05
    judul("Ketersediaan sekolah",
          "Sekolah dan guru di kepulauan tidak lebih sedikit dibanding daratan." if sama else
          "Ketersediaan sekolah berbeda nyata antara daratan dan kepulauan.",
          GREEN, "Halaman 1 · Ketersediaan", "hero_masjid.jpg")
    d = ctx["dff"]
    kpi([("🏫", "Rata-rata skor", fmt(d["Skor_Ketersediaan"].mean(), 2), GREEN),
         ("📚", "Total sekolah", f"{int(d['Total_Sekolah'].sum()):,}".replace(",", "."), "#2A5D8F"),
         ("🏆", "Paling lengkap", d.loc[d["Skor_Ketersediaan"].idxmax(), "Kecamatan"], "#D4A017"),
         ("📍", "Paling terbatas", d.loc[d["Skor_Ketersediaan"].idxmin(), "Kecamatan"], "#C2552B")])
    definisi(DEFINISI["Ketersediaan"])

    peta_dan_panel(ctx, "Ketersediaan", "Skor_Ketersediaan", "Ketersediaan", SCALE_KETERSEDIAAN,
                   "Sebaran ketersediaan sekolah", "Makin hijau tua, makin lengkap sekolah dan gurunya.")

    with kartu("urut"):
        bagian("Urutan semua kecamatan", "Dari yang paling lengkap ke paling terbatas. Kecamatan terpilih diberi warna penuh.")
        st.plotly_chart(ranking_semua(ctx["dff"], "Skor_Ketersediaan", "Skor ketersediaan", GREEN,
                                      ctx["kec"] if ctx["kec"] != "Semua" else None, [0, 1.05]),
                        use_container_width=True, config=CFG_PLOT)

    with kartu("indikator"):
        bagian("Rata-rata tiap indikator", "Apa yang membentuk skor: sekolah dan guru per penduduk dan per desa.")
        st.plotly_chart(indikator_wilayah(df, {"Sekolah_per1000": "Sekolah per 1.000 penduduk",
                                                "Guru_per1000": "Guru per 1.000 penduduk",
                                                "Sekolah_per_Desa": "Sekolah per desa",
                                                "Guru_per_Desa": "Guru per desa"}),
                        use_container_width=True, config=CFG_PLOT)

    with kartu("banding"):
        bagian("Daratan dibanding kepulauan", "Tiap titik adalah satu kecamatan.")
        st.plotly_chart(sebaran_wilayah(df, "Skor_Ketersediaan", "Skor ketersediaan"),
                        use_container_width=True, config=CFG_PLOT)
        if sama:
            insight("Hampir sama",
                    f"Rata-rata skor daratan {fmt(h['mean_daratan'], 2)} dan kepulauan "
                    f"{fmt(h['mean_kepulauan'], 2)}, selisihnya tidak cukup besar untuk disebut berbeda "
                    f"(p = {fmt_p(h['p'])}). Kesenjangan akses lebih terlihat pada hambatan geografis.", "hijau", "✓")
        else:
            insight("Ada perbedaan",
                    f"Rata-rata skor daratan {fmt(h['mean_daratan'], 2)} dan kepulauan "
                    f"{fmt(h['mean_kepulauan'], 2)} (p = {fmt_p(h['p'])}).", "hangat", "!")
