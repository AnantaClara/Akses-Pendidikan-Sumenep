import streamlit as st

from utils.charts import bump_bobot, komposisi, matriks, moran_scatter, top_bobot
from utils.content import DEFINISI, GLOSARIUM, KETAHANAN, KLASTER_INDIKATOR, POLA, POLA_TEKNIS, REGRESI
from utils.helpers import fmt
from utils.theme import (KELOMPOK_COLORS, SCALE_PRIORITAS, bagian, definisi, insight, judul, kartu, meter,
                         pilih, WARM, kpi)
from views._umum import CFG_PLOT, peta_dan_panel


def _top3(df, w):
    alt = w * (1 - df["Skor_Ketersediaan"]) + (1 - w) * df["Skor_Hambatan"]
    return df.assign(P=alt).sort_values("P", ascending=False)["Kecamatan"].head(3).tolist()


def show(ctx):
    df = ctx["df"]
    top = df.sort_values("Prioritas", ascending=False)["Kecamatan"].head(3).tolist()
    judul("Prioritas intervensi", f"Yang paling perlu didahulukan: {', '.join(top)}.",
          WARM, "Halaman 3 · Prioritas", "hero_masjid.jpg")
    d = ctx["dff"]
    kpi([("🎯", "Prioritas tertinggi", d.loc[d["Prioritas"].idxmax(), "Kecamatan"], WARM),
         ("🔴", "Kecamatan prioritas tinggi", f"{int((d['Level_Prioritas'] == 'Tinggi').sum())} dari {len(d)}", "#C0392B"),
         ("📊", "Rata-rata skor", fmt(d["Prioritas"].mean(), 2), "#2A5D8F"),
         ("✅", "Kondisi terbaik", d.loc[d["Prioritas"].idxmin(), "Kecamatan"], "#1E8E6B")])
    definisi(DEFINISI["Prioritas"])

    tambahan = None
    if ctx["spasial_ok"]:
        def tambahan(kol, lab, sk):
            with st.container():
                mode = pilih("Tampilan peta", ["Skor prioritas", "Kelompok wilayah"], "mode_peta")
            if mode == "Kelompok wilayah":
                return "Kelompok", "Kelompok wilayah", None, KELOMPOK_COLORS
            return kol, lab, sk, None

    peta_dan_panel(ctx, "Prioritas", "Prioritas", "Prioritas", SCALE_PRIORITAS,
                   "Sebaran prioritas", "Makin oranye tua, makin perlu didahulukan.", tambahan)

    with kartu("komposisi"):
        bagian("Dari mana skor prioritas berasal?",
               "Setiap batang = satu kecamatan, urut dari prioritas tertinggi. Hijau: sumbangan kekurangan sekolah, biru: sumbangan hambatan.")
        st.plotly_chart(komposisi(ctx["dff"]), use_container_width=True, config=CFG_PLOT)

    with kartu("matriks"):
        bagian("Mengapa prioritasnya tinggi?",
               "Kiri atas = sekolah terbatas sekaligus sulit dijangkau. Garis putus-putus adalah rata-rata.")
        st.plotly_chart(matriks(df), use_container_width=True, config=CFG_PLOT)

    with kartu("bobot"):
        bagian("Bagaimana jika bobotnya diubah?",
               "Skor prioritas memakai bobot 50% : 50% (kekurangan sekolah : hambatan). Geser untuk mencoba bobot lain.")
        w_pct = st.select_slider("Bobot kekurangan sekolah", options=[30, 40, 50, 60, 70], value=50,
                                 format_func=lambda v: f"{v}% : {100 - v}%")
        kiri, kanan = st.columns([3, 2], gap="medium")
        with kiri:
            st.markdown("**Peringkat tiap kecamatan di semua bobot**")
            st.plotly_chart(bump_bobot(df, pilih_w=w_pct), use_container_width=True, config=CFG_PLOT)
        with kanan:
            st.markdown(f"**10 teratas pada bobot {w_pct}% : {100 - w_pct}%**")
            st.plotly_chart(top_bobot(df, w_pct), use_container_width=True, config=CFG_PLOT)
            st.caption("▲▼ = naik atau turun dibanding bobot 50% : 50%.")
        dasar, kini = _top3(df, 0.5), _top3(df, w_pct / 100)
        if kini == dasar:
            insight("Tiga teratas sama", f"<b>{', '.join(kini)}</b> tetap tiga teratas pada bobot ini.", "hijau", "✓")
        else:
            insight("Tiga teratas berubah",
                    f"Menjadi <b>{', '.join(kini)}</b> (pada 50% : 50% adalah {', '.join(dasar)}). "
                    "Urutan teratas cukup peka terhadap bobot.", "hangat", "!")

    if ctx["spasial_ok"]:
        with st.expander("Detail analisis pola antar-wilayah"):
            st.markdown("**Apakah kecamatan bertetangga cenderung mirip?**")
            for nama, nilai, kuat, ket in POLA:
                meter(nama, f"{fmt(nilai, 2)} · {kuat}", nilai / 0.6 * 100, WARM, ket)
            if {"Prioritas_z", "Prioritas_lag"}.issubset(df.columns):
                st.plotly_chart(moran_scatter(df), use_container_width=True, config=CFG_PLOT)
            st.markdown("**Istilah**")
            st.dataframe(GLOSARIUM, hide_index=True, use_container_width=True)
            st.markdown("**Hasil uji**")
            st.dataframe(POLA_TEKNIS, hide_index=True, use_container_width=True)
            st.markdown("**Jika jumlah tetangga diubah**")
            st.dataframe(KETAHANAN, hide_index=True, use_container_width=True)
            st.markdown("**Kelompok pada ketersediaan dan hambatan**")
            st.dataframe(KLASTER_INDIKATOR, hide_index=True, use_container_width=True)
            st.markdown("**Apakah pulau dan jarak menjelaskan ketersediaan?**")
            st.dataframe(REGRESI, hide_index=True, use_container_width=True)
            st.caption("Hanya sekitar 4–5% variasi ketersediaan yang dijelaskan jumlah pulau dan jarak. "
                       "Dengan 27 kecamatan, hasil dibaca sebagai indikasi.")
