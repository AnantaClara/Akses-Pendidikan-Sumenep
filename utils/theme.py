"""Tema visual: warna, CSS, dan komponen kecil agar tampilan konsisten."""
import base64
from pathlib import Path

import streamlit as st

BASE = Path(__file__).resolve().parent.parent

# Palet: navy klasik + aksen hijau, masing-masing indikator punya warna sendiri.
NAVY = "#0E2F44"
INK = "#14212B"
MUTED = "#5E6B76"
LINE = "#E3E8EC"
BG = "#F4F7F6"
GREEN = "#1E8E6B"
BLUE = "#2A5D8F"
WARM = "#C2552B"

C_DARATAN = "#2E8B6A"
C_KEPULAUAN = "#2A5D8F"
STATUS_COLORS = {"Daratan": C_DARATAN, "Kepulauan": C_KEPULAUAN}
STATUS_SIMBOL = {"Daratan": "circle", "Kepulauan": "diamond"}

SCALE_KETERSEDIAAN = ["#EAF5F0", "#BFE0D2", "#7DC0A6", "#3E9C7C", "#12634A"]
SCALE_HAMBATAN = ["#EAF1F8", "#C3D8EC", "#86B1D6", "#4A82B8", "#1F4E7E"]
SCALE_PRIORITAS = ["#FBF3E6", "#F6D8A8", "#EDA55C", "#D9622B", "#9E2A1B"]

KELOMPOK_COLORS = {
    "Kelompok prioritas tinggi": "#C0392B",
    "Kelompok prioritas rendah": "#2A5D8F",
    "Tanpa pola khusus": "#D5DBE0",
}

FONT = "'Plus Jakarta Sans', 'Segoe UI', sans-serif"

_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"], .stMarkdown, button, input, textarea, label {
    font-family: %FONT%;
}
#MainMenu, footer {visibility: hidden;}
header[data-testid="stHeader"] {background: transparent;}
.stApp {background: %BG%;}
.block-container {padding-top: 1.8rem; padding-bottom: 3rem; max-width: 1240px;}

/* ---------- Sidebar ---------- */
section[data-testid="stSidebar"] {background: %NAVY%;}
section[data-testid="stSidebar"] .block-container {padding-top: 1.6rem;}
section[data-testid="stSidebar"] p, section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] span, section[data-testid="stSidebar"] li,
section[data-testid="stSidebar"] summary {color: #DCE7EC !important;}
.logo-row {display: flex; gap: 10px; align-items: center; margin-bottom: 18px;}
.logo-box {background: #fff; border-radius: 12px; height: 56px; padding: 0 12px;
           display: flex; align-items: center; justify-content: center;}
.logo-box img {height: 38px; width: auto; display: block;}
.side-title {font-weight: 800; font-size: 1.08rem; color: #fff; line-height: 1.3; letter-spacing: -0.01em;}
.side-sub {color: #9FB3C0; font-size: .8rem; margin: 4px 0 18px 0; line-height: 1.45;}
section[data-testid="stSidebar"] div[role="radiogroup"] {gap: 4px;}
section[data-testid="stSidebar"] div[role="radiogroup"] > label {
    padding: 10px 14px; border-radius: 10px; cursor: pointer; transition: background .15s;
}
section[data-testid="stSidebar"] div[role="radiogroup"] > label > div:first-child {display: none;}
section[data-testid="stSidebar"] div[role="radiogroup"] > label:hover {background: rgba(255,255,255,.08);}
section[data-testid="stSidebar"] div[role="radiogroup"] > label:has(input:checked) {
    background: rgba(255,255,255,.14); box-shadow: inset 3px 0 0 #5FD0A8;
}
section[data-testid="stSidebar"] div[role="radiogroup"] > label p {font-weight: 600; font-size: .95rem;}
section[data-testid="stSidebar"] [data-testid="stExpander"] {
    background: rgba(255,255,255,.06); border: 1px solid rgba(255,255,255,.12); border-radius: 10px;
}

/* ---------- Judul halaman ---------- */
.eyebrow {color: %GREEN%; font-size: .78rem; font-weight: 700; letter-spacing: .12em; text-transform: uppercase;}
.page-title {font-size: 2rem; font-weight: 800; color: %INK%; letter-spacing: -0.025em; line-height: 1.2; margin: 2px 0 6px 0;}
.page-sub {color: %MUTED%; font-size: 1.02rem; margin-bottom: 1.2rem; max-width: 820px; line-height: 1.55;}
.sec-title {font-size: 1.12rem; font-weight: 700; color: %INK%; margin: 0 0 2px 0; letter-spacing: -0.01em;}
.sec-note {color: %MUTED%; font-size: .88rem; margin: 0 0 .5rem 0; line-height: 1.5;}

/* ---------- Kartu ---------- */
[class*="st-key-card"] {
    background: #fff; border: 1px solid %LINE%; border-radius: 16px; padding: 20px 22px;
    box-shadow: 0 1px 2px rgba(16,40,56,.04), 0 6px 18px rgba(16,40,56,.04);
}
[class*="st-key-card"] [data-testid="stExpander"] {border: 1px solid %LINE%; border-radius: 10px; box-shadow: none;}

/* ---------- Meter skor ---------- */
.meter {margin: 14px 0 2px 0;}
.meter-head {display: flex; justify-content: space-between; align-items: baseline; font-size: .9rem; color: %INK%; font-weight: 600;}
.meter-head b {font-weight: 700;}
.meter-track {height: 9px; border-radius: 999px; background: #EDF1F3; margin-top: 6px; overflow: hidden;}
.meter-fill {height: 100%; border-radius: 999px;}
.meter-hint {color: %MUTED%; font-size: .82rem; margin-top: 5px; line-height: 1.45;}

/* ---------- Chip, catatan, fakta ---------- */
.chip {display: inline-block; padding: 3px 11px; border-radius: 999px; font-size: .78rem; font-weight: 600; margin-right: 6px;}
.chip.daratan {background: #E3F3EC; color: #19694F;}
.chip.kepulauan {background: #E1EBF5; color: #1F4B75;}
.chip.rank {background: #FBEBE1; color: #9E3A16;}
.fakta {display: grid; grid-template-columns: 1fr 1fr; gap: 10px 14px; margin-top: 16px;}
.fakta div {font-size: .8rem; color: %MUTED%; line-height: 1.3;}
.fakta b {display: block; font-size: 1.12rem; color: %INK%; font-weight: 700;}
.insight {display: flex; gap: 14px; align-items: flex-start; padding: 14px 16px; border-radius: 12px;
          background: #EEF6F2; border: 1px solid #D6EADF; margin-bottom: 10px; line-height: 1.55; color: %INK%;}
.insight.biru {background: #EEF3F9; border-color: #D5E1EE;}
.insight.hangat {background: #FDF3EA; border-color: #F4DEC8;}
.insight .ico {font-weight: 800; font-size: 1.05rem; line-height: 1.3; min-width: 22px; text-align: center; color: %GREEN%;}
.insight.biru .ico {color: %BLUE%;}
.insight.hangat .ico {color: %WARM%;}
.insight b.h {display: block; margin-bottom: 1px;}
.def {color: %MUTED%; font-size: .9rem; line-height: 1.55; margin: 2px 0 14px 0;}
.def b {color: %INK%;}
.legend-dot {display: inline-block; width: 10px; height: 10px; border-radius: 50%; margin-right: 6px;}

.page-title {font-size: 2.15rem; font-weight: 800; color: %INK%; letter-spacing: -0.03em; line-height: 1.15; margin: 0;}
.accent {width: 54px; height: 5px; border-radius: 999px; background: linear-gradient(90deg, %GREEN%, #5FD0A8); margin: 10px 0 14px 0;}
.lead {font-size: 1.12rem; color: #2B3A45; line-height: 1.6; max-width: 900px; margin-bottom: 1.3rem;}
.lead b {color: %INK%; background: linear-gradient(transparent 62%, #CDEBDD 62%);}
section[data-testid="stSidebar"] [data-baseweb="select"] * {color: %INK% !important;}
.filter-label {color: #9FB3C0; font-size: .72rem; font-weight: 700; letter-spacing: .12em; text-transform: uppercase; margin: 6px 0 2px 0;}
.rk-h {font-size: .78rem; font-weight: 700; color: %MUTED%; text-transform: uppercase; letter-spacing: .06em; margin: 14px 0 4px 0;}
.rk {display: grid; grid-template-columns: 20px 1fr 84px 38px; gap: 8px; align-items: center; font-size: .9rem;
     padding: 5px 0; border-bottom: 1px solid #F0F3F5; color: %INK%;}
.rk-n {color: %MUTED%; font-size: .8rem; font-weight: 600;}
.rk-name {font-weight: 600;}
.rk-bar {height: 7px; background: #EDF1F3; border-radius: 999px; overflow: hidden;}
.rk-bar div {height: 100%; border-radius: 999px;}
.rk-v {text-align: right; font-weight: 700; font-size: .85rem;}
.hero {border-radius: 18px; padding: 34px 34px 30px 34px; min-height: 210px; margin: 0 0 18px 0; position: relative; overflow: hidden;
  box-shadow: 0 6px 20px rgba(14,47,68,.18);}
.hero:after {content: ""; position: absolute; right: -50px; top: -60px; width: 240px; height: 240px; border-radius: 50%;
  background: rgba(255,255,255,.08);}
.hero-eyebrow {color: rgba(255,255,255,.7); font-size: .74rem; font-weight: 700; letter-spacing: .16em; text-transform: uppercase;}
.hero-title {color: #fff; font-size: 2.2rem; font-weight: 800; letter-spacing: -.03em; line-height: 1.15; margin: 4px 0 8px 0;}
.hero-lead {color: rgba(255,255,255,.92); font-size: 1.08rem; line-height: 1.55; max-width: 860px; position: relative;}
.hero-title, .hero-lead {text-shadow: 0 1px 8px rgba(0,0,0,.35);}
.kpi-row {display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 14px; margin: 0 0 18px 0;}
.kpi {background: #fff; border-radius: 14px; border-left: 5px solid %GREEN%; padding: 14px 16px; display: flex; gap: 13px;
  align-items: center; box-shadow: 0 2px 10px rgba(14,47,68,.08);}
.kpi-ico {width: 44px; height: 44px; border-radius: 12px; display: flex; align-items: center; justify-content: center; font-size: 1.4rem; flex: none;}
.kpi-l {font-size: .78rem; color: %MUTED%; font-weight: 600;}
.kpi-v {font-size: 1.35rem; font-weight: 800; color: %INK%; line-height: 1.2; word-break: break-word;}
@media (max-width: 700px) {.hero-title {font-size: 1.6rem;} .hero {padding: 24px 20px;} .hero-lead {font-size: .98rem;}}
.rk-scroll {max-height: 470px; overflow-y: auto; padding-right: 6px; margin-top: 8px;}
.rk.sel {background: #F1F6F4; border-radius: 8px; box-shadow: 0 0 0 5px #F1F6F4;}
</style>
"""


def inject_css():
    css = _CSS
    for k, v in {"%FONT%": FONT, "%NAVY%": NAVY, "%INK%": INK, "%MUTED%": MUTED, "%LINE%": LINE,
                 "%BG%": BG, "%GREEN%": GREEN, "%BLUE%": BLUE, "%WARM%": WARM}.items():
        css = css.replace(k, v)
    st.markdown(css, unsafe_allow_html=True)


def _b64(nama):
    data = (BASE / "assets" / nama).read_bytes()
    jenis = "jpeg" if nama.lower().endswith(("jpg", "jpeg")) else "png"
    return f"data:image/{jenis};base64,{base64.b64encode(data).decode()}"


def logo_html():
    """Dua logo dengan tinggi yang sama."""
    try:
        return ('<div class="logo-row">'
                f'<div class="logo-box"><img src="{_b64("brida.jpeg")}" alt="BRIDA"></div>'
                f'<div class="logo-box"><img src="{_b64("unesa.jpg")}" alt="UNESA"></div></div>')
    except OSError:
        return ""


def _rgba(hex_, a):
    h = hex_.lstrip("#")
    return f"rgba({int(h[0:2], 16)},{int(h[2:4], 16)},{int(h[4:6], 16)},{a})"


def judul(judul_utama, temuan="", warna=None, label="", gambar=None):
    """Banner berfoto: label kecil, judul besar, satu kalimat temuan. Foto diberi lapisan warna halaman."""
    warna = warna or GREEN
    lapis = f"linear-gradient(110deg,{_rgba(NAVY, .93)} 0%,{_rgba(NAVY, .72)} 48%,{_rgba(warna, .55)} 100%)"
    try:
        latar = f"{lapis},url({_b64(gambar)}) center/cover" if gambar else \
            f"linear-gradient(120deg,{NAVY} 0%,{warna} 135%)"
    except OSError:
        latar = f"linear-gradient(120deg,{NAVY} 0%,{warna} 135%)"
    st.markdown(
        f'<div class="hero" style="background:{latar}">'
        f'<div class="hero-eyebrow">{label}</div><div class="hero-title">{judul_utama}</div>'
        + (f'<div class="hero-lead">{temuan}</div>' if temuan else "") + '</div>',
        unsafe_allow_html=True)


def kpi(daftar):
    """Deretan kartu angka. daftar = [(ikon, label, nilai, warna), ...]"""
    html = "".join(
        f'<div class="kpi" style="border-left-color:{w}"><div class="kpi-ico" style="background:{_rgba(w, .12)}">{i}</div>'
        f'<div><div class="kpi-l">{l}</div><div class="kpi-v">{v}</div></div></div>'
        for i, l, v, w in daftar)
    st.markdown(f'<div class="kpi-row">{html}</div>', unsafe_allow_html=True)


def kartu(nama):
    """Wadah putih dengan bayangan lembut (butuh Streamlit >= 1.40)."""
    return st.container(key=f"card_{nama}")


def bagian(judul_bagian, catatan=""):
    st.markdown(f'<div class="sec-title">{judul_bagian}</div>', unsafe_allow_html=True)
    if catatan:
        st.markdown(f'<div class="sec-note">{catatan}</div>', unsafe_allow_html=True)


def definisi(html):
    st.markdown(f'<div class="def">{html}</div>', unsafe_allow_html=True)


def insight(judul_kecil, isi, nada="hijau", ikon="i"):
    kelas = {"hijau": "", "biru": " biru", "hangat": " hangat"}.get(nada, "")
    st.markdown(
        f'<div class="insight{kelas}"><div class="ico">{ikon}</div>'
        f'<div><b class="h">{judul_kecil}</b>{isi}</div></div>',
        unsafe_allow_html=True,
    )


def meter(label, nilai_teks, persen, warna, hint=""):
    persen = max(0, min(100, persen))
    st.markdown(
        f'<div class="meter"><div class="meter-head"><span>{label}</span><b>{nilai_teks}</b></div>'
        f'<div class="meter-track"><div class="meter-fill" style="width:{persen:.0f}%;background:{warna}"></div></div>'
        f'<div class="meter-hint">{hint}</div></div>',
        unsafe_allow_html=True,
    )


def chip(teks, kelas):
    return f'<span class="chip {kelas}">{teks}</span>'


def gaya_fig(fig, tinggi=420, legenda=True):
    """Gaya grafik plotly yang seragam."""
    fig.update_layout(
        font=dict(family=FONT, size=13, color=INK),
        plot_bgcolor="white", paper_bgcolor="white",
        margin=dict(l=4, r=4, t=10, b=4), height=tinggi,
        legend=dict(orientation="h", yanchor="bottom", y=1.0, x=0, title=None, font=dict(size=12)),
        showlegend=legenda,
        hoverlabel=dict(font_size=13, font_family=FONT, bgcolor="white", bordercolor=LINE),
    )
    fig.update_xaxes(showgrid=False, linecolor=LINE, ticks="", zeroline=False)
    fig.update_yaxes(gridcolor="#EEF1F3", zeroline=False, linecolor="rgba(0,0,0,0)", ticks="")
    return fig


def pilih(label, opsi, kunci):
    """Tombol pilihan segmented (Streamlit >= 1.40), cadangan: radio horizontal."""
    if hasattr(st, "segmented_control"):
        v = st.segmented_control(label, opsi, default=opsi[0], key=kunci, label_visibility="collapsed")
        return v if v in opsi else opsi[0]
    return st.radio(label, opsi, horizontal=True, key=kunci, label_visibility="collapsed")
