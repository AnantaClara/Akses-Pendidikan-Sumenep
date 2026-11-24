"""Panel rincian di sebelah peta: daftar peringkat (jika belum memilih kecamatan) atau rincian kecamatan."""
import streamlit as st

from .content import HINT_HAMBATAN, HINT_KETERSEDIAAN, HINT_PRIORITAS, KALIMAT_KELOMPOK
from .helpers import fmt
from .theme import BLUE, GREEN, WARM, chip, kartu, meter

FOKUS = {
    "Ketersediaan": dict(kolom="Skor_Ketersediaan", warna=GREEN, kat="Kategori_Ketersediaan",
                         hint=HINT_KETERSEDIAAN, label="Ketersediaan sekolah",
                         atas="Paling lengkap", bawah="Paling terbatas", catatan="Peringkat 1 = paling lengkap"),
    "Hambatan": dict(kolom="Skor_Hambatan", warna=BLUE, kat="Kategori_Hambatan",
                     hint=HINT_HAMBATAN, label="Hambatan geografis",
                     atas="Paling sulit dijangkau", bawah="Paling mudah dijangkau",
                     catatan="Peringkat 1 = paling sulit dijangkau"),
    "Prioritas": dict(kolom="Prioritas", warna=WARM, kat=None, hint=HINT_PRIORITAS, label="Prioritas",
                      atas="Paling perlu didahulukan", bawah="Kondisi paling baik",
                      catatan="Peringkat 1 = paling perlu didahulukan"),
}


def _ribuan(x):
    return f"{int(round(float(x))):,}".replace(",", ".")


def _baris(n, nama, nilai, maks, warna, pilih=False, status=""):
    lebar = 0 if maks <= 0 else max(0, min(100, nilai / maks * 100))
    kelas = "rk sel" if pilih else "rk"
    titik = "#2E8B6A" if status == "Daratan" else "#2A5D8F"
    return (f'<div class="{kelas}"><span class="rk-n">{n}</span>'
            f'<span class="rk-name"><span style="color:{titik}">●</span> {nama}</span>'
            f'<div class="rk-bar"><div style="width:{lebar:.0f}%;background:{warna}"></div></div>'
            f'<span class="rk-v">{fmt(nilai, 2)}</span></div>')


def _level(rank, total):
    batas = total / 3
    return "Tinggi" if rank <= batas else "Sedang" if rank <= 2 * batas else "Rendah"


def panel(ctx, fokus, d_all, kolom, dff):
    """d_all = semua kecamatan (berisi kolom metrik), dff = kecamatan sesuai filter wilayah."""
    cfg = FOKUS[fokus]
    kec = ctx["kec"]
    d_all = d_all.copy()
    d_all["_rank"] = d_all[kolom].rank(ascending=False, method="min").astype(int)
    maks = float(d_all[kolom].max())

    with kartu("detail"):
        if kec == "Semua":
            st.markdown('<div class="sec-title">Peringkat semua kecamatan</div>'
                        f'<div class="sec-note">{cfg["catatan"]}, dari {len(d_all)} kecamatan. '
                        '<span style="color:#2E8B6A">●</span> daratan &nbsp;<span style="color:#2A5D8F">●</span> kepulauan. '
                        'Pilih satu kecamatan di filter untuk melihat rinciannya.</div>', unsafe_allow_html=True)
            sub = d_all.loc[dff.index].sort_values("_rank")
            html = '<div class="rk-scroll">' + "".join(
                _baris(int(r["_rank"]), r["Kecamatan"], r[kolom], maks, cfg["warna"], status=r["Status_Wilayah"])
                for _, r in sub.iterrows()) + "</div>"
            st.markdown(html, unsafe_allow_html=True)
            return

        r = d_all[d_all["Kecamatan"] == kec].iloc[0]
        kelas = "daratan" if r["Status_Wilayah"] == "Daratan" else "kepulauan"
        st.markdown(
            f'<div style="font-size:1.5rem;font-weight:800;letter-spacing:-.02em">{r["Kecamatan"]}</div>'
            + chip(r["Status_Wilayah"], kelas) + chip(f'Peringkat {int(r["_rank"])} dari {len(d_all)}', "rank"),
            unsafe_allow_html=True)
        st.caption(cfg["catatan"])

        if fokus == "Prioritas":
            lv = _level(int(r["_rank"]), len(d_all))
            meter("Prioritas", f'{fmt(r[kolom], 2)} · {lv}', r[kolom] * 100, WARM, HINT_PRIORITAS[lv])
            meter("Ketersediaan sekolah", f'{fmt(r["Skor_Ketersediaan"], 2)} · {r["Kategori_Ketersediaan"]}',
                  r["Skor_Ketersediaan"] * 100, GREEN, HINT_KETERSEDIAAN[r["Kategori_Ketersediaan"]])
            meter("Hambatan geografis", f'{fmt(r["Skor_Hambatan"], 2)} · {r["Kategori_Hambatan"]}',
                  r["Skor_Hambatan"] * 100, BLUE, HINT_HAMBATAN[r["Kategori_Hambatan"]])
        else:
            meter(cfg["label"], f'{fmt(r[kolom], 2)} · {r[cfg["kat"]]}', r[kolom] * 100, cfg["warna"],
                  cfg["hint"][r[cfg["kat"]]])

        st.markdown(
            '<div class="fakta">'
            f'<div><b>{_ribuan(r["Total"])}</b>penduduk</div>'
            f'<div><b>{int(r["Total_Sekolah"])}</b>sekolah</div>'
            f'<div><b>{_ribuan(r["Total_Guru"])}</b>guru</div>'
            f'<div><b>{int(r["Jumlah_Pulau"])}</b>pulau</div>'
            f'<div><b>{fmt(r["Jarak_Ibu Kota"], 0)} km</b>ke ibu kota kabupaten</div>'
            f'<div><b>{fmt(r["Luas_Wilayah"], 1)} km²</b>luas wilayah</div>'
            '</div>', unsafe_allow_html=True)
        if fokus == "Prioritas" and ctx["spasial_ok"] and "Kelompok" in r.index:
            st.markdown(f'<div class="def" style="margin-top:14px">{KALIMAT_KELOMPOK[r["Kelompok"]]}</div>',
                        unsafe_allow_html=True)
