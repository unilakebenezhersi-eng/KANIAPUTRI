from database import dapatkan_koneksi

def tambah_siswa(nama, kelas, umur):
    koneksi = dapatkan_koneksi()
    cursor = koneksi.cursor()
    cursor.execute("INSERT INTO siswa (nama, kelas, umur) VALUES (?, ?, ?)",
                   (nama, kelas, umur))
    koneksi.commit()
    koneksi.close()

def tampilkan_semua_siswa():
    koneksi = dapatkan_koneksi()
    cursor = koneksi.cursor()
    cursor.execute("SELECT * FROM siswa")
    hasil = cursor.fetchall()
    koneksi.close()
    return hasil

def ubah_siswa(id_siswa, nama, kelas, umur):
    koneksi = dapatkan_koneksi()
    cursor = koneksi.cursor()
    cursor.execute("UPDATE siswa SET nama = ?, kelas = ?, umur = ? WHERE id = ?",
                   (nama, kelas, umur, id_siswa))
    koneksi.commit()
    koneksi.close()

def hapus_siswa(id_siswa):
    koneksi = dapatkan_koneksi()
    cursor = koneksi.cursor()
    cursor.execute("DELETE FROM siswa WHERE id = ?", (id_siswa,))
    koneksi.commit()
    koneksi.close()
