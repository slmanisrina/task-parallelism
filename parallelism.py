from multiprocessing import Process
import time

def hitung_total():
    album = {
        "Seventeen": 250000,
        "NewJeans": 300000,
        "TXT": 275000,
        "TWS": 100000
    }

    total = sum(album.values())

    time.sleep(2)

    print("\n=== Total Pembelian ===")
    print(f"Total pembelian album = Rp{total}")

def cek_stok():
    stok = {
        "Seventeen": 12,
        "Hearts2hearts": 5,
        "Cortis": 8,
        "TWS": 10
    }

    time.sleep(1)

    print("\n=== Stok Album Tersedia ===")
    
    for nama, jumlah in stok.items():
        print(f"{nama}: {jumlah} pcs")

def buat_invoice():
    time.sleep(3)

    print("\n=== Invoice ===")
    print("Invoice berhasil dibuat")


if __name__ == '__main__':

    start = time.time()

    p1 = Process(target=hitung_total)
    p2 = Process(target=cek_stok)
    p3 = Process(target=buat_invoice)

    p1.start()
    p2.start()
    p3.start()

    p1.join()
    p2.join()
    p3.join()

    end = time.time()

    print(f"\nWaktu eksekusi: {end-start:.2f} detik")