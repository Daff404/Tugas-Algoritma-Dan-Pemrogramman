# Nama: Muhammad Daffa Putra Perdana
# NIM: 20260050126
# Kelas: SI26F


harga = [45000, 12000, 80000, 25000, 60000, 15000, 32000, 99000, 5000]


def bubble_sort(a):
    """Mengurutkan data tanpa mengubah list asli dan menghitung perbandingan."""
    hasil = a.copy()
    jumlah_perbandingan = 0

    for putaran in range(len(hasil) - 1):
        sudah_rapi = True
        batas_kanan = len(hasil) - 1 - putaran

        for i in range(batas_kanan):
            jumlah_perbandingan += 1
            if hasil[i] > hasil[i + 1]:
                hasil[i], hasil[i + 1] = hasil[i + 1], hasil[i]
                sudah_rapi = False

        # Jika tidak ada pertukaran, data sudah terurut dan perulangan dihentikan.
        if sudah_rapi:
            break

    return hasil, jumlah_perbandingan


def cari_linear(a, target):
    """Mencari target dari awal list menggunakan pencarian linear."""
    jumlah_langkah = 0

    indeks = 0
    while indeks < len(a):
        jumlah_langkah += 1
        if a[indeks] == target:
            return indeks, jumlah_langkah
        indeks += 1

    return -1, jumlah_langkah


def cari_biner(a, target):
    """Mencari target menggunakan pencarian biner pada list yang sudah terurut."""
    kiri = 0
    kanan = len(a) - 1
    jumlah_langkah = 0

    while kiri <= kanan:
        jumlah_langkah += 1
        tengah = (kiri + kanan) // 2

        if a[tengah] == target:
            return tengah, jumlah_langkah
        if a[tengah] < target:
            kiri = tengah + 1
        else:
            kanan = tengah - 1

    return -1, jumlah_langkah


# Pencarian biner harus memakai list terurut agar posisi tengah dapat digunakan
# untuk menentukan bagian kiri atau kanan yang masih mungkin berisi target. Jika
# digunakan pada list asli yang belum terurut, hasilnya dapat salah atau target
# yang sebenarnya ada dapat dianggap tidak ditemukan.
harga_terurut, jumlah_perbandingan = bubble_sort(harga)

print("HASIL PENGURUTAN HARGA")
print(f"List terurut: {harga_terurut}")
print(f"Perbandingan: {jumlah_perbandingan}")
print(f"Data asli: {harga}")

print("\nHASIL PENCARIAN")
for target in [25000, 99000, 70000]:
    indeks_linear, langkah_linear = cari_linear(harga_terurut, target)
    indeks_biner, langkah_biner = cari_biner(harga_terurut, target)

    # Kedua metode mencari list yang sama, sehingga indeks hasilnya sama.
    indeks = indeks_linear if indeks_linear != -1 else indeks_biner
    print(
        f"{target} linear {langkah_linear} langkah, "
        f"biner {langkah_biner} langkah, indeks {indeks}"
    )
