"Program Manajemen Kontak"

def melihat_kontak():
    # melihat semua kontak
    if kontak:
        for num, item in enumerate(kontak, start=1):
            print(f'{num}. {item["Nama"]} ({item["HP"]}, {item["email"]})')
    else:
        print("Kontak masih kosong!")
        return 1

def menambah_kontak():
    # Menambahkan kontak
    nama = input("Masukkan nama kontak yang baru: ")
    HP = input("Masukan nomor hp kontak yang baru: ")
    email = input("Masukkan email kontak yang baru: ")
    kontak_baru = {'Nama': nama, 'HP': HP, 'email': email}
    kontak.append(kontak_baru)
    print("Kontak baru berhasil ditambahkan!")

def menghapus_kontak():
    # Menghapus kontak
    if melihat_kontak() == 1:
        return
    else:
        i_hapus = int(input("Masukan nomor kontak yang akan dihapus: "))
        del kontak[i_hapus - 1]
        print("Kontak yang dimaksud sudah dihapus")



Kontak1 = {'Nama' : "Auriel", 'HP': '081913259', 'email' : 'auriel@pyhton.com'}
Kontak2 = {'Nama' : "Ardy", 'HP': '081245423', 'email' : 'ardy@pyhton.com'}
kontak = [Kontak1, Kontak2]


while True:
    print("\nMenu Kontak")
    print("1. Melihat Semua Kontak")
    print("2. Menambahkan Kontak Baru")
    print("3. Menghapus Kontak")
    print("4. Keluar dari Kontak")

    pilihan = input("Masukan pilihan menu kontak (1,2,3, atau 4): ")

    if pilihan == '1':
        melihat_kontak()

    elif pilihan== '2':
        menambah_kontak()

    elif pilihan == '3':
        menghapus_kontak()

    elif pilihan == '4':
        # Keluar dari kontak
        break

    else:
        print("Anda memasukan pilihan yang salah!")