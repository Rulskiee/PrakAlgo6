### Programmer : M.Rizky Nurul Julhar
### Kamis, 6 November 2025
### Menghitung Rata-rata nilai

def konversi_nilai(huruf=''):
    """
    Fungsi untuk mengkonversi nilai huruf ke angka
    Default parameter: string kosong
    """
    if huruf.upper() == 'A':
        return 4
    elif huruf.upper() == 'B':
        return 3
    elif huruf.upper() == 'C':
        return 2
    elif huruf.upper() == 'D':
        return 1
    elif huruf.upper() == 'E':
        return 0
    else:
        return 0  # Default return value untuk input tidak valid

def hitung_rata_rata():
    """
    Fungsi untuk menghitung rata-rata nilai dari input pengguna
    """
    total_nilai = 0
    jumlah_nilai = 0
    
    while True:
        input_nilai = input("masukkan nilai: ")
        
        # Jika input kosong, keluar dari loop
        if input_nilai == "":
            break
        
        # Konversi huruf ke angka
        nilai_angka = konversi_nilai(input_nilai)
        print(f"nilai = {nilai_angka}")
        
        total_nilai += nilai_angka
        jumlah_nilai += 1
    
    # Hitung rata-rata
    if jumlah_nilai > 0:
        rata_rata = total_nilai / jumlah_nilai
        return rata_rata
    else:
        return 0

# Program utama
def main():
    print("Program Konversi Nilai Huruf ke Angka")
    print("=====================================")
    
    # Panggil fungsi untuk menghitung rata-rata
    hasil_rata_rata = hitung_rata_rata()
    
    # Tampilkan hasil
    print(f"Rata-ratanya adalah: {hasil_rata_rata}")

# Menjalankan program
if __name__ == "__main__":
    main()