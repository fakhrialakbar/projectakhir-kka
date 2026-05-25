tugastodo = []


def tambah():
    tugas = input("Masukkan tugas: ")
    tugastodo.append(tugas)
    print("Tugas sudah ditambahkan!")


def lihat():
    if len(tugastodo) == 0:
        print("Belum ada tugas.")
    else:
        for i in range(len(tugastodo)):
            print(f"{i+1}. {tugastodo[i]}")


def hapus():
    lihat()

    if len(tugastodo) > 0:
        nomor = int(input("Nomor tugas: "))
        tugastodo.delete(nomor - 1)
        print("Tugas dihapus!")


while True:
    print("==== TO DO LIST AKU ====")
    print("1. Tambah Tugas")
    print("2. Lihat Tugas")
    print("3. Hapus Tugas")
    print("4. Keluar")

    pilih = input("Pilih menu: ")

    if pilih == "1":
        tambah()

    elif pilih == "2":
        lihat()

    elif pilih == "3":
        hapus()

    elif pilih == "4":
        print("Tugas selesai.")
        break

    else:
        print("Pilihan salah.")