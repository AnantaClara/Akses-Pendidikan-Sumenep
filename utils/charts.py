"""Grafik plotly: dibuat khusus agar mudah dibaca dan tidak monoton."""
import numpy as np
import plotly.graph_objects as go

from .theme import BLUE, GREEN, INK, LINE, MUTED, STATUS_COLORS, STATUS_SIMBOL, WARM, gaya_fig


def _fmt(x):
    return f"{x:.2f}".replace(".", ",")


def sebaran_wilayah(df, kolom, judul_x):
    """Setiap kecamatan satu titik; garis tebal = rata-rata kelompok."""
    rng = np.random.default_rng(7)
    posisi = {"Kepulauan": 0, "Daratan": 1}
    fig = go.Figure()
    for wilayah in ["Daratan", "Kepulauan"]:
        g = df[df["Status_Wilayah"] == wilayah]
        y = posisi[wilayah] + rng.uniform(-0.17, 0.17, len(g))
        fig.add_trace(go.Scatter(
            x=g[kolom], y=y, mode="markers", name=wilayah, text=g["Kecamatan"],
            marker=dict(size=12, color=STATUS_COLORS[wilayah], symbol=STATUS_SIMBOL[wilayah],
                        opacity=0.9, line=dict(width=1.2, color="white")),
            hovertemplate="<b>%{text}</b><br>" + judul_x + ": %{x:.2f}<extra></extra>"))
        m = float(g[kolom].mean())
        fig.add_trace(go.Scatter(x=[m, m], y=[posisi[wilayah] - 0.34, posisi[wilayah] + 0.34], mode="lines",
                                 line=dict(color=INK, width=3), showlegend=False,
                                 hovertemplate=f"Rata-rata {wilayah}: {_fmt(m)}<extra></extra>"))
        fig.add_annotation(x=m, y=posisi[wilayah] + 0.46, text=f"rata-rata {_fmt(m)}", showarrow=False,
                           font=dict(size=11, color=INK))
    fig.update_yaxes(tickvals=[0, 1], ticktext=["Kepulauan", "Daratan"], range=[-0.65, 1.75],
                     showgrid=False, tickfont=dict(size=13))
    fig.update_xaxes(range=[0, 1], showgrid=True, gridcolor="#EEF1F3", title=judul_x)
    return gaya_fig(fig, 330, legenda=False)


def matriks(df):
    """Ketersediaan (x) vs hambatan (y), dibagi empat kuadran dengan label bahasa sehari-hari."""
    mx = float(df["Skor_Ketersediaan"].mean())
    my = float(df["Skor_Hambatan"].mean())
    x0, x1, y0, y1 = 0.0, 0.9, -0.09, 1.06
    fig = go.Figure()
    fig.add_shape(type="rect", x0=x0, x1=mx, y0=my, y1=y1, fillcolor="rgba(194,85,43,0.10)",
                  line_width=0, layer="below")
    fig.add_shape(type="rect", x0=mx, x1=x1, y0=y0, y1=my, fillcolor="rgba(30,142,107,0.09)",
                  line_width=0, layer="below")
    fig.add_shape(type="line", x0=mx, x1=mx, y0=y0, y1=y1, line=dict(color="#9AA7B1", width=1, dash="dot"))
    fig.add_shape(type="line", x0=x0, x1=x1, y0=my, y1=my, line=dict(color="#9AA7B1", width=1, dash="dot"))
    for wilayah in ["Daratan", "Kepulauan"]:
        g = df[df["Status_Wilayah"] == wilayah]
        label = np.where(g["Peringkat"] <= 5, g["Kecamatan"], "")
        fig.add_trace(go.Scatter(
            x=g["Skor_Ketersediaan"], y=g["Skor_Hambatan"], mode="markers+text", name=wilayah,
            text=label, textposition="middle right", textfont=dict(size=11, color=INK),
            customdata=g[["Kecamatan", "Prioritas"]].to_numpy(),
            marker=dict(size=13, color=STATUS_COLORS[wilayah], symbol=STATUS_SIMBOL[wilayah],
                        line=dict(width=1.2, color="white")),
            hovertemplate="<b>%{customdata[0]}</b><br>Ketersediaan: %{x:.2f}<br>Hambatan: %{y:.2f}"
                          "<br>Prioritas: %{customdata[1]:.2f}<extra></extra>"))
    fig.add_annotation(x=x0 + 0.01, y=y1 - 0.01, xanchor="left", yanchor="top",
                       text="<b>Sekolah terbatas, sulit dijangkau</b><br>perlu didahulukan",
                       font=dict(size=11.5, color=WARM), showarrow=False, align="left")
    fig.add_annotation(x=x1 - 0.01, y=y0 + 0.01, xanchor="right", yanchor="bottom",
                       text="<b>Sekolah lengkap, mudah dijangkau</b><br>kondisi baik",
                       font=dict(size=11.5, color=GREEN), showarrow=False, align="right")
    fig.add_annotation(x=x1 - 0.01, y=y1 - 0.01, xanchor="right", yanchor="top",
                       text="Sekolah lengkap,<br>tetapi sulit dijangkau", font=dict(size=11, color=MUTED),
                       showarrow=False, align="right")
    fig.add_annotation(x=x0 + 0.01, y=y0 + 0.01, xanchor="left", yanchor="bottom",
                       text="Sekolah terbatas,<br>tetapi mudah dijangkau", font=dict(size=11, color=MUTED),
                       showarrow=False, align="left")
    fig.update_xaxes(range=[x0, x1], title="Ketersediaan sekolah  (makin ke kanan makin baik)",
                     showgrid=False, linecolor=LINE)
    fig.update_yaxes(range=[y0, y1], title="Hambatan geografis  (makin ke atas makin sulit)", showgrid=False)
    return gaya_fig(fig, 540)


def hambatan_pulau(df):
    fig = go.Figure()
    for wilayah in ["Daratan", "Kepulauan"]:
        g = df[df["Status_Wilayah"] == wilayah]
        label = np.where(g["Jumlah_Pulau"] >= 12, g["Kecamatan"], "")
        fig.add_trace(go.Scatter(
            x=g["Jumlah_Pulau"], y=g["Skor_Hambatan"], mode="markers+text", name=wilayah, text=label,
            textposition="top left", textfont=dict(size=11, color=INK), customdata=g["Kecamatan"],
            marker=dict(size=13, color=STATUS_COLORS[wilayah], symbol=STATUS_SIMBOL[wilayah],
                        line=dict(width=1.2, color="white")),
            hovertemplate="<b>%{customdata}</b><br>Jumlah pulau: %{x}<br>Hambatan: %{y:.2f}<extra></extra>"))
    fig.update_xaxes(title="Jumlah pulau dalam kecamatan", showgrid=False, linecolor=LINE)
    fig.update_yaxes(title="Skor hambatan", range=[-0.05, 1.05], gridcolor="#EEF1F3")
    return gaya_fig(fig, 400)


def moran_scatter(df):
    from .theme import KELOMPOK_COLORS
    fig = go.Figure()
    for kel, warna in KELOMPOK_COLORS.items():
        g = df[df["Kelompok"] == kel]
        if g.empty:
            continue
        fig.add_trace(go.Scatter(x=g["Prioritas_z"], y=g["Prioritas_lag"], mode="markers", name=kel,
                                 text=g["Kecamatan"],
                                 marker=dict(size=11, color=warna, line=dict(width=1, color="white")),
                                 hovertemplate="<b>%{text}</b><extra></extra>"))
    x = df["Prioritas_z"].to_numpy(dtype=float)
    y = df["Prioritas_lag"].to_numpy(dtype=float)
    b = np.polyfit(x, y, 1)
    xs = np.array([x.min(), x.max()])
    fig.add_trace(go.Scatter(x=xs, y=b[0] * xs + b[1], mode="lines", showlegend=False,
                             line=dict(color=INK, width=1.5), hoverinfo="skip"))
    fig.add_hline(y=0, line_color="#9AA7B1", line_width=1)
    fig.add_vline(x=0, line_color="#9AA7B1", line_width=1)
    fig.update_xaxes(title="Prioritas kecamatan (dibakukan)", showgrid=False)
    fig.update_yaxes(title="Rata-rata prioritas tetangga", gridcolor="#EEF1F3")
    return gaya_fig(fig, 400)


def ranking_semua(df, kolom, judul_x, warna, sorot=None, rentang=None):
    """Batang horizontal untuk semua kecamatan (urut dari nilai tertinggi), kecamatan terpilih ditebalkan."""
    d = df.sort_values(kolom, ascending=True)
    pilih = [(sorot is None or k == sorot) for k in d["Kecamatan"]]
    fig = go.Figure(go.Bar(
        x=d[kolom], y=d["Kecamatan"], orientation="h",
        marker=dict(color=[warna if p else "#D9E1E6" for p in pilih]),
        customdata=d["Status_Wilayah"],
        text=[_fmt(v) for v in d[kolom]], textposition="outside", cliponaxis=False, textfont=dict(size=11),
        hovertemplate="<b>%{y}</b> (%{customdata})<br>" + judul_x + ": %{x:.2f}<extra></extra>"))
    fig.update_xaxes(range=rentang or [0, max(1.0, float(d[kolom].max()) * 1.12)], title=judul_x,
                     showgrid=True, gridcolor="#EEF1F3")
    fig.update_yaxes(tickfont=dict(size=11), showgrid=False, dtick=1)
    return gaya_fig(fig, max(320, 24 * len(d) + 70), legenda=False)


def komposisi(df, sorot=None):
    """Batang bertumpuk: prioritas = separuh kekurangan sekolah + separuh hambatan."""
    d = df.sort_values("Prioritas", ascending=True)
    fig = go.Figure()
    fig.add_trace(go.Bar(y=d["Kecamatan"], x=(1 - d["Skor_Ketersediaan"]) / 2, orientation="h",
                         name="Kekurangan sekolah", marker_color=GREEN,
                         hovertemplate="<b>%{y}</b><br>Sumbangan kekurangan sekolah: %{x:.2f}<extra></extra>"))
    fig.add_trace(go.Bar(y=d["Kecamatan"], x=d["Skor_Hambatan"] / 2, orientation="h",
                         name="Hambatan geografis", marker_color=BLUE,
                         hovertemplate="<b>%{y}</b><br>Sumbangan hambatan: %{x:.2f}<extra></extra>"))
    fig.update_layout(barmode="stack")
    fig.update_xaxes(title="Skor prioritas (gabungan kedua sumbangan)", showgrid=True, gridcolor="#EEF1F3")
    fig.update_yaxes(tickfont=dict(size=11), dtick=1, showgrid=False)
    return gaya_fig(fig, max(320, 24 * len(d) + 80))


def indikator_wilayah(df, kolom_label):
    """Rata-rata beberapa indikator, daratan vs kepulauan, satu panel kecil per indikator."""
    from plotly.subplots import make_subplots
    kolom = list(kolom_label)
    fig = make_subplots(rows=1, cols=len(kolom), subplot_titles=[kolom_label[k] for k in kolom],
                        horizontal_spacing=0.07)
    for i, k in enumerate(kolom, start=1):
        for w in ["Daratan", "Kepulauan"]:
            v = float(df.loc[df["Status_Wilayah"] == w, k].mean())
            fig.add_trace(go.Bar(x=[w], y=[v], marker_color=STATUS_COLORS[w], name=w, showlegend=False,
                                 text=[f"{v:.1f}".replace(".", ",")], textposition="outside", cliponaxis=False,
                                 hovertemplate=f"{w}: %{{y:.2f}}<extra></extra>"), row=1, col=i)
        fig.update_yaxes(showgrid=False, showticklabels=False, rangemode="tozero", row=1, col=i)
    for a in fig.layout.annotations:
        a.font = dict(size=12, color=INK)
    fig.update_xaxes(showticklabels=True, tickfont=dict(size=12))
    gaya_fig(fig, 320, legenda=False)
    fig.update_layout(margin=dict(l=4, r=4, t=40, b=4))
    return fig


def bump_bobot(df, bobot=(30, 40, 50, 60, 70), top=8, pilih_w=50):
    """Peringkat tiap kecamatan saat bobot diubah; nama ditulis langsung di ujung garis (tanpa legenda)."""
    import pandas as pd
    ranks = {}
    for b in bobot:
        w = b / 100
        p = w * (1 - df["Skor_Ketersediaan"]) + (1 - w) * df["Skor_Hambatan"]
        ranks[b] = p.rank(ascending=False, method="min").astype(int).set_axis(df["Kecamatan"].values)
    r = pd.DataFrame(ranks)
    pilih = r[(r <= top).any(axis=1)].sort_values(bobot[len(bobot) // 2])
    palet = ["#C2552B", "#2A5D8F", "#1E8E6B", "#8E5BB5", "#D4A017", "#16A2B8", "#B5446E", "#6B7C3A",
             "#0E2F44", "#E07B39", "#7A8FA6", "#A0522D", "#3F8F3F", "#C0392B"]
    xs = [f"{b}% : {100 - b}%" for b in bobot]
    fig = go.Figure()
    idx = list(bobot).index(pilih_w) if pilih_w in bobot else None
    if idx is not None:
        fig.add_vrect(x0=idx - 0.32, x1=idx + 0.32, fillcolor="rgba(194,85,43,0.10)", line_width=0, layer="below")
    for i, (nama, baris) in enumerate(pilih.iterrows()):
        warna = palet[i % len(palet)]
        teks = [nama] + [""] * (len(bobot) - 2) + [nama]
        fig.add_trace(go.Scatter(
            x=xs, y=baris.values, mode="lines+markers+text", name=nama, text=teks,
            textposition=["middle left"] + ["top center"] * (len(bobot) - 2) + ["middle right"],
            textfont=dict(size=11, color=warna), line=dict(color=warna, width=3), marker=dict(size=9),
            cliponaxis=False,
            hovertemplate="<b>" + nama + "</b><br>Bobot %{x}<br>Peringkat %{y}<extra></extra>"))
    fig.update_yaxes(range=[float(pilih.values.max()) + 0.6, 0.4], title="Peringkat (1 = paling prioritas)",
                     dtick=1, gridcolor="#EEF1F3")
    fig.update_xaxes(title="Bobot kekurangan sekolah : hambatan geografis", showgrid=False)
    gaya_fig(fig, 460, legenda=False)
    fig.update_layout(margin=dict(l=4, r=4, t=10, b=4))
    return fig


def top_bobot(df, bobot, n=10):
    """Sepuluh teratas pada bobot terpilih; keterangan menunjukkan perubahan peringkat dibanding 50% : 50%."""
    def skor(b):
        w = b / 100
        return w * (1 - df["Skor_Ketersediaan"]) + (1 - w) * df["Skor_Hambatan"]
    d = df.assign(P=skor(bobot))
    d["R"] = d["P"].rank(ascending=False, method="min").astype(int)
    d["R50"] = skor(50).rank(ascending=False, method="min").astype(int)
    d = d.sort_values("P", ascending=False).head(n).iloc[::-1]
    def tanda(r, r0):
        return f"▲{r0 - r}" if r0 > r else f"▼{r - r0}" if r0 < r else "="
    teks = [f"{_fmt(p)}  {tanda(r, r0)}" for p, r, r0 in zip(d["P"], d["R"], d["R50"])]
    fig = go.Figure(go.Bar(
        x=d["P"], y=[f"{r}. {k}" for r, k in zip(d["R"], d["Kecamatan"])], orientation="h",
        marker_color=[("#C2552B" if r <= 3 else "#E9A27F") for r in d["R"]],
        text=teks, textposition="outside", cliponaxis=False, textfont=dict(size=11),
        hovertemplate="<b>%{y}</b><br>Skor: %{x:.2f}<extra></extra>"))
    fig.update_xaxes(range=[0, float(d["P"].max()) * 1.3], title=f"Skor prioritas pada bobot {bobot}% : {100 - bobot}%",
                     showgrid=True, gridcolor="#EEF1F3")
    fig.update_yaxes(showgrid=False, tickfont=dict(size=11.5))
    return gaya_fig(fig, 460, legenda=False)
