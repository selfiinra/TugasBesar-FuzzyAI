import os
import pandas as pd

from data_input import baca_data
from fuzzification import fuzzification
from inference import inferensi
from defuzzification import defuzzifikasi

# 1. MENGHITUNG SKOR RISIKO SELURUH CALON DEBITUR
def hitung_skor_risiko(data):
    hasil = data.copy()
    daftar_skor = []

    for _, baris in hasil.iterrows():

        # Mengambil data gaji dan cicilan
        gaji = baris["gaji"]
        cicilan = baris["cicilan"]

        # Fuzzifikasi
        derajat_gaji, derajat_cicilan = fuzzification(
            gaji, cicilan
        )

        # Inferensi
        hasil_inferensi = inferensi(
            derajat_gaji, derajat_cicilan
        )

        # Defuzzifikasi
        skor = defuzzifikasi(hasil_inferensi)
        daftar_skor.append(skor)

    hasil["skor_risiko"] = daftar_skor
    return hasil

# 2. MENGURUTKAN DAN MENGAMBIL 10 RISIKO TERENDAH
def buat_peringkat(data, jumlah=10):
    hasil = hitung_skor_risiko(data)

    # Membulatkan skor untuk menentukan kesamaan nilai
    hasil["skor_urut"] = hasil["skor_risiko"].round(6)

    # Mengurutkan berdasarkan ketentuan tugas
    hasil = hasil.sort_values(
        by=["skor_urut", "cicilan", "gaji"],
        ascending=[True, True, False]
    ).reset_index(drop=True)

    # Menghapus kolom bantu
    hasil = hasil.drop(columns=["skor_urut"])

    # Memberikan nomor peringkat
    hasil.insert(0, "peringkat", range(1, len(hasil) + 1))
    top_10 = hasil.head(jumlah)
    return hasil, top_10

# 3. MENYIMPAN HASIL KE EXCEL
def simpan_peringkat(top_10):
    folder_output = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "output"
    )

    os.makedirs(folder_output, exist_ok=True)

    lokasi_file = os.path.join(
        folder_output,
        "peringkat.xlsx"
    )

    top_10_excel = top_10.rename(columns={
        "peringkat": "Peringkat",
        "id": "ID",
        "gaji": "Gaji (Juta Rupiah/Bulan)",
        "cicilan": "Persentase Cicilan (%)",
        "skor_risiko": "Skor Risiko"
    })

    top_10_excel.to_excel(
    lokasi_file,
    index=False
    )
    print(f"\nFile berhasil disimpan: {lokasi_file}")
    
# 4. MEMBUAT GRAFIK TOP 10 RISIKO KREDIT
def grafik_top_10(top_10):

    import matplotlib.pyplot as plt
    from pathlib import Path

    plt.figure(figsize=(10, 6))

    plt.bar(
        top_10["id"].astype(str),
        top_10["skor_risiko"]
    )

    plt.title("Top 10 Calon Debitur dengan Risiko Kredit Terendah")
    plt.xlabel("ID Calon Debitur")
    plt.ylabel("Skor Risiko")
    plt.ylim(0, 100)

    plt.grid(axis="y", linestyle="--", alpha=0.5)

    # Menampilkan nilai skor di atas batang
    for i, skor in enumerate(top_10["skor_risiko"]):
        plt.text(
            i,
            skor + 1,
            f"{skor:.2f}",
            ha="center",
            fontsize=8
        )

    plt.tight_layout()

    # Menyimpan grafik
    folder_proyek = Path(__file__).resolve().parent.parent
    folder_grafik = folder_proyek / "grafik"
    folder_grafik.mkdir(exist_ok=True)

    lokasi_gambar = folder_grafik / "grafik_top_10.png"

    plt.savefig(lokasi_gambar, dpi=300)
    plt.show()

    print(f"Grafik berhasil disimpan: {lokasi_gambar}")

# 5. MENJALANKAN PROSES RANKING
if __name__ == "__main__":
    print("=== PROSES RANKING RISIKO KREDIT ===")

    # Membaca dataset
    data = baca_data()

    # Menghitung dan mengurutkan risiko
    semua_data, top_10 = buat_peringkat(data)

    # Menampilkan 10 calon debitur terbaik
    print("\n=== TOP 10 CALON DEBITUR DENGAN RISIKO TERENDAH ===")
    print(top_10.to_string(index=False))

    # Menyimpan hasil ke Excel
    simpan_peringkat(top_10)
    grafik_top_10(top_10)
    print("\nProses ranking selesai!")
