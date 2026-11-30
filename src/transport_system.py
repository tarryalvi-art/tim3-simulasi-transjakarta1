try:
    from schedule import FleetBus  # Anggota 5
    from min_heap import MinHeap  # Anggota 4
    from data_bfs import cari_koridor_halte  # Anggota 3 (BFS)
    from zone_tree import bangun_tree_transjakarta_default  # Anggota 2 (Multi-way Tree)
except ImportError:
    from src.schedule import FleetBus
    from src.min_heap import MinHeap
    from src.data_bfs import cari_koridor_halte
    from src.zone_tree import bangun_tree_transjakarta_default


def tandai_induk(node, koridor=None):
    """BFS Anggota 3 butuh node.induk_koridor; ZoneNode belum punya, jadi diisi di sini."""
    if node.level == "KORIDOR":
        koridor = node.nama
    elif node.level == "SUB-HALTE":
        node.induk_koridor = koridor
    for anak in node.daftar_anak():
        tandai_induk(anak, koridor)


def rebuild_heap(armada):
    """MinHeap Anggota 4: ETA paling awal di puncak."""
    heap = MinHeap()
    for bus in armada:
        heap.push(bus)
    return heap


class UIJadwal:
    def render(self, heap, waktu):
        print(f"\n=== JADWAL ARMADA | sekarang {FleetBus.format_jam(waktu)} ===")
        urut = []
        while not heap.is_empty():      # pop = urut ETA; lalu dikembalikan ke heap
            urut.append(heap.pop())
        for bus in urut:
            print(f"{bus.id_bus:<6} {bus.koridor:<32} ETA {FleetBus.format_jam(bus.eta)} | delay {bus.delay_menit} mnt")
            heap.push(bus)


class TransportSystem:
    def __init__(self, armada_tim3, graf=None, penumpang=None, waktu_mulai=420):
        self.graf = graf                # Tim 1 (belum ada)
        self.penumpang = penumpang      # Tim 2 (belum ada)
        self.armada_tim3 = armada_tim3
        self.pohon = bangun_tree_transjakarta_default()
        tandai_induk(self.pohon)
        self.waktu_simulasi = waktu_mulai  # menit dari 00:00
        self.jadwal_heap = rebuild_heap(armada_tim3)
        self.ui_jadwal = UIJadwal()

    def tambah_delay(self, id_bus, menit):
        for bus in self.armada_tim3:
            if bus.id_bus == id_bus:
                bus.update_delay(menit)  # ETA ikut dihitung ulang

    def cari_transit(self, halte):
        """Koridor yang melayani halte (BFS) + bus aktif di koridor tsb."""
        kor = cari_koridor_halte(self.pohon, halte)
        bus = [b.id_bus for b in self.armada_tim3 if b.koridor.split(" (")[0].upper() in kor]
        return kor, bus

    def tick(self, delta_waktu):
        self.waktu_simulasi += delta_waktu
        # Sinkronisasi data graf Tim 1 & penumpang Tim 2
        if self.penumpang:
            self.penumpang.update(self.waktu_simulasi)
        # Susun ulang prioritas jadwal; bus yang ETA-nya lewat dianggap tiba
        self.jadwal_heap = rebuild_heap(self.armada_tim3)
        while not self.jadwal_heap.is_empty() and self.jadwal_heap.peek().eta <= self.waktu_simulasi:
            self.jadwal_heap.pop()
        self.ui_jadwal.render(self.jadwal_heap, self.waktu_simulasi)
