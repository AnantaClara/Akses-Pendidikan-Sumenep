"""Peta choropleth interaktif (plotly + MapLibre) dengan peta dasar Esri."""
import math

import plotly.express as px

from .theme import FONT, INK

PETA_DASAR = {
    "Abu-abu terang": "https://server.arcgisonline.com/ArcGIS/rest/services/Canvas/World_Light_Gray_Base/MapServer/tile/{z}/{y}/{x}",
    "Jalan": "https://server.arcgisonline.com/ArcGIS/rest/services/World_Street_Map/MapServer/tile/{z}/{y}/{x}",
}


def saring_geo(geo, kunci_list):
    himpun = set(kunci_list)
    fitur = [f for f in geo["features"] if f["properties"]["Kec_Key"] in himpun]
    return {"type": "FeatureCollection", "features": fitur}


def _koordinat(c):
    if c and isinstance(c[0], (int, float)):
        yield c
    else:
        for x in c:
            yield from _koordinat(x)


def batas(geo):
    lon, lat = [], []
    for f in geo["features"]:
        for x, y in _koordinat(f["geometry"]["coordinates"]):
            lon.append(x)
            lat.append(y)
    return min(lon), min(lat), max(lon), max(lat)


def pusat_zoom(geo, lebar_px=900, tinggi_px=520):
    x0, y0, x1, y1 = batas(geo)
    span_x = max(x1 - x0, 0.05)
    span_y = max(y1 - y0, 0.05)
    z_x = math.log2(lebar_px * 360 / (512 * span_x))
    z_y = math.log2(tinggi_px * 360 / (512 * span_y))
    return {"lat": (y0 + y1) / 2, "lon": (x0 + x1) / 2}, max(min(z_x, z_y) - 0.25, 4)


def peta_choropleth(df, geo, kolom, label, skala=None, peta_warna=None,
                    tinggi=560, dasar="Abu-abu terang", sorot=None, rentang=None, nama=False):
    """skala = skala warna kontinu; peta_warna = {kategori: warna} untuk peta kategori."""
    geo_pakai = saring_geo(geo, df["Kec_Key"])
    pusat, zoom = pusat_zoom(geo_pakai, tinggi_px=tinggi)
    kategorik = peta_warna is not None

    argumen = dict(
        geojson=geo_pakai, locations="Kec_Key", featureidkey="properties.Kec_Key",
        color=kolom, hover_name="Kecamatan", hover_data={"Kec_Key": False, kolom: False},
        center=pusat, zoom=zoom, opacity=0.86, map_style="white-bg",
        labels={kolom: label}, height=tinggi,
    )
    if kategorik:
        argumen["color_discrete_map"] = peta_warna
        argumen["category_orders"] = {kolom: list(peta_warna.keys())}
    else:
        argumen["color_continuous_scale"] = skala
        argumen["range_color"] = rentang or (0, 1)

    fig = px.choropleth_map(df, **argumen)
    fig.update_traces(marker_line_width=0.8, marker_line_color="white")
    if not kategorik:
        fig.update_traces(hovertemplate="<b>%{hovertext}</b><br>" + label + ": %{z:.2f}<extra></extra>")
    if sorot:
        try:
            import plotly.graph_objects as go
            fig.add_trace(go.Choroplethmap(
                geojson=saring_geo(geo, [sorot]), locations=[sorot], featureidkey="properties.Kec_Key",
                z=[0], colorscale=[[0, "rgba(0,0,0,0)"], [1, "rgba(0,0,0,0)"]], showscale=False,
                marker=dict(line=dict(width=3.5, color="#0E2F44")), hoverinfo="skip", hovertemplate=None, showlegend=False))
        except AttributeError:
            pass
    if nama:
        try:
            import plotly.graph_objects as go
            lon, lat, teks = [], [], []
            for f in geo_pakai["features"]:
                x0, y0, x1, y1 = batas({"features": [f]})
                lon.append((x0 + x1) / 2)
                lat.append((y0 + y1) / 2)
                teks.append(f["properties"].get("NAME_3") or f["properties"]["Kec_Key"].title())
            fig.add_trace(go.Scattermap(lon=lon, lat=lat, mode="text", text=teks, textfont=dict(size=10, color="#14212B"),
                                        hoverinfo="skip", showlegend=False))
        except AttributeError:
            pass
    fig.update_layout(
        margin=dict(l=0, r=0, t=0, b=0),
        font=dict(family=FONT, color=INK),
        hoverlabel=dict(font_family=FONT, font_size=13),
        map_layers=[{
            "below": "traces", "sourcetype": "raster",
            "sourceattribution": "Esri", "source": [PETA_DASAR.get(dasar, PETA_DASAR["Jalan"])],
        }],
        legend=dict(orientation="h", yanchor="bottom", y=0.01, x=0.01,
                    bgcolor="rgba(255,255,255,0.9)", title=None, font=dict(size=12)),
    )
    if not kategorik:
        fig.update_layout(coloraxis_colorbar=dict(title=dict(text=label, font=dict(size=12)),
                                                   thickness=11, len=0.5, x=0.99, xanchor="right",
                                                   y=0.5, outlinewidth=0))
    return fig
