"""Tes ZoneNode & DFS. Jalankan: python tes_zone_tree.py"""
import io
from contextlib import redirect_stdout
from zone_tree import ZoneNode, dfs_traversal, cetak_tree, bangun_tree_transjakarta_default


def tes_level_huruf_besar():
    assert ZoneNode("A", "kota").level == "KOTA"

def tes_daftar_anak_kosong():
    assert ZoneNode("A", "KOTA").daftar_anak() == []

def tes_tambah_anak_urutan_sibling():
    r = ZoneNode("R", "KOTA")
    for n in "XYZ":
        r.tambah_anak(ZoneNode(n, "KECAMATAN"))
    assert r.anak.nama == "X" and [a.nama for a in r.daftar_anak()] == ["X", "Y", "Z"]

def tes_tambah_anak_tipe_salah():
    try:
        ZoneNode("R", "KOTA").tambah_anak("bukan node")
    except TypeError:
        return
    assert False, "harus TypeError"

def tes_dfs_none():
    assert dfs_traversal(None) == []

def tes_dfs_preorder_default():
    nama = [n.nama for n in dfs_traversal(bangun_tree_transjakarta_default())]
    assert nama == ["TransJakarta", "Kebayoran Baru", "KORIDOR 1", "Blok M", "CSW",
                    "Gambir", "KORIDOR 2", "Monas"]

def tes_cetak_tree_jumlah_baris():
    buf = io.StringIO()
    with redirect_stdout(buf):
        cetak_tree(bangun_tree_transjakarta_default(), gunakan_warna=False)
    assert len(buf.getvalue().splitlines()) == 8

def tes_cetak_tree_ada_cabang():
    buf = io.StringIO()
    with redirect_stdout(buf):
        cetak_tree(bangun_tree_transjakarta_default(), gunakan_warna=False)
    out = buf.getvalue()
    assert "├── " in out and "└── " in out


if __name__ == "__main__":
    daftar = [v for k, v in sorted(globals().items()) if k.startswith("tes_")]
    for t in daftar:
        t()
    print(f"{len(daftar)} tes lolos")
