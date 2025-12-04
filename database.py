import sqlite3

NAMA_DB = "siswa.db"

def dapatkan_koneksi():
    return sqlite3.connect(NAMA_DB)

def buat_database():
    koneksi = dapatkan_koneksi()
    cursor = koneksi.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS siswa (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama TEXT NOT NULL,
            kelas TEXT NOT NULL,
            umur INTEGER NOT NULL
        )
    """)

    koneksi.commit()
    koneksi.close()
