kalimat = "Belajar Python itu menyenangkan, belajar Python itu seru"

kalimat_bersih = kalimat.replace(",", "").lower()
kata = kalimat_bersih.split()

jumlah_kata = len(kata)
jumlah_belajar = kata.count("belajar")

kata_terpanjang = kata[0]

for k in kata:
    if len(k) > len(kata_terpanjang):
        kata_terpanjang = k

frekuensi = {}

for k in kata:
    if k in frekuensi:
        frekuensi[k] += 1
    else:
        frekuensi[k] = 1

print(f"Jumlah kata: {jumlah_kata}")
print(f"Jumlah kata belajar: {jumlah_belajar}")
print(f"Kata terpanjang: {kata_terpanjang} ({len(kata_terpanjang)} karakter)")
print(f"Frekuensi kata: {frekuensi}")
