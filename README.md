# Pertemuan 9: Kecerdasan Buatan - Penyelesaian Knapsack Problem Menggunakan Algoritma Genetika (Genetic Algorithm)

Repositori ini dibuat untuk memenuhi tugas praktikum mata kuliah Kecerdasan Buatan (Semester 4). Fokus pada Pertemuan 9 ini adalah mengimplementasikan **Algoritma Genetika** untuk mencari kombinasi barang paling optimal dalam masalah *0/1 Knapsack*.

---

## 📝 Deskripsi Tugas & Studi Kasus
**Knapsack Problem** adalah persoalan di mana kita harus memilih barang-barang yang akan dimasukkan ke dalam wadah (ransel) dengan kapasitas berat terbatas, sedemikian rupa sehingga menghasilkan total keuntungan (*value*) yang maksimal tanpa melebihi batas kapasitas maksimal tersebut.

Pada praktikum ini, permasalahan tersebut diselesaikan menggunakan pendekatan **Algoritma Genetika** melalui tahapan-tahan evolusi berikut:
1. **Inisialisasi Populasi:** Membentuk sekumpulan solusi acak (kromosom) dalam bentuk biner (0 = barang ditinggalkan, 1 = barang dibawa).
2. **Evaluasi Fitness:** Menghitung nilai fungsi kesesuaian berdasarkan total *value* barang. Jika total berat melebihi kapasitas knapsack, kromosom akan dikenakan penalti (*fitness* = 0 atau dikurangi drastis).
3. **Seleksi Orang Tua (Selection):** Memilih kromosom terbaik menggunakan metode seperti *Roulette Wheel Selection* atau *Tournament Selection*.
4. **Pindah Silang (Crossover):** Mengombinasikan gen dari dua orang tua untuk melahirkan individu/solusi baru yang berpotensi lebih baik.
5. **Mutasi (Mutation):** Mengubah nilai gen secara acak (0 menjadi 1 atau sebaliknya) berdasarkan nilai *mutation rate* yang kecil untuk mencegah stagnasi (lokal optimum).
6. **Pergantian Generasi (Elitisme/Replacement):** Memilih individu terbaik untuk bertahan ke generasi berikutnya hingga mencapai batas *epoch* atau generasi maksimal.

---

## 📁 Struktur Direktori
Pastikan struktur folder di komputer lokal Anda disusun sebagai berikut:

```text
📁 Pertemuan 9
    📄 algen_knapsack.py       # Script Python utama implementasi Algoritma Genetika
    📄 README.md               # Dokumentasi petunjuk praktikum
