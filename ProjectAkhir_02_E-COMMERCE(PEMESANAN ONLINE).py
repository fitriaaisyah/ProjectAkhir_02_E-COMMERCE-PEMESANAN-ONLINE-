produk = {
    "kaos": {"harga": 75000, "stok": 10},
    "hoodie": {"harga": 150000, "stok": 7},
    "sepatu": {"harga": 300000, "stok": 5},
    "topi": {"harga": 50000, "stok": 12}
}

keranjang = {}

def mode_penjual():
    while True:
        print("\nMODE PENJUAL")
        print("1. Lihat produk")
        print("2. Tambah produk")
        print("3. Hapus produk")
        print("4. Ubah harga produk")
        print("5. Ubah stok produk")
        print("6. Tambah stok produk (menambah stok lama)")
        print("7. Keluar ke menu utama")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            print("\nDaftar Produk:")
            for nama, data in produk.items():
                print(f"{nama} : Rp{data['harga']} | Stok: {data['stok']}")

        elif pilih == "2":
            nama = input("Nama produk baru: ").lower()
            if nama in produk:
                print("Produk sudah ada!")
            else:
                harga = input("Harga produk: ")
                stok = input("Stok awal: ")

                if harga.isdigit() and stok.isdigit():
                    produk[nama] = {"harga": int(harga), "stok": int(stok)}
                    print("Produk berhasil ditambahkan!")
                else:
                    print("Harga dan stok harus angka!")

        elif pilih == "3":
            nama = input("Nama produk yang dihapus: ").lower()
            if nama in produk:
                del produk[nama]
                print("Produk berhasil dihapus!")
            else:
                print("Produk tidak ditemukan!")

        elif pilih == "4":
            nama = input("Nama produk yang diubah harganya: ").lower()
            if nama in produk:
                harga = input("Harga baru: ")
                if harga.isdigit():
                    produk[nama]["harga"] = int(harga)
                    print("Harga berhasil diubah!")
                else:
                    print("Harga harus angka!")
            else:
                print("Produk tidak ditemukan!")

        elif pilih == "5":
            nama = input("Nama produk yang diubah stoknya: ").lower()
            if nama in produk:
                stok = input("Stok baru: ")
                if stok.isdigit():
                    produk[nama]["stok"] = int(stok)
                    print("Stok berhasil diubah!")
                else:
                    print("Stok harus angka!")
            else:
                print("Produk tidak ditemukan!")

        elif pilih == "6":
            nama = input("Nama produk yang ingin ditambah stoknya: ").lower()
            if nama in produk:
                tambah_stok = input("Tambah berapa stok? ")

                if tambah_stok.isdigit():
                    produk[nama]["stok"] += int(tambah_stok)
                    print(f"Stok {nama} berhasil ditambah! Stok baru: {produk[nama]['stok']}")
                else:
                    print("Stok harus angka!")
            else:
                print("Produk tidak ditemukan!")

        elif pilih == "7":
            break

        else:
            print("Menu tidak valid!")

def lihat_produk():
    print("\nDaftar Produk:")
    nomor = 1
    for nama, data in produk.items():
        print(f"{nomor}. {nama} - Rp{data['harga']} | Stok: {data['stok']}")
        nomor += 1


def tambah_ke_keranjang(nama_produk, jumlah):
    if nama_produk in keranjang:
        keranjang[nama_produk] += jumlah
    else:
        keranjang[nama_produk] = jumlah


def hitung_total():
    total = 0
    for nama, jumlah in keranjang.items():
        total += produk[nama]["harga"] * jumlah
    return total


def kurangi_jumlah():
    if not keranjang:
        print("keranjang masih kosong")
        return
    
    print("\nIsi keranjang:")
    for nama, jumlah in keranjang.items():
        print(f"{nama} x {jumlah}")
    
    nama_hapus = input("Nama produk yang dikurangi jumlahnya (ketik 'batal' untuk kembali): ").lower()

    if nama_hapus == "batal":
        print("Pembatalan berhasil!")
        return

    if nama_hapus not in keranjang:
        print("produk tidak ditemukan dalam keranjang")
        return

    while True:
        jumlah_hapus = input("Kurangi berapa? (ketik 'batal' untuk kembali): ").lower()

        if jumlah_hapus == "batal":
            print("Pembatalan berhasil!")
            return

        if jumlah_hapus.isdigit():
            jumlah_hapus = int(jumlah_hapus)
            break
        else:
            print("jumlah harus angka!")

    if jumlah_hapus >= keranjang[nama_hapus]:
        konfirmasi = input(f"Jumlah habis. Hapus {nama_hapus}? (y/n): ").lower()
        if konfirmasi == "n":
            print("Pembatalan berhasil!")
            return

        del keranjang[nama_hapus]
        print("Produk dihapus dari keranjang.")
    else:
        keranjang[nama_hapus] -= jumlah_hapus
        print("Jumlah berhasil dikurangi.")


def cetak_struk(total, diskon, bayar, metode, uang_bayar, kembalian):
    print("\nSTRUK BELANJA")
    print("Total Belanja : Rp", total)
    print("Diskon        : Rp", diskon)
    print("Total Bayar   : Rp", bayar)
    print("Pembayaran    :", metode)
    print("Uang Diterima : Rp", uang_bayar)
    print("Kembalian     : Rp", kembalian)

def mode_pembeli():
    while True:
        print("\nMENU PEMESANAN ONLINE")
        print("1. Lihat produk")
        print("2. Tambah ke keranjang")
        print("3. Lihat keranjang")
        print("4. Kurangi jumlah/hapus produk")
        print("5. Checkout")
        print("6. Keluar")

        menu = input("Pilih menu: ")

        if menu == "1":
            lihat_produk()

        elif menu == "2":
            lihat_produk()
            pilihan = input("\nMasukkan nama produk: ").lower()

            if pilihan in produk:
                while True:
                    jumlah = input("Jumlah yang dibeli: ")
                    if jumlah.isdigit():
                        jumlah = int(jumlah)
                        break
                    else:
                        print("Jumlah harus angka!")

                if jumlah > produk[pilihan]["stok"]:
                    print("Stok tidak cukup!")
                    continue

                tambah_ke_keranjang(pilihan, jumlah)
                print("Produk ditambahkan ke keranjang!")
            else:
                print("Produk tidak ditemukan!")

        elif menu == "3":
            print("\nIsi Keranjang:")
            if not keranjang:
                print("Keranjang kosong!")
            else:
                for nama, jumlah in keranjang.items():
                    print(f"{nama} x {jumlah}")

        elif menu == "4":
            kurangi_jumlah()

        elif menu == "5":
            if not keranjang:
                print("Keranjang masih kosong!")
                return

            total = hitung_total()

            diskon = total * 0.10 if total >= 300000 else 0
            bayar = total - diskon

            print("\nRincian Belanja")
            for nama, jumlah in keranjang.items():
                harga_satuan = produk[nama]["harga"]
                subtotal = harga_satuan * jumlah
                print(f"{nama} x{jumlah} | Harga: Rp{harga_satuan} | Subtotal: Rp{subtotal}")

            print(f"\nTotal Belanja : Rp{total}")
            print(f"Diskon        : Rp{diskon}")
            print(f"Total Bayar   : Rp{bayar}")


            print("\nMetode Pembayaran")
            print("1. Tunai")
            print("2. Transfer Bank")
            print("3. E-Wallet")
            print("4. Batal")

            pilih = input("Pilih metode: ")

            if pilih == "4":
                print("Checkout dibatalkan.\n")
                return

            metode = ""
            if pilih == "1":
                metode = "Tunai"
            elif pilih == "2":
                metode = "Transfer Bank"
            elif pilih == "3":
                metode = "E-Wallet"
            else:
                print("Pilihan tidak valid!")
                return

            try:
                uang_bayar = int(input(f"Total yang harus dibayar Rp {bayar}\nMasukkan uang bayar: Rp "))
            except:
                print("Input tidak valid!")
                return

            if uang_bayar < bayar:
                print("Uang tidak cukup! Transaksi dibatalkan.\n")
                return

            kembalian = uang_bayar - bayar

            for nama, jumlah in keranjang.items():
                produk[nama]["stok"] -= jumlah

            cetak_struk(total, diskon, bayar, metode, uang_bayar, kembalian)

            print("Terima kasih sudah berbelanja!\n")

            keranjang.clear()  


        elif menu == "6":
            print("Keluar dari mode pembeli.")
            break

        else:
            print("Menu tidak valid!")

while True:
    print("\nSISTEM TOKO ONLINE")
    print("1. Masuk sebagai PEMBELI")
    print("2. Masuk sebagai PENJUAL")
    print("3. Keluar")

    pilih = input("Pilih mode: ")

    if pilih == "1":
        mode_pembeli()
    elif pilih == "2":
        mode_penjual()
    elif pilih == "3":
        print("Keluar dari program.")
        break
    else:
        print("Pilihan tidak valid!")