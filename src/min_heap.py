"""
ANGGOTA 4: MIN-HEAP PRIORITAS ETA
Branch: tim3/feat-heap  |  File: min_heap.py

Binary Min-Heap berbasis array (list). Elemen dengan ETA terkecil
selalu berada di indeks 0 (root).

Rumus posisi di array:
    induk  = (i - 1) // 2
    anak kiri  = 2*i + 1
    anak kanan = 2*i + 2

Objek yang disimpan harus punya atribut `eta` (lihat FleetBus, Anggota 5).
"""


class MinHeap:
    def __init__(self):
        self.heap = []

    def push(self, bus):
        """Tambah bus di akhir array, lalu naikkan (heapify-up). O(log n)."""
        self.heap.append(bus)
        self._naik(len(self.heap) - 1)

    def pop(self):
        """Ambil bus ber-ETA terkecil (root). O(log n).
        Heap kosong -> kembalikan None (tidak error)."""
        if not self.heap:
            return None
        if len(self.heap) == 1:
            return self.heap.pop()
        root = self.heap[0]
        self.heap[0] = self.heap.pop()   # bus terakhir pindah ke root
        self._turun(0)                   # lalu diturunkan ke posisi benar
        return root

    def peek(self):
        """Lihat bus tercepat tanpa mengambilnya. O(1)."""
        return self.heap[0] if self.heap else None

    def _naik(self, idx):
        """Heapify-Up: tukar dengan induk selama ETA lebih kecil."""
        parent = (idx - 1) // 2
        if idx > 0 and self.heap[idx].eta < self.heap[parent].eta:
            self.heap[idx], self.heap[parent] = self.heap[parent], self.heap[idx]
            self._naik(parent)

    def _turun(self, idx):
        """Heapify-Down: tukar dengan anak yang ETA-nya paling kecil."""
        terkecil = idx
        kiri = 2 * idx + 1
        kanan = 2 * idx + 2
        if kiri < len(self.heap) and self.heap[kiri].eta < self.heap[terkecil].eta:
            terkecil = kiri
        if kanan < len(self.heap) and self.heap[kanan].eta < self.heap[terkecil].eta:
            terkecil = kanan
        if terkecil != idx:
            self.heap[idx], self.heap[terkecil] = self.heap[terkecil], self.heap[idx]
            self._turun(terkecil)

    def is_empty(self):
        return len(self.heap) == 0

    def size(self):
        return len(self.heap)
