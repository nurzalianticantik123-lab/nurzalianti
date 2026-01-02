from bangun_datar import *

print("=== MENU KELILING BANGUN DATAR ===")
print("1. Persegi")
print("2. Persegi Panjang")
print("3. Segitiga")
print("4. Segitiga Sama Sisi")
print("5. Jajar Genjang")
print("6. Belah Ketupat")
print("7. Layang-layang")
print("8. Trapesium")
print("9. Lingkaran")
print("10. Setengah Lingkaran")

pilihan = int(input("Masukkan pilihan (1-10): "))

if pilihan == 1:
    sisi = float(input("Masukkan sisi: "))
    print("Keliling Persegi =", keliling_persegi(sisi))

elif pilihan == 2:
    panjang = float(input("Masukkan panjang: "))
    lebar = float(input("Masukkan lebar: "))
    print("Keliling Persegi Panjang =", keliling_persegi_panjang(panjang, lebar))

elif pilihan == 3:
    sisi_a = float(input("Masukkan sisi A: "))
    sisi_b = float(input("Masukkan sisi B: "))
    sisi_c = float(input("Masukkan sisi C: "))
    print("Keliling Segitiga =", keliling_segitiga(sisi_a, sisi_b, sisi_c))

elif pilihan == 4:
    sisi = float(input("Masukkan sisi: "))
    print("Keliling Segitiga Sama Sisi =", keliling_segitiga_sama_sisi(sisi))

elif pilihan == 5:
    sisi_a = float(input("Masukkan sisi A: "))
    sisi_b = float(input("Masukkan sisi B: "))
    print("Keliling Jajar Genjang =", keliling_jajar_genjang(sisi_a, sisi_b))

elif pilihan == 6:
    sisi = float(input("Masukkan sisi: "))
    print("Keliling Belah Ketupat =", keliling_belah_ketupat(sisi))

elif pilihan == 7:
    sisi_a = float(input("Masukkan sisi A: "))
    sisi_b = float(input("Masukkan sisi B: "))
    print("Keliling Layang-layang =", keliling_layang_layang(sisi_a, sisi_b))

elif pilihan == 8:
    sisi_a = float(input("Masukkan sisi A: "))
    sisi_b = float(input("Masukkan sisi B: "))
    sisi_c = float(input("Masukkan sisi C: "))
    sisi_d = float(input("Masukkan sisi D: "))
    print("Keliling Trapesium =", keliling_trapesium(sisi_a, sisi_b, sisi_c, sisi_d))

elif pilihan == 9:
    jari_jari = float(input("Masukkan jari-jari: "))
    print("Keliling Lingkaran =", keliling_lingkaran(jari_jari))

elif pilihan == 10:
    jari_jari = float(input("Masukkan jari-jari: "))
    print("Keliling Setengah Lingkaran =", keliling_setengah_lingkaran(jari_jari))

else:
    print("Pilihan tidak tersedia")
