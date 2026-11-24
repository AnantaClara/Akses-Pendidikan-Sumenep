"""Fungsi bantu: format angka gaya Indonesia dan uji statistik sederhana."""
import numpy as np


def fmt(x, n=3):
    """Angka dengan koma desimal (0,345)."""
    try:
        return f"{float(x):.{n}f}".replace(".", ",")
    except (TypeError, ValueError):
        return "-"


def fmt_p(p):
    """p-value: '< 0,001' atau 3 desimal."""
    try:
        p = float(p)
    except (TypeError, ValueError):
        return "-"
    if np.isnan(p):
        return "-"
    return "< 0,001" if p < 0.001 else fmt(p, 3)


def bandingkan(df, kolom):
    """Bandingkan Daratan vs Kepulauan (Mann-Whitney, dua arah)."""
    a = df.loc[df["Status_Wilayah"] == "Daratan", kolom]
    b = df.loc[df["Status_Wilayah"] == "Kepulauan", kolom]
    try:
        from scipy.stats import mannwhitneyu
        p = mannwhitneyu(a, b, alternative="two-sided").pvalue
    except Exception:
        p = np.nan
    return {
        "med_daratan": a.median(), "med_kepulauan": b.median(),
        "mean_daratan": a.mean(), "mean_kepulauan": b.mean(), "p": p,
    }
