"""Tes integrasi seluruh modul. Jalankan: python tes_integrasi.py"""
import io
from contextlib import redirect_stdout
from schedule import FleetBus
from transport_system import TransportSystem


def buat():
    return TransportSystem([
        FleetBus("TJ-01", "Koridor 1 (Blok M-Kota)", 15, 30, 420),         # ETA 450
        FleetBus("TJ-02", "Koridor 2 (Pulo Gadung-Monas)", 18, 25, 415),   # ETA 459
    ])

def tes_transit_blok_m():
    assert buat().cari_transit("Blok M") == (["KORIDOR 1"], ["TJ-01"])

def tes_transit_halte_tidak_ada():
    assert buat().cari_transit("Xyz") == ([], [])

def tes_delay_mengubah_eta():
    s = buat()
    eta = s.armada_tim3[0].eta
    s.tambah_delay("TJ-01", 15)
    assert s.armada_tim3[0].eta == eta + 15

def tes_tick_bus_tiba_keluar_heap():
    s = buat()
    with redirect_stdout(io.StringIO()):
        s.tick(35)  # 07:35 -> TJ-01 sudah tiba
    assert s.jadwal_heap.size() == 1 and s.jadwal_heap.peek().id_bus == "TJ-02"


if __name__ == "__main__":
    daftar = [v for k, v in sorted(globals().items()) if k.startswith("tes_")]
    for t in daftar:
        t()
    print(f"{len(daftar)} tes lolos")