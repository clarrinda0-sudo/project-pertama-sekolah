# Program Data Mahasiswa

# Data login
username_benar = "admin"
password_benar = "123"

# Penyimpanan data mahasiswa
data_mahasiswa = []

# ================= LOGIN =================
def login():
    print("===== LOGIN SISTEM =====")
    username = input("Masukkan Username : ")
    password = input("Masukkan Password : ")

    if username == username_benar and password == password_benar:
        print("Login berhasil!\n")
        menu()
    else:
        print("Username atau Password salah!")

# ================= MENU =================
def menu():
    while True:
        print("\n===== MENU DATA MAHASISWA =====")
        print("1. Tambah Data Mahasiswa")
        print("2. Lihat Data Mahasiswa")
        print("3. Update Data Mahasiswa")
        print("4. Hapus Data Mahasiswa")
        print("5. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            tambah_data()
        elif pilihan == "2":
            lihat_data()
        elif pilihan == "3":
            update_data()
        elif pilihan == "4":
            hapus_data()
        elif pilihan == "5":
            print("Program selesai.")
            break
        else:
            print("Menu tidak tersedia!")

# ================= TAMBAH DATA =================
def tambah_data():
    print("\n=== Tambah Data Mahasiswa ===")
    nim = input("Masukkan NIM : ")
    nama = input("Masukkan Nama : ")
    jurusan = input("Masukkan Jurusan : ")

    mahasiswa = {
        "nim": nim,
        "nama": nama,
        "jurusan": jurusan
    }

    data_mahasiswa.append(mahasiswa)
    print("Data berhasil ditambahkan!")

# ================= LIHAT DATA =================
def lihat_data():
    print("\n=== Data Mahasiswa ===")
    if len(data_mahasiswa) == 0:
        print("Belum ada data.")
    else:
        for i, mhs in enumerate(data_mahasiswa):
            print(f"{i+1}. NIM: {mhs['nim']} | Nama: {mhs['nama']} | Jurusan: {mhs['jurusan']}")

# ================= UPDATE DATA =================
def update_data():
    lihat_data()
    if len(data_mahasiswa) == 0:
        return

    nomor = int(input("Pilih nomor data yang akan diupdate: ")) - 1

    if nomor < len(data_mahasiswa):
        data_mahasiswa[nomor]["nim"] = input("NIM baru: ")
        data_mahasiswa[nomor]["nama"] = input("Nama baru: ")
        data_mahasiswa[nomor]["jurusan"] = input("Jurusan baru: ")
        print("Data berhasil diupdate!")
    else:
        print("Data tidak ditemukan!")

# ================= HAPUS DATA =================
def hapus_data():
    lihat_data()
    if len(data_mahasiswa) == 0:
        return
    nomor = int(input("Pilih nomor data yang akan dihapus: ")) - 1

    if nomor < len(data_mahasiswa):
        del data_mahasiswa[nomor]
        print("Data berhasil dihapus!")
    else:
        print("Data tidak ditemukan!")