import numpy as np
import matplotlib.pyplot as plt

# 1. RENTANG OUTPUT RISIKO
RENTANG_RISIKO = np.linspace(0, 100, 1001)

# 2. FUNGSI KEANGGOTAAN SEGITIGA
def segitiga(x, a, b, c):
    if x <= a or x >= c:
        return 0.0
    elif x == b:
        return 1.0
    elif x < b:
        return (x - a) / (b - a)
    else:
        return (c - x) / (c - b)

# 3. FUNGSI KEANGGOTAAN TRAPESIUM
def trapesium(x, a, b, c, d):
    if x < a or x > d:
        return 0.0
    elif a <= x <= b:
        if a == b:
            return 1.0
        return (x - a) / (b - a)
    elif b < x <= c:
        return 1.0
    elif c < x <= d:
        if c == d:
            return 1.0
        return (d - x) / (d - c)
    return 0.0

# 4. FUNGSI KEANGGOTAAN OUTPUT RISIKO
def keanggotaan_risiko(x):
    return {
        "sangat_rendah": trapesium(x, 0, 0, 10, 30),
        "rendah": segitiga(x, 10, 30, 50),
        "sedang": segitiga(x, 30, 50, 70),
        "tinggi": segitiga(x, 50, 70, 90),
        "sangat_tinggi": trapesium(x, 70, 90, 100, 100)
    }

# 5. FUNGSI DEFUZZIFIKASI METODE CENTROID
def defuzzifikasi(hasil_inferensi):
    hasil_agregasi = np.zeros(len(RENTANG_RISIKO))
    for kategori, kekuatan in hasil_inferensi.items():
        if kategori not in keanggotaan_risiko(50):
            raise ValueError(f"Kategori risiko tidak dikenal: {kategori}")
        if not 0 <= kekuatan <= 1:
            raise ValueError("Kekuatan aturan harus berada pada 0 sampai 1.")
        derajat_keanggotaan = np.array([
            keanggotaan_risiko(x)[kategori]
            for x in RENTANG_RISIKO
        ])
        # Pemotongan fungsi keanggotaan (clipping)
        hasil_clipping = np.minimum(kekuatan, derajat_keanggotaan)
        # Agregasi menggunakan operator MAX
        hasil_agregasi = np.maximum(
            hasil_agregasi,
            hasil_clipping
        )

    # Menghitung centroid
    penyebut = np.sum(hasil_agregasi)
    if penyebut == 0:
        raise ValueError("Tidak ada aturan fuzzy yang aktif.")

    pembilang = np.sum(RENTANG_RISIKO * hasil_agregasi)
    skor_risiko = pembilang / penyebut
    return float(skor_risiko)


# 6. MEMBUAT GRAFIK FUNGSI KEANGGOTAAN OUTPUT RISIKO
def grafik_output_risiko():
    kategori = [
        "sangat_rendah",
        "rendah",
        "sedang",
        "tinggi",
        "sangat_tinggi"
    ]

    plt.figure(figsize=(10, 6))
    for nama in kategori:
        nilai_keanggotaan = [
            keanggotaan_risiko(x)[nama]
            for x in RENTANG_RISIKO
        ]

        plt.plot(
            RENTANG_RISIKO,
            nilai_keanggotaan,
            label=nama.replace("_", " ").title(),
            linewidth=2
        )

    plt.title("Fungsi Keanggotaan Output Risiko Kredit")
    plt.xlabel("Skor Risiko")
    plt.ylabel("Derajat Keanggotaan")
    plt.xlim(0, 100)
    plt.ylim(0, 1.1)

    plt.xticks(range(0, 101, 10))
    plt.yticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])

    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()

    # Menyimpan grafik ke folder output
    from pathlib import Path

    folder_proyek = Path(__file__).resolve().parent.parent
    folder_grafik = folder_proyek / "grafik"
    folder_grafik.mkdir(exist_ok=True)
    lokasi_gambar = folder_grafik / "grafik_output_risiko.png"

    plt.savefig(lokasi_gambar, dpi=300)
    plt.show()

    print(f"Grafik berhasil disimpan: {lokasi_gambar}")

if __name__ == "__main__":

    hasil_contoh = {
        "sangat_rendah": 0.2,
        "rendah": 0.5,
        "sedang": 0.8,
        "tinggi": 0.3,
        "sangat_tinggi": 0.0
    }

    skor = defuzzifikasi(hasil_contoh)

    print("=== PENGUJIAN DEFUZZIFIKASI ===")
    print("Hasil inferensi:", hasil_contoh)
    print(f"Skor risiko: {skor:.2f}")
    grafik_output_risiko()