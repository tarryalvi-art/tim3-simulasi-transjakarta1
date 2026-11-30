import math
class FleetBus:
    """Kelas yang merepresentasikan armada bus TransJakarta."""
    def __init__(self, id_bus, koridor, jarak_km, kec_rata2_kmjam, jam_berangkat_menit, delay_menit=0):
        self.id_bus = id_bus
        self.koridor = koridor
        self.jarak_km = jarak_km
        self.kec_rata2 = kec_rata2_kmjam
        self.jam_berangkat = jam_berangkat_menit  # Dalam menit dari 00:00
        self.delay_menit = delay_menit
        self.eta = self.hitung_eta()

    def hitung_eta(self):
        """Menghitung ETA dalam satuan menit dari 00:00."""
        waktu_tempuh_menit = (self.jarak_km / self.kec_rata2) * 60
        return math.ceil(self.jam_berangkat + waktu_tempuh_menit + self.delay_menit)

    def update_delay(self, tambahan_delay):
        """Memperbarui delay bus dan menghitung ulang ETA."""
        self.delay_menit += tambahan_delay
        self.eta = self.hitung_eta()

    @staticmethod
    def format_jam(menit):
        """Mengubah menit menjadi format JJ:MM."""
        jam = (menit // 60) % 24
        sisa_menit = menit % 60
        return f"{jam:02d}:{sisa_menit:02d}"


# ==========================================
# DEMO ANGGOTA 5 (data armada dari PDF)
# ==========================================
def main():
    # Jam dalam menit (misal: 07:00 = 420 menit)
    armada = [
        FleetBus("TJ-01", "Koridor 1 (Blok M-Kota)", jarak_km=15, kec_rata2_kmjam=30, jam_berangkat_menit=420, delay_menit=0),  # Dep: 07:00, Normal ETA: 07:30
        FleetBus("TJ-02", "Koridor 2 (Pulo Gadung-Monas)", jarak_km=18, kec_rata2_kmjam=25, jam_berangkat_menit=415, delay_menit=0),  # Dep: 06:55, Normal ETA: 07:39
        FleetBus("TJ-03", "Koridor 6 (Ragunan-Galunggung)", jarak_km=12, kec_rata2_kmjam=20, jam_berangkat_menit=425, delay_menit=0),  # Dep: 07:05, Normal ETA: 07:41
        FleetBus("TJ-04", "Koridor 9 (Pinang Ranti-Pluit)", jarak_km=20, kec_rata2_kmjam=40, jam_berangkat_menit=410, delay_menit=0)  # Dep: 06:50, Normal ETA: 07:20
    ]

    print("SEBELUM DELAY")
    for b in armada:
        print(b.id_bus, "ETA:", FleetBus.format_jam(b.eta))

    print("\nSKENARIO: TJ-01 delay +15 menit")
    armada[0].update_delay(15)

    print("\nSETELAH DELAY")
    for b in armada:
        print(b.id_bus, "ETA:", FleetBus.format_jam(b.eta), "| delay:", b.delay_menit, "mnt")


if __name__ == "__main__":
    main()