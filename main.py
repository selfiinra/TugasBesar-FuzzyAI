from data_input import baca_data
from ranking import buat_peringkat, simpan_peringkat, grafik_top_10

def main():
    print("=" * 50)
    print("   SISTEM FUZZY LOGIC RISIKO KREDIT BANK")
    print("=" * 50)

    # 1. Membaca dataset
    print("\n[1] Membaca dataset calon debitur...")
    data = baca_data()
    print(f"Jumlah data calon debitur: {len(data)}")

    # 2. Menghitung skor dan membuat ranking
    print("\n[2] Menghitung skor risiko dan membuat ranking...")
    semua_data, top_10 = buat_peringkat(data)
    print("Perhitungan risiko berhasil!")

    # 3. Menampilkan hasil Top 10
    print("\n[3] TOP 10 CALON DEBITUR DENGAN RISIKO TERENDAH")
    print(top_10.to_string(index=False))

    # 4. Menyimpan hasil ke Excel
    print("\n[4] Menyimpan hasil ranking...")
    simpan_peringkat(top_10)

    # 5. Membuat grafik Top 10
    print("\n[5] Membuat grafik Top 10...")
    grafik_top_10(top_10)
    print("\n" + "=" * 50)
    print("   PROGRAM SELESAI DIJALANKAN")
    print("=" * 50)

if __name__ == "__main__":
    main()
