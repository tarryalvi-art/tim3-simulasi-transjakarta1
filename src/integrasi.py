# ==========================================
# ANGGOTA 1: INTEGRASI & TAMPILAN JADWAL
# Branch: tim3/feat-integrasi
# ==========================================


def cetak_jadwal_terurut(daftar_bus):
    """
    Mengurutkan bus menggunakan MinHeap dan menampilkan
    Sorted Dynamic Schedule Matrix.
    """
    heap = MinHeap()

    for bus in daftar_bus:
        heap.push(bus)

    print("\n" + "=" * 75)
    print(" SORTED DYNAMIC SCHEDULE MATRIX (TERMINAL TRANSJAKARTA)")
    print("=" * 75)

    print(
        f"{'ID BUS':<10} | {'KORIDOR':<22} | "
        f"{'DEPARTURE':<10} | {'DELAY':<8} | {'ETA':<8}"
    )

    print("-" * 75)

    while not heap.is_empty():
        bus = heap.pop()

        dep_str = FleetBus.format_jam(bus.jam_berangkat)
        eta_str = FleetBus.format_jam(bus.eta)

        delay_str = (
            f"+{bus.delay_menit}m"
            if bus.delay_menit > 0
            else "0m"
        )

        print(
            f"{bus.id_bus:<10} | {bus.koridor:<22} | "
            f"{dep_str:<10} | {delay_str:<8} | {eta_str:<8}"
        )

    print("=" * 75)


# ==========================================
# MAIN EXECUTION (DEMO SIMULASI TIM 3)
# ==========================================

def main():

    print("\n" + "=" * 75)
    print(" SIMULASI SISTEM TRANSJAKARTA - TIM 3 (UAS STRUKTUR DATA)")
    print("=" * 75)

    # 1. MEMBANGUN MULTI-WAY TREE HIERARKI WILAYAH

    root_kota = ZoneNode("DKI Jakarta", "KOTA")

    # Wilayah Jakarta Pusat
    jakpus = ZoneNode("Jakarta Pusat", "WILAYAH")
    kec_gambir = ZoneNode("Gambir", "KECAMATAN")

    koridor_1 = ZoneNode("Koridor 1 (Blok M - Kota)", "KORIDOR")
    koridor_1.tambah_anak(
        ZoneNode("Monumen Nasional", "SUB-HALTE")
    )
    koridor_1.tambah_anak(
        ZoneNode("Harmoni", "SUB-HALTE")
    )

    kec_gambir.tambah_anak(koridor_1)
    jakpus.tambah_anak(kec_gambir)

    # Wilayah Jakarta Selatan
    jaksel = ZoneNode("Jakarta Selatan", "WILAYAH")
    kec_kebayoran = ZoneNode("Kebayoran Baru", "KECAMATAN")

    koridor_1_sel = ZoneNode(
        "Koridor 1 (Blok M - Kota)", "KORIDOR"
    )
    koridor_1_sel.tambah_anak(
        ZoneNode("Blok M", "SUB-HALTE")
    )

    koridor_6 = ZoneNode(
        "Koridor 6 (Ragunan - Galunggung)", "KORIDOR"
    )
    koridor_6.tambah_anak(
        ZoneNode("Galunggung", "SUB-HALTE")
    )

    kec_kebayoran.tambah_anak(koridor_1_sel)
    kec_kebayoran.tambah_anak(koridor_6)

    jaksel.tambah_anak(kec_kebayoran)

    root_kota.tambah_anak(jakpus)
    root_kota.tambah_anak(jaksel)

    # Menampilkan City Zone Tree View
    print("\n[OUTPUT 1: CITY ZONE TREE VIEW]")
    root_kota.cetak_tree()


    # 2. DEMONSTRASI TRAVERSAL BFS

    target_halte = "Monumen Nasional"

    print(
        f"\n[OUTPUT 2: TRAVERSAL BFS - "
        f"PENCARIAN HALTE '{target_halte}']"
    )

    koridor_ditemukan = cari_koridor_halte(
        root_kota, target_halte
    )

    if koridor_ditemukan:
        print(
            f"Halte '{target_halte}' ditemukan di: "
            f"{', '.join(koridor_ditemukan)}"
        )
    else:
        print(f"Halte '{target_halte}' tidak ditemukan.")


    # 3. INISIALISASI DATA ARMADA BUS

    # Jam dalam menit (misal: 07:00 = 420 menit)

    armada = [
        FleetBus(
            "TJ-01",
            "Koridor 1 (Blok M-Kota)",
            jarak_km=15,
            kec_rata2_kmjam=30,
            jam_berangkat_menit=420,
            delay_menit=0
        ),  # Dep: 07:00, Normal ETA: 07:30

        FleetBus(
            "TJ-02",
            "Koridor 2 (Pulo Gadung-Monas)",
            jarak_km=18,
            kec_rata2_kmjam=25,
            jam_berangkat_menit=415,
            delay_menit=0
        ),  # Dep: 06:55, Normal ETA: 07:38

        FleetBus(
            "TJ-03",
            "Koridor 6 (Ragunan-Galunggung)",
            jarak_km=12,
            kec_rata2_kmjam=20,
            jam_berangkat_menit=425,
            delay_menit=0
        ),  # Dep: 07:05, Normal ETA: 07:41

        FleetBus(
            "TJ-04",
            "Koridor 9 (Pinang Ranti-Pluit)",
            jarak_km=20,
            kec_rata2_kmjam=40,
            jam_berangkat_menit=410,
            delay_menit=0
        )  # Dep: 06:50, Normal ETA: 07:20
    ]


    # Menampilkan Jadwal Awal Terurut
    print("\n[OUTPUT 3: JADWAL AWAL SEBELUM DELAY]")
    cetak_jadwal_terurut(armada)


    # 4. SIMULASI DINAMIS: TJ-01 MENGALAMI DELAY +15 MENIT

    print("\n[SIMULASI RE-SCHEDULING DINAMIS]")
    print(
        ">>> Skenario: Bus TJ-01 mengalami kemacetan parah "
        "di Koridor 1 (Delay +15 Menit) <<<"
    )

    armada[0].update_delay(15)


    # Menampilkan Jadwal Setelah Pembaruan Delay
    # Otomatis terurut ulang menggunakan MinHeap

    print(
        "\n[OUTPUT 4: JADWAL DIPERBARUI SETELAH DELAY "
        "(RE-ORDERED VIA MINHEAP)]"
    )

    cetak_jadwal_terurut(armada)


# ==========================================
# PROGRAM UTAMA
# ==========================================

if __name__ == "__main__":
    main()