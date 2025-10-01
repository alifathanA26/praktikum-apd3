# menentukan jenis segitiga berdasarkan panjang sisi-sisinya

import math 
# Input sisi segitiga
A = float(input("Masukkan sisi A: "))
B = float(input("Masukkan sisi B: "))
C = float(input("Masukkan sisi C: "))

# syarat segitiga
if (A + B > C) and (A + C > B) and (B + C > A):

    # Tentukan jenis segitiga
    if A == B == C:
        jenis = "Segitiga Sama Sisi"
    elif A == B or B == C or A == C:
        jenis = "Segitiga Sama Kaki"
    else:
        jenis = "Segitiga Sembarang"
    
    # Hitung luas (rumus Heron)
    s = (A + B + C) / 2
    luas = math.sqrt(s * (s - A) * (s - B) * (s - C))
    
    # Tampilkan hasil
    print(jenis)
    print("Luas segitiga =", luas)
else:
    print("Bukan segitiga")
