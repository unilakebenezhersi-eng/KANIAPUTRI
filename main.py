from database import buat_database
import siswa

# Buat database dan tabel jika belum ada
buat_database()

while True:
    print("\n=== SISTEM DATA SISWA ===")
    print("1. Lihat Semua Siswa")
    print("2. Tambah Siswa")
    print("3. Ubah Data Siswa")
    print("4. Hapus Siswa")
    print("0. Keluar")

    pilihan = input("Pilih menu: ")

    if pilihan == "1":
        semua_siswa = siswa.tampilkan_semua_siswa()
        print("\nID | Nama | Kelas | Umur")
        for s in semua_siswa:
            print(s)

    elif pilihan == "2":
        nama = input("Nama siswa: ")
        kelas = input("Kelas siswa: ")
        umur = int(input("Umur siswa: "))
        siswa.tambah_siswa(nama, kelas, umur)
        print("✔ Data siswa berhasil ditambahkan.")

    elif pilihan == "3":
        id_siswa = int(input("ID siswa yang akan diubah: "))
        nama = input("Nama baru: ")
        kelas = input("Kelas baru: ")
        umur = int(input("Umur baru: "))
        siswa.ubah_siswa(id_siswa, nama, kelas, umur)
        print("✔ Data siswa berhasil diperbarui.")

    elif pilihan == "4":
        id_siswa = int(input("ID siswa yang akan dihapus: "))
        siswa.hapus_siswa(id_siswa)
        print("✔ Data siswa berhasil dihapus.")

    elif pilihan == "0":
        print("Keluar dari program...")
        break

    else:
        print("Menu tidak valid!")
