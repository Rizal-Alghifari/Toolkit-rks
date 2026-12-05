import hashlib

def muat(nama):
    ports = []

    try:
        with open(nama, 'r') as file:
            for baris in file:
                try:
                    ports.append(int(baris.strip()))
                except ValueError:
                    continue

    except FileNotFoundError:
        print(nama, "tidak ada, mulai dengan data kosong.")

    return ports


def menu_cek_port(ports):
    if len(ports) == 0:
        print("belum ada port untuk dicek")
        return

    PORT_BAHAYA = [21, 29, 3389]

    for p in ports:
        if p in PORT_BAHAYA:
            print(p, "beresiko")
        else:
            print(p, "aman")


def menu_hash():
    teks = input("teks: ")
    hasil = hashlib.sha256(teks.encode()).hexdigest()
    print(hasil[:16])


def hash_berkas(nama):
    with open(nama, "rb") as file:
        return hashlib.sha256(file.read()).hexdigest()