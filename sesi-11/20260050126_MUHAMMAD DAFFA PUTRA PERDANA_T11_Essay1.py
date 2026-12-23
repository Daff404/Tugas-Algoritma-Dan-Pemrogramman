nama = "  aNI   wulandari  "

nama_bersih = " ".join(nama.split())
nama_rapi = nama_bersih.title()

kata = nama_bersih.split()
inisial = "".join(kata[i][0].upper() for i in range(len(kata)))
username = f"{kata[0].lower()}.{kata[-1].lower()}"

print(f"Nama: {nama_rapi} | Inisial: {inisial} | Username: {username}")
