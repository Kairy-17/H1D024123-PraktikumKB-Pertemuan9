import random
import matplotlib.pyplot as plt
import numpy as np

# 1. Inisialisasi Data Barang (Nama, Nilai/Harga, Bobot)
# Format: (Nama, Nilai, Bobot)
barang = [
    ("Barang1", 20, 10),
    ("Barang2", 40, 20),
    ("Barang3", 50, 30),
    ("Barang4", 30, 15),
    ("Barang5", 60, 25),
    ("Barang6", 80, 10),
    ("Barang7", 10, 5),
    ("Barang8", 70, 30),
]

kapasitas_tas = 50  
ukuran_populasi = 50
probabilitas_crossover = 0.8
probabilitas_mutasi = 0.1
jumlah_generasi = 100

# 2. Fungsi untuk Menghitung Nilai Fitness
def hitung_fitness(individu, daftar_barang, max_bobot):
    total_nilai = 0
    total_bobot = 0
    for i in range(len(individu)):
        if individu[i] == 1:
            total_nilai += daftar_barang[i][1]
            total_bobot += daftar_barang[i][2]
    
    # Jika total bobot melebihi kapasitas tas, nilai fitness dianggap 0 (pinalti)
    if total_bobot > max_bobot:
        return 0
    return total_nilai

# 3. Fungsi Pembuatan Populasi Awal secara Acak (Kromosom Biner)
def buat_populasi(ukuran, jumlah_gen):
    return [[random.randint(0, 1) for _ in range(jumlah_gen)] for _ in range(ukuran)]

# 4. Fungsi Seleksi Orang Tua (Menggunakan Metode Roulette Wheel Selection)
def seleksi_roulette(populasi, nilai_fitness):
    total_fitness = sum(nilai_fitness)
    if total_fitness == 0:
        return random.choice(populasi)
    
    titik_panah = random.uniform(0, total_fitness)
    kumulatif = 0
    for i in range(len(populasi)):
        kumulatif += nilai_fitness[i]
        if kumulatif >= titik_panah:
            return populasi[i]
    return populasi[-1]

# 5. Fungsi Crossover (Pindah Silang Satu Titik / Single Point Crossover)
def crossover(ortu1, ortu2, p_crossover):
    if random.random() < p_crossover:
        titik = random.randint(1, len(ortu1) - 1)
        anak1 = ortu1[:titik] + ortu2[titik:]
        anak2 = ortu2[:titik] + ortu1[titik:]
        return anak1, anak2
    return ortu1.copy(), ortu2.copy()

# 6. Fungsi Mutasi (Flip Bit Mutation)
def mutasi(individu, p_mutasi):
    for i in range(len(individu)):
        if random.random() < p_mutasi:
            individu[i] = 1 - individu[i]  
    return individu

# 7. Eksekusi Utama Algoritma Genetika
def main():
    jumlah_gen = len(barang)
    populasi = buat_populasi(ukuran_populasi, jumlah_gen)
    
    # List untuk menampung riwayat data visualisasi grafik
    riwayat_terbaik = []
    riwayat_rata_rata = []
    riwayat_terendah = []
    semua_generasi_fitness = []  

    print("=== Memulai Proses Algoritma Genetika ===")
    
    for generasi in range(jumlah_generasi):
        # Hitung fitness untuk semua individu di generasi saat ini
        nilai_fitness = [hitung_fitness(ind, barang, kapasitas_tas) for ind in populasi]
        
        # Simpan statistik untuk grafik
        fitness_valid = [f for f in nilai_fitness if f > 0]
        f_terbaik = max(nilai_fitness)
        f_terendah = min(fitness_valid) if fitness_valid else 0
        f_rata_rata = np.mean(nilai_fitness)
        
        riwayat_terbaik.append(f_terbaik)
        riwayat_terendah.append(f_terendah)
        riwayat_rata_rata.append(f_rata_rata)
        semua_generasi_fitness.append(nilai_fitness)
        
        # Buat populasi generasi baru
        populasi_baru = []
        while len(populasi_baru) < ukuran_populasi:
            # Seleksi 2 Orang Tua
            ortu1 = seleksi_roulette(populasi, nilai_fitness)
            ortu2 = seleksi_roulette(populasi, nilai_fitness)
            
            # Crossover
            anak1, anak2 = crossover(ortu1, ortu2, probabilitas_crossover)
            
            # Mutasi
            anak1 = mutasi(anak1, probabilitas_mutasi)
            anak2 = mutasi(anak2, probabilitas_mutasi)
            
            populasi_baru.append(anak1)
            if len(populasi_baru) < ukuran_populasi:
                populasi_baru.append(anak2)
                
        populasi = populasi_baru

    # Evaluasi Hasil Akhir dari Generasi Terakhir
    fitness_akhir = [hitung_fitness(ind, barang, kapasitas_tas) for ind in populasi]
    indeks_terbaik = np.argmax(fitness_akhir)
    best_individu = populasi[indeks_terbaik]
    
    # 8. Menampilkan Hasil Cetak di Terminal
    print("\n" + "="*40)
    print("      HASIL OPTIMASI KNAPSACK      ")
    print("="*40)
    
    selected_items = [barang[i][0] for i in range(len(best_individu)) if best_individu[i] == 1]
    selected_value = hitung_fitness(best_individu, barang, kapasitas_tas)
    selected_weight = sum([barang[i][2] for i in range(len(best_individu)) if best_individu[i] == 1])
    
    print(f"Nilai Fitness Terbaik : {selected_value}")
    print(f"Total Bobot           : {selected_weight} (Maksimal: {kapasitas_tas})")
    print("Barang Terpilih       :")
    for item in selected_items:
        print(f"  - {item}")
    print("-" * 40)

    # 9. Visualisasi Grafik Kinerja Algoritma Genetika
    plt.figure(figsize=(10, 6))
    
    # Plot seluruh sebaran titik individu (abu-abu transparan)
    for g in range(jumlah_generasi):
        plt.scatter([g] * ukuran_populasi, semua_generasi_fitness[g], color='grey', alpha=0.15, s=15)
        
    # Plot garis ringkasan metrik sesuai standar modul
    plt.plot(riwayat_terbaik, color='blue', label='Fitness Tertinggi', linewidth=2)
    plt.plot(riwayat_rata_rata, color='red', label='Rerata Fitness', linewidth=2)
    plt.plot(riwayat_terendah, color='yellow', label='Fitness Terendah', linewidth=2)
    
    plt.title('Grafik Performa Algoritma Genetika - Knapsack Problem')
    plt.xlabel('Generasi')
    plt.ylabel('Nilai Fitness')
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.5)
    plt.show()

if __name__ == "__main__":
    main()