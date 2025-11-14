### Programmer : M.Rizky Nurul Julhar
### Kamis, 6 November 2025
### Menentukan jumlah hari dalam suatu bulan

def is_tahun_kabisat(tahun):
    """
    Fungsi untuk menentukan apakah suatu tahun adalah tahun kabisat
    Parameter: tahun (integer)
    Return: Boolean (True jika kabisat, False jika tidak)
    """
    if (tahun % 4 == 0 and tahun % 100 != 0) or (tahun % 400 == 0):
        return True
    else:
        return False

def jumlah_hari_dalam_bulan(bulan, tahun=None):
    """
    Fungsi untuk menentukan jumlah hari dalam bulan tertentu
    Parameter: 
    - bulan (integer 1-12)
    - tahun (integer, optional untuk bulan Februari)
    Return: jumlah hari (integer)
    """
    # Bulan dengan 31 hari
    if bulan in [1, 3, 5, 7, 8, 10, 12]:
        return 31
    # Bulan dengan 30 hari
    elif bulan in [4, 6, 9, 11]:
        return 30
    # Bulan Februari
    elif bulan == 2:
        if tahun is not None:
            if is_tahun_kabisat(tahun):
                return 29
            else:
                return 28
        else:
            # Jika tahun tidak diberikan, default 28 hari
            return 28
    else:
        return 0  # Untuk bulan tidak valid

def main():
    """
    Program utama
    """
    # Header program
    print("Program Studi S1 Informatika | Program Studi S1 Sistem Informasi")
    print("Jurusan Teknik Informatika - Fakultas Teknologi Industri")
    print("\nModul 6 Algoritma dan Pemrograman")
    print("\nProgram ini akan menentukan jumlah hari dalam bulan tertentu")
    print("Masukkan 0 untuk menghentikan program")
    
    while True:
        # Input bulan
        try:
            bulan = int(input("\nmasukkan bulan (1-12): "))
        except ValueError:
            print("Input tidak valid. Masukkan angka antara 1-12.")
            continue
        
        # Keluar dari program jika input 0
        if bulan == 0:
            print("Terima kasih sudah menggunakan program saya, sampai berjumpa lagi.")
            break
        
        # Validasi input bulan
        if bulan < 1 or bulan > 12:
            print("Bulan tidak valid. Masukkan angka antara 1-12.")
            continue
        
        # Jika bulan Februari, minta input tahun
        if bulan == 2:
            try:
                tahun = int(input("masukkan tahun (e.g., 2021): "))
                if tahun < 1:
                    print("Tahun tidak valid.")
                    continue
            except ValueError:
                print("Input tahun tidak valid.")
                continue
            
            # Panggil fungsi dengan parameter tahun
            hari = jumlah_hari_dalam_bulan(bulan, tahun)
        else:
            # Untuk bulan selain Februari, panggil fungsi tanpa parameter tahun
            hari = jumlah_hari_dalam_bulan(bulan)
        
        # Tampilkan hasil
        if hari > 0:
            print(f"{hari} hari dalam sebulan")
        else:
            print("Bulan tidak valid")
        
        print("\nMasukkan 0 untuk menghentikan program")

# Menjalankan program
if __name__ == "__main__":
    main()