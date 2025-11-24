def bn(nama):
    return ' '.join(nama.split()[::-1])

nama_input = input("Masukkan nama: ")
nama_terbalik = bn(nama_input)
print(f"Nama terbalik dari {nama_input} adalah {nama_terbalik}.")
