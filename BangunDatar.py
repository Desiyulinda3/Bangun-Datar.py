#Aplikasi Bangun Datar
#Menghitung Luas dan Keliling
#Persegi, Jajajrgenjang, Trapesium, Segitiga

#==== FUNGSI =====
def persegi(sisi):
    luas = sisi * sisi
    keliling = 4 * sisi
    return luas, keliling

def trapesium(a, b, tinggi, c, d):
    luas = (a + b) * tinggi / 2
    keliling = a + b + c + d
    return luas, keliling

def jajargenjang(alas, tinggi, sisi_miring):
    luas = alas * tinggi
    keliling = 2 * (alas + sisi_miring)
    return luas, keliling

def segitiga(alas, tinggi):
    luas = alas * tinggi / 2
    keliling = 3 * alas
    return luas, keliling


# ==== PROGRAM UTAMA ====
menu = ["persegi","trapesium","jajargenjang","segitiga"]

ulang = "y"
while ulang == "y":
    print("\n===MENU BANGUN DATAR ===")
    for i in range(len(menu)):
        print(i + 1, menu [i])
    print("5, keluar")

    pilih = int(input("Masukkan pilihan:"))

    if pilih == 1:
        sisi = float(input("Masukkan sisi ppersegi: "))
        luas, keliling = persegi(sisi)

    elif pilih == 2: 
        a = float(input("Masukkan sisi sejajar atas:")) 
        b= float(input("Masukkan sisi sejajar bawah:"))
        tinggi = float(input("Masukka tinggi: ")) 
        c = float(input("Masukkan sisi kiri:"))  
        d = float(input("Masukkan sisi kanan:"))
        luas, keliling = trapesium(a, b, tinggi, c, d)

    elif pilih == 3:
        alas = float(input("Masukkan alas: "))
        tinggi = float(input("Masukkan tinggi: "))
        sisi = float(input("Masukkan sisi miring: "))
        luas, keliling = jajargenjang(alas, tinggi, sisi)

    elif pilih == 4: 
        alas= float(input("Masukkan alas segitiga: "))
        tinggi = float(input("Masukkan tinggi segitiga: "))
        luas, keliling = segitiga(alas, tinggi)

    elif pilih == 5: 
        print("Program selesai.")
        break

    else: 
        print("Pilihan tidak tersedia.")
        continue

    print("Luas =", luas)
    print("Keliling =", keliling)

    ulang = input("Hitung bangun datar lain? (y/n): ")

    print("Terima kasih.")