# Nama: Muhammad Daffa Putra Perdana
# NIM: 20260050126
# Kelas: SI26F


peserta = [
    ("Rani", 80, 45),
    ("Tono", 95, 50),
    ("Lia", 95, 40),
    ("Doni", 70, 30),
    ("Mira", 80, 45),
    ("Yusuf", 60, 55),
]


# Tuple pada key membuat Python menerapkan aturan secara berurutan: skor, waktu,
# lalu nama. Skor dibuat negatif agar nilai terbesar berada di urutan pertama,
# sedangkan waktu dan nama tetap diurutkan dari kecil ke besar.
def kunci_peringkat(data):
    nama, skor, waktu = data
    return (-skor, waktu, nama)


peserta_urut = sorted(peserta, key=kunci_peringkat)

print("DAFTAR PERINGKAT LOMBA CODING")
for nomor, (nama, skor, waktu) in enumerate(peserta_urut, start=1):
    print(f"{nomor}. {nama} {skor} {waktu}")


juara = [nama for nama, skor, waktu in peserta_urut[:3]]
lolos = sum(1 for nama, skor, waktu in peserta_urut if skor >= 75)

print(f"Juara: {juara}")
print(f"Lolos: {lolos} dari {len(peserta_urut)}")


def cari_peringkat(daftar, nama):
    """Mencari peringkat dengan pencarian linear tanpa menggunakan index()."""
    posisi = 0
    while posisi < len(daftar):
        if daftar[posisi][0].lower() == nama.lower():
            return posisi + 1
        posisi += 1
    return -1


peringkat_doni = cari_peringkat(peserta_urut, "Doni")
peringkat_budi = cari_peringkat(peserta_urut, "Budi")

if peringkat_doni != -1:
    print(f"Doni peringkat {peringkat_doni}")
else:
    print("Doni tidak terdaftar")

if peringkat_budi != -1:
    print(f"Budi peringkat {peringkat_budi}")
else:
    print("Budi tidak terdaftar")
