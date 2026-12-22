import os
import sys
import pandas as pd

FOLDER = os.path.dirname(os.path.abspath(__file__))
FOLDER_DATA = os.path.join(FOLDER, "dataset")
FOLDER_GRAFIK = os.path.join(FOLDER, "grafik")
KANDIDAT_FILE = ["risiko_kredit.xlsx"] 


def baca_data():
    """Baca Excel. Baris header/kosong dibuang otomatis (hanya baris angka yang diambil)."""
    path = None
    for nama in KANDIDAT_FILE:
        p = os.path.join(FOLDER_DATA, nama)
        if os.path.exists(p):
            path = p
            break
    if path is None:
        sys.exit(f"File data tidak ditemukan di folder dataset/. Cari: {KANDIDAT_FILE}")

    mentah = pd.read_excel(path, header=None).iloc[:, :3]
    mentah.columns = ["id", "gaji", "cicilan"]
    # Gaji & cicilan harus angka -> baris header/kosong otomatis terbuang.
    mentah["gaji"] = pd.to_numeric(mentah["gaji"], errors="coerce")
    mentah["cicilan"] = pd.to_numeric(mentah["cicilan"], errors="coerce")
    mentah = mentah.dropna(subset=["id", "gaji", "cicilan"])
    mentah["id"] = mentah["id"].astype(str).str.strip()
    return mentah.reset_index(drop=True)


def periksa_data(data):
    """Cek dasar: jumlah data, nilai kosong, ID dobel, nilai tidak masuk akal. Tampilkan statistik."""
    print("=== PEMERIKSAAN DATA ===")
    print(f"Jumlah data        : {len(data)}  (seharusnya 50)")
    print(f"Nilai kosong       : {int(data.isna().sum().sum())}")
    print(f"ID dobel           : {int(data['id'].duplicated().sum())}")
    print(f"Gaji <= 0          : {int((data['gaji'] <= 0).sum())}")
    print(f"Cicilan di luar 0-100% : {int(((data['cicilan'] < 0) | (data['cicilan'] > 100)).sum())}")
    print("\nStatistik ringkas:")
    print(data[["gaji", "cicilan"]].describe().round(2))
    print("\nKuartil (dasar penentuan batas MF):")
    print(data[["gaji", "cicilan"]].quantile([0.1, 0.25, 0.5, 0.75, 0.9]).round(2))


def buat_grafik_eda(data):
    """Histogram gaji, histogram cicilan, dan scatter gaji vs cicilan -> folder grafik/."""
    import matplotlib.pyplot as plt
    os.makedirs(FOLDER_GRAFIK, exist_ok=True)

    plt.figure(figsize=(6, 3.5))
    plt.hist(data["gaji"], bins=10, edgecolor="black")
    plt.title("Distribusi Gaji")
    plt.xlabel("Gaji (juta/bulan)")
    plt.ylabel("Jumlah pengaju")
    plt.tight_layout()
    plt.savefig(os.path.join(FOLDER_GRAFIK, "eda_gaji.png"), dpi=150)
    plt.close()

    plt.figure(figsize=(6, 3.5))
    plt.hist(data["cicilan"], bins=10, edgecolor="black")
    plt.title("Distribusi Persentase Cicilan")
    plt.xlabel("Cicilan terhadap gaji (%)")
    plt.ylabel("Jumlah pengaju")
    plt.tight_layout()
    plt.savefig(os.path.join(FOLDER_GRAFIK, "eda_cicilan.png"), dpi=150)
    plt.close()

    plt.figure(figsize=(6, 4))
    plt.scatter(data["gaji"], data["cicilan"])
    plt.title("Gaji vs Persentase Cicilan")
    plt.xlabel("Gaji (juta/bulan)")
    plt.ylabel("Cicilan (%)")
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(os.path.join(FOLDER_GRAFIK, "eda_scatter.png"), dpi=150)
    plt.close()
    print("Grafik EDA tersimpan di folder grafik/")


if __name__ == "__main__":
    d = baca_data()
    periksa_data(d)
    buat_grafik_eda(d)