"""Teks dan tabel statis: definisi skor dalam bahasa sehari-hari, serta hasil uji dari notebook."""
import pandas as pd

DEFINISI = {
    "Prioritas": "<b>Skor prioritas (0–1)</b> menggabungkan dua hal: sekolah yang terbatas dan wilayah yang sulit "
                 "dijangkau. <b>Makin tinggi, makin perlu didahulukan.</b>",
    "Ketersediaan": "<b>Skor ketersediaan (0–1)</b> menunjukkan seberapa lengkap sekolah dan guru dibanding jumlah "
                    "penduduk, jumlah desa, dan luas wilayah. <b>Makin tinggi, makin baik.</b>",
    "Hambatan": "<b>Skor hambatan (0–1)</b> menunjukkan seberapa sulit wilayah dijangkau, dilihat dari banyaknya "
                "pulau, jarak ke pusat kabupaten, dan luas wilayah. <b>Makin tinggi, makin sulit.</b>",
    "Kelompok": "<b>Kelompok wilayah</b> menandai kecamatan yang bersama tetangga terdekatnya sama-sama "
                "berprioritas tinggi (merah) atau sama-sama rendah (biru). Kecamatan lain tidak menunjukkan pola "
                "yang cukup jelas (abu-abu).",
}

HINT_KETERSEDIAAN = {
    "Tinggi": "Sekolah dan guru tergolong lengkap.",
    "Sedang": "Sekolah dan guru tergolong cukup.",
    "Rendah": "Sekolah dan guru tergolong terbatas.",
}
HINT_HAMBATAN = {
    "Rendah": "Relatif mudah dijangkau.",
    "Sedang": "Cukup sulit dijangkau.",
    "Tinggi": "Sangat sulit dijangkau.",
}
HINT_PRIORITAS = {
    "Tinggi": "Termasuk sepertiga kecamatan yang paling perlu didahulukan.",
    "Sedang": "Perlu perhatian, tetapi bukan yang paling mendesak.",
    "Rendah": "Relatif baik dibanding kecamatan lain.",
}
KALIMAT_KELOMPOK = {
    "Kelompok prioritas tinggi": "Bersama kecamatan tetangganya, wilayah ini membentuk kelompok yang sama-sama "
                                 "berprioritas tinggi.",
    "Kelompok prioritas rendah": "Bersama kecamatan tetangganya, wilayah ini membentuk kelompok yang sama-sama "
                                 "berprioritas rendah.",
    "Tanpa pola khusus": "Tidak termasuk kelompok khusus: kondisinya tidak seragam dengan tetangga terdekat.",
}

# Hasil perhitungan notebook (bobot spasial: 4 kecamatan terdekat, 999 permutasi)
POLA = [
    ("Ketersediaan sekolah", 0.256, "Sedang", "Kecamatan dengan sekolah lengkap cenderung berdekatan."),
    ("Hambatan geografis", 0.408, "Kuat", "Wilayah yang sulit dijangkau berkumpul di satu kawasan."),
    ("Prioritas intervensi", 0.434, "Kuat", "Kebutuhan bantuan terpusat di kawasan tertentu, bukan tersebar acak."),
]

GLOSARIUM = pd.DataFrame({
    "Istilah": ["Moran's I", "Geary's C", "LISA", "Getis-Ord Gi*", "Tetangga (k = 4)"],
    "Artinya": [
        "Angka yang mengukur seberapa kuat kecamatan bertetangga memiliki nilai serupa. Makin besar (maks. 1), makin kuat.",
        "Pembanding Moran's I. Nilai di bawah 1 berarti kecamatan serupa cenderung berdekatan.",
        "Memeriksa tiap kecamatan: apakah ia dan tetangganya sama-sama tinggi atau sama-sama rendah.",
        "Pemeriksaan kedua dengan cara berbeda. Hasilnya menunjuk kecamatan yang sama dengan LISA.",
        "Tiap kecamatan dibandingkan dengan 4 kecamatan terdekat, sehingga kepulauan tetap punya tetangga.",
    ],
})
POLA_TEKNIS = pd.DataFrame({
    "Variabel": ["Ketersediaan", "Hambatan", "Prioritas", "Prioritas (Geary's C)"],
    "Nilai": [0.256, 0.408, 0.434, 0.414],
    "p-value": [0.012, 0.001, 0.001, 0.001],
})
KETAHANAN = pd.DataFrame({
    "Jumlah tetangga": [3, 4, 5],
    "Moran's I": [0.502, 0.434, 0.388],
    "Kecamatan berkelompok (LISA)": [
        "Arjasa, Ganding, Guluk Guluk, Kangayan, Lenteng, Pragaan, Sapeken",
        "Arjasa, Ganding, Guluk Guluk, Kangayan, Pragaan, Sapeken",
        "Arjasa, Bluto, Ganding, Guluk Guluk, Kangayan, Pasongsongan, Pragaan, Sapeken, Saronggi",
    ],
})
KLASTER_INDIKATOR = pd.DataFrame({
    "Indikator": ["Ketersediaan", "Ketersediaan", "Ketersediaan", "Hambatan", "Hambatan"],
    "Pola": ["Sama-sama tinggi", "Sama-sama rendah", "Menonjol di tengah tetangga rendah",
             "Sama-sama tinggi", "Sama-sama rendah"],
    "Kecamatan": [
        "Ganding, Guluk Guluk, Pragaan",
        "Batang Batang, Batuputih",
        "Masalembu, Raas",
        "Arjasa, Kangayan, Sapeken",
        "Batuan, Bluto, Gapura, Kalianget, Kota Sumenep, Saronggi",
    ],
})
REGRESI = pd.DataFrame({
    "": ["Pengaruh jumlah pulau (p)", "Pengaruh jarak ke ibu kota (p)", "Variasi yang dijelaskan",
         "Keterkaitan antar-tetangga (lambda, p)"],
    "Model biasa (OLS)": ["0,0016 (0,647)", "0,0021 (0,442)", "4,6%", "tidak dihitung"],
    "Model spasial (SEM)": ["0,0043 (0,214)", "0,0030 (0,135)", "4,4%", "0,598 (< 0,001)"],
})
