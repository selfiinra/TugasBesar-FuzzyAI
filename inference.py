# Inferensi fuzzy (metode Mamdani)

# 1. RULE BASE (basis aturan)
# setiap aturan: (nilai_gaji, nilai_cicilan, nilai_risiko)
# artinya: IF gaji = nilai_gaji AND cicilan = nilai_cicilan THEN risiko = nilai_risiko
#
# logika penyusunan:
# - makin kecil gaji dan makin berat cicilan -> makin sulit membayar -> risiko naik
# - makin besar gaji dan makin ringan cicilan -> makin aman -> risiko turun

RULE_BASE = [
    ("rendah", "ringan", "sedang"),
    ("rendah", "sedang", "tinggi"),
    ("rendah", "berat",  "sangat_tinggi"),

    ("sedang", "ringan", "rendah"),
    ("sedang", "sedang", "sedang"),
    ("sedang", "berat",  "tinggi"),

    ("tinggi", "ringan", "sangat_rendah"),
    ("tinggi", "sedang", "rendah"),
    ("tinggi", "berat",  "sedang"),
]

NILAI_GAJI = ["rendah", "sedang", "tinggi"]
NILAI_CICILAN = ["ringan", "sedang", "berat"]
NILAI_RISIKO = ["sangat_rendah", "rendah", "sedang", "tinggi", "sangat_tinggi"]


# 2. FUNGSI INFERENSI
def operator_and(derajat_pertama, derajat_kedua):
    return min(derajat_pertama, derajat_kedua)

def hitung_kekuatan_tiap_aturan(derajat_gaji, derajat_cicilan):
    hasil_tiap_aturan = []
    for nilai_gaji, nilai_cicilan, nilai_risiko in RULE_BASE:
        kekuatan = operator_and(derajat_gaji[nilai_gaji], derajat_cicilan[nilai_cicilan])
        hasil_tiap_aturan.append((nilai_gaji, nilai_cicilan, nilai_risiko, kekuatan))

    return hasil_tiap_aturan

def inferensi(derajat_gaji, derajat_cicilan):
    kekuatan_risiko = {nilai_risiko: 0.0 for nilai_risiko in NILAI_RISIKO}
    for _, _, nilai_risiko, kekuatan in hitung_kekuatan_tiap_aturan(derajat_gaji, derajat_cicilan):
        kekuatan_risiko[nilai_risiko] = max(kekuatan_risiko[nilai_risiko], kekuatan)

    return kekuatan_risiko


# 3. PEMERIKSAAN & PENGUJIAN
def periksa_kelengkapan_aturan():
    kombinasi_yang_ada = [(gaji, cicilan) for gaji, cicilan, _ in RULE_BASE]
    kombinasi_seharusnya = [(gaji, cicilan) for gaji in NILAI_GAJI for cicilan in NILAI_CICILAN]

    hilang = [k for k in kombinasi_seharusnya if k not in kombinasi_yang_ada]
    ganda = {k for k in kombinasi_yang_ada if kombinasi_yang_ada.count(k) > 1}
    risiko_tidak_dikenal = [r for _, _, r in RULE_BASE if r not in NILAI_RISIKO]

    print("=== PEMERIKSAAN KELENGKAPAN RULE BASE ===")
    print(f"Jumlah aturan           : {len(RULE_BASE)} (seharusnya {len(kombinasi_seharusnya)})")
    print(f"Kombinasi yang hilang   : {hilang if hilang else 'tidak ada'}")
    print(f"Kombinasi ganda         : {sorted(ganda) if ganda else 'tidak ada'}")
    print(f"Nilai risiko tak dikenal: {risiko_tidak_dikenal if risiko_tidak_dikenal else 'tidak ada'}")
    lengkap = not hilang and not ganda and not risiko_tidak_dikenal
    print("Hasil                   :", "LENGKAP" if lengkap else "ADA MASALAH")

    return lengkap


def uji_inferensi(data, jumlah=5):
    from fuzzification import fuzzification

    print("\n=== PENGUJIAN INFERENSI ===")
    for _, baris in data.head(jumlah).iterrows():
        derajat_gaji, derajat_cicilan = fuzzification(baris["gaji"], baris["cicilan"])
        print(f"\nID {baris['id']}: gaji={baris['gaji']}, cicilan={baris['cicilan']}")

                # Hanya tampilkan aturan yang aktif (kekuatan > 0)
        for nilai_gaji, nilai_cicilan, nilai_risiko, kekuatan in hitung_kekuatan_tiap_aturan(
            derajat_gaji, derajat_cicilan):
            if kekuatan > 0:
                teks_aturan = (
                    f"IF gaji={nilai_gaji} AND cicilan={nilai_cicilan} "
                    f"THEN risiko={nilai_risiko}"
                )
                print("   " + teks_aturan + f"  -> kekuatan {kekuatan:.3f}")

        hasil = inferensi(derajat_gaji, derajat_cicilan)
        print("   " + "Hasil agregasi (MAX): " + str({k: round(v, 3) for k, v in hasil.items() if v > 0}))


if __name__ == "__main__":
    from data_input import baca_data

    periksa_kelengkapan_aturan()
    uji_inferensi(baca_data())