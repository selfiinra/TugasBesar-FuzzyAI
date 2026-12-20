import os

FOLDER = os.path.dirname(os.path.abspath(__file__))
FOLDER_GRAFIK = os.path.join(FOLDER, "grafik")

# Fungsi keanggotaan trapesium (a, b, c, d). Segitiga: b == c.
# Bahu kiri : a == b  (bernilai 1 dari awal sampai c)
# Bahu kanan: c == d  (bernilai 1 dari b sampai seterusnya)
MF_GAJI = {
    "rendah": (0, 0, 4, 9),
    "sedang": (4, 10, 10, 16),
    "tinggi": (11, 17, 30, 30),
}
MF_CICILAN = {
    "ringan": (0, 0, 15, 30),
    "sedang": (20, 35, 35, 50),
    "berat": (40, 52, 70, 70),
}


def trapesium(x, a, b, c, d):
    """Derajat keanggotaan x pada himpunan trapesium (a, b, c, d)."""
    if x < b:                              # sisi naik
        if a == b:                         # bahu kiri
            return 1.0
        return max(0.0, (x - a) / (b - a))
    if x <= c:                             # puncak
        return 1.0
    if c == d:                             # bahu kanan
        return 1.0
    return max(0.0, (d - x) / (d - c))     # sisi turun


def fuzzification(gaji, cicilan):
    """Ubah nilai tegas (gaji, cicilan) menjadi derajat keanggotaan tiap nilai linguistik."""
    gaji, cicilan = float(gaji), float(cicilan)  
    mu_gaji = {nama: trapesium(gaji, *p) for nama, p in MF_GAJI.items()}
    mu_cicilan = {nama: trapesium(cicilan, *p) for nama, p in MF_CICILAN.items()}
    return mu_gaji, mu_cicilan


def uji_fuzzification(data, jumlah=5):
    """Tampilkan hasil fuzzification untuk beberapa data pertama (untuk pengujian & laporan)."""
    print("=== PENGUJIAN FUZZIFICATION ===")
    for _, r in data.head(jumlah).iterrows():
        mu_g, mu_c = fuzzification(r["gaji"], r["cicilan"])
        print(f"ID {r['id']}: gaji={r['gaji']}, cicilan={r['cicilan']}")
        print("   gaji    :", {k: round(v, 3) for k, v in mu_g.items()})
        print("   cicilan :", {k: round(v, 3) for k, v in mu_c.items()})


def _gambar(mf, batas, judul, xlabel, nama_file):
    import matplotlib.pyplot as plt
    os.makedirs(FOLDER_GRAFIK, exist_ok=True)
    n = 500
    xs = [batas[0] + i * (batas[1] - batas[0]) / n for i in range(n + 1)]
    plt.figure(figsize=(7, 3.5))
    for nama, p in mf.items():
        plt.plot(xs, [trapesium(x, *p) for x in xs], label=nama, linewidth=2)
    plt.title(judul)
    plt.xlabel(xlabel)
    plt.ylabel("Derajat keanggotaan")
    plt.ylim(-0.05, 1.1)
    plt.grid(alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(os.path.join(FOLDER_GRAFIK, nama_file), dpi=150)
    plt.close()


def buat_grafik_membership_input():
    _gambar(MF_GAJI, (0, 26), "MF Input: Gaji", "Gaji (juta/bulan)", "mf_gaji.png")
    _gambar(MF_CICILAN, (0, 65), "MF Input: Persentase Cicilan",
            "Cicilan terhadap gaji (%)", "mf_cicilan.png")
    print("Grafik membership input tersimpan di folder grafik/")


if __name__ == "__main__":
    from data_input import baca_data
    uji_fuzzification(baca_data())
    buat_grafik_membership_input()