# angka = 6

# if angka > 5 :
#     print("angka lebih besar 5")

#     cuaca = "hujan"
    
#  if cuaca = "hujan":
#     print("dirumah aja")
# else : 
#     print("nongkrong")


    # contoh kedua

    # nilai = 70

    # if nilai = 70:
    #     print("lulus")
    # else :
    #     print("tidak lulus")    

# status = "Lulus" if nilai >= 70 else "tidak lulus"
# print("status")


# contoh 3

# cuaca = 'mendung'

# if cuaca == 'hujan':
#     print("dirumah")
# elif cuaca  == "mendung" :
#     print("Makan mie")
# else :
#     print("nongkrong")

#contoh 4

# usia = int(input("Masukkan usia anda : "))

# if usia <= 0:
#     print("usia tidak valid")
# elif usia <= 18:    
#     print("remaja")
# elif usia <= 40:
#     print("Dewasa")
# else :
#     print("tua")


# contoh 5

# nilai = int(input("Masukkan nilai :"))

# if nilai >= 90:
#     print("A")
# elif nilai >= 70:
#     print("B")
# elif nilai >= 60:
#     print("C")
# else:
#     print("D")


# Neseted if

# a = 4
# b = 5
# c = 6

# if a <b :
#     if  a <c: 
#         print("a paling kecil")
#     else :
#         print("c lebih kecil dari a")

# elif a< c :
#     print("c lebih besar ")     
# else :
#     print("A paling besar")   

# Tinggi_badan= float(input("Masukkan tinggi badan"))

# Studi kasus 1

# status = "Diizinkan masuk wahana"   if Tinggi_badan>= 145 else "tidak bisa masuk wahana"
# print(status)

# Studi kasus 2
a = 100.000
b = 50.000

totalbelanja = int(input("Masukkan total belanja anda:"))

if totalbelanja > a :
    print("mendapatkan diskon 20%")
    bayar = totalbelanja * 0.2
    print("total")

elif totalbelanja > b:
    print("mendapatkan diskon 10%")
    bayar = totalbelanja * 0.1
    total = totalbelanja - bayar

else :
    print("pembeli tidak mendapatkan diskon")

# contoh 6


# nilai =int(input("Masukkan nilai :"))
# kelas = input("Masukkan kelas :")

# if nilai >= 80:
#     print("IPK 4")

# elif nilai >= 80 and (kelas =="a") :
#     print("IPK 3")

# else :
#     print("IPK 2")



