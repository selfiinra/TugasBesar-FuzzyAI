# Program utama Sistem Fuzzy Risiko Kredit Bank

def main():
    # try menangkap error
    try: 
        from data_input import baca_data, periksa_data
        from ranking import buat_peringkat, simpan_peringkat, grafik_top_10
    
        print("=" * 50)
        print("   SISTEM FUZZY LOGIC RISIKO KREDIT BANK")
        print("=" * 50)

        # 1. Membaca dataset
        print("\n[1] Membaca dataset calon debitur...")
        data = baca_data()
        print(f"Jumlah data calon debitur: {len(data)}")
        periksa_data(data)  # cek data kosong, ID dobel, dll

        # 2. Menghitung skor dan membuat ranking
        print("\n[2] Menghitung skor risiko dan membuat ranking...")
        semua_data, top_10 = buat_peringkat(data)
        print("Perhitungan risiko berhasil!")

        # 3. Menampilkan seluruh hasil ranking untuk pengecekan
        print("\n[3] SELURUH HASIL PERINGKAT")
        print(semua_data[ ["peringkat", "id", "gaji", "cicilan", "skor_risiko"]
        ].to_string(index=False))

        # 4. Menampilkan hasil Top 10
        print("\n[3] TOP 10 CALON DEBITUR DENGAN RISIKO TERENDAH")
        print(top_10.to_string(index=False))

        # 5. Menyimpan hasil ke Excel
        print("\n[4] Menyimpan hasil ranking...")
        simpan_peringkat(top_10)

        # 6. Membuat grafik Top 10
        print("\n[5] Membuat grafik Top 10...")
        grafik_top_10(top_10)
        print("\n" + "=" * 50)
        print("   PROGRAM SELESAI DIJALANKAN")
        print("=" * 50)

    # pesan error (error handling)
    except ImportError as error:
        print(f"\n[ERROR] Ada library yang belum terinstal: {error}")
        print("Jalankan: pip install -r requirements.txt!")
    except PermissionError:
        print("\n[ERROR] File output tidak bisa disimpan.")
        print("Tutup dulu peringkat.xlsx di Excel, lalu jalankan lagi!")
    except ValueError as error:
        print(f"\n[ERROR] Data atau perhitungan tidak valid: {error}")


if __name__ == "__main__":
    main()
