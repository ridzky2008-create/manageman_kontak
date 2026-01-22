"Program Manajemen Kontak"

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
        # melihat semua kontak
        if kontak:
            for num, item in enumerate(kontak, start=1):
                print(f'\n{num}. {item["Nama"]} ({item["HP"]}, {item["email"]})')
        else:
            print("Kontak masih kosong!")
    elif pilihan== '2':
        # Menambahkan kontak
        nama = input("Masukkan nama kontak yang baru: ")
        HP = input("Masukan nomor hp kontak yang baru: ")
        email = input("Masukkan email kontak yang baru: ")
        kontak_baru = {'Nama' : nama, 'HP' : HP, 'email' : email}
        kontak.append(kontak_baru)
        print("Kontak baru berhasil ditambahkan!")

    elif pilihan == '3':
        # Menghapus kontak
        if kontak:
            for num, item in enumerate(kontak, start=1):
                print(f'\n{num}. {item["Nama"]} ({item["HP"]}, {item["email"]})')
        else:
            print("Kontak masih kosong!")
            continue

        i_hapus = int(input("Masukan nomor kontak yang akan dihapus: "))
        del kontak[i_hapus-1]
        print("Kontak yang dimaksud sudah dihapus")
    elif pilihan == '4':
        # Keluar dari kontak
        break

    else:
        print("Anda memasukan pilihan yang salah!")