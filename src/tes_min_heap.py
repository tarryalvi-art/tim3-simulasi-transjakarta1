"""Tes sederhana MinHeap. Jalankan: python tes_min_heap.py"""
from min_heap import MinHeap


class Bus:
    def __init__(self, nama, eta):
        self.nama, self.eta = nama, eta


def urut_keluar(daftar_eta):
    h = MinHeap()
    for i, e in enumerate(daftar_eta):
        h.push(Bus(f"B{i}", e))
    hasil = []
    while not h.is_empty():
        hasil.append(h.pop().eta)
    return hasil


def tes_pop_kosong():
    assert MinHeap().pop() is None

def tes_satu_elemen():
    assert urut_keluar([5]) == [5]

def tes_urutan_acak():
    assert urut_keluar([450, 440, 461, 459]) == [440, 450, 459, 461]

def tes_sudah_terurut():
    assert urut_keluar([1, 2, 3, 4]) == [1, 2, 3, 4]

def tes_terbalik():
    assert urut_keluar([9, 7, 5, 3, 1]) == [1, 3, 5, 7, 9]

def tes_eta_sama():
    assert urut_keluar([5, 5, 5]) == [5, 5, 5]

def tes_peek_tidak_menghapus():
    h = MinHeap()
    h.push(Bus("A", 3)); h.push(Bus("B", 1))
    assert h.peek().eta == 1 and h.size() == 2

def tes_root_selalu_terkecil():
    h = MinHeap()
    for e in [30, 10, 20, 5, 40]:
        h.push(Bus("x", e))
        assert h.peek().eta == min(b.eta for b in h.heap)


if __name__ == "__main__":
    daftar = [v for k, v in sorted(globals().items()) if k.startswith("tes_")]
    for t in daftar:
        t()
    print(f"{len(daftar)} tes lolos")
