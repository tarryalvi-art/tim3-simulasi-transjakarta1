import os
import sys
import time

# Pastikan folder root dan folder src masuk ke sys.path saat dijalankan dari mana saja
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.join(ROOT_DIR, "src")
for path in (ROOT_DIR, SRC_DIR):
    if path not in sys.path:
        sys.path.insert(0, path)

from schedule import FleetBus  # Anggota 5
from transport_system import TransportSystem  # Integrasi (Anggota 1)
from zone_tree import cetak_tree  # Anggota 2

# TODO: tambah GrafRute (Tim 1) & AntrianPenumpang (Tim 2) setelah file mereka masuk


def main():
    armada = [
        FleetBus("TJ-01", "Koridor 1 (Blok M-Kota)", 15, 30, 420),
        FleetBus("TJ-02", "Koridor 2 (Pulo Gadung-Monas)", 18, 25, 415),
        FleetBus("TJ-03", "Koridor 6 (Ragunan-Galunggung)", 12, 20, 425),
        FleetBus("TJ-04", "Koridor 9 (Pinang Ranti-Pluit)", 20, 40, 410),
    ]

    sistem = TransportSystem(armada)

    print("=== CITY ZONE TREE VIEW ===")
    cetak_tree(sistem.pohon, gunakan_warna=False)

    for i in range(6):
        if i == 1:
            sistem.tambah_delay("TJ-01", 15)  # skenario delay
        sistem.tick(5)
        time.sleep(1)

    for halte in ("Blok M", "Monas"):
        print(f"Transit {halte}:", sistem.cari_transit(halte))


if __name__ == "__main__":
    main()