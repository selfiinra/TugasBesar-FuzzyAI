SISTEM FUZZY - RISIKO KREDIT BANK
Tugas Besar Kecerdasan Buatan - Reasoning: Fuzzy Systems

Anggota:
1. Hana Nayla Syakura       -   108102500005
2. Arina Rizka Fauziyah     -   108102500049
3. Selfi Nur Asyikin        -   108102530010
Kelompok: 4

1. DESKRIPSI
Program memilih 10 dari 50 pengaju pinjaman dengan skor risiko kredit terkecil
Input: gaji (juta rupiah/bulan) dan persentase cicilan terhadap gaji
Metode: fuzzy Mamdani

2. FUNGSI FILE
- main.py => menjalankan seluruh program
- data_input.py => membaca dan memeriksa data
- fuzzification.py => mengubah input menjadi derajat keanggotaan
- inference.py => menjalankan aturan IF-THEN
- defuzzification.py => menghitung skor risiko akhir
- ranking.py => mengurutkan data dan mengambil 10 pengaju terbaik yang cocok
- requirements.txt => daftar library
- dataset/ => berisi risiko_kredit.xlsx
- grafik/ => berisi grafik
- output/ => berisi peringkat.xlsx

3. CARA INSTAL
Yang dibutuhkan: python 3
a. Buka folder program (folder yang berisi main.py)
b. Buka terminal di folder tersebut
c. Ketik perintah berikut
        pip install -r requirements.txt

   perintah ini memasang library yang dipakai program dan cukup dilakukan satu kali

4. CARA MENJALANKAN
a. Di terminal yang sama, ketik perintah berikut
        python main.py

b. Program akan menampilkan hasil peringkat di terminal
c. Setelah itu akan muncul jendela grafik 10 pengaju terbaik. Tutup jendela tersebut agar program selesai

5. HASIL
- Peringkat seluruh pengaju dan 10 terbaik ditampilkan di terminal
- File hasil dan grafik disimpan di folder output/ dan grafik/ yang berada satu tingkat DI ATAS folder program
  Lokasi lengkapnya ditampilkan di terminal setelah program selesai
- Salinan hasil juga tersedia di output/peringkat.xlsx
