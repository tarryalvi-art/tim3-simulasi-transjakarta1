"""
Branch: tim3/feat-tree | File: src/zone_tree.py

Struktur Data:
- Multi-way Tree (N-ary Tree) menggunakan pointer:
  * `anak` : menunjuk ke anak pertama (first-child)
  * `adik` : menunjuk ke saudara kandung berikutnya (next-sibling)

Level yang didukung:
- KOTA -> KECAMATAN -> KORIDOR -> SUB-HALTE
"""


class ZoneNode:
    """Representasi satu node wilayah/rute pada Multi-way Tree zona."""

    def __init__(self, nama, level, info_tambahan=None):
        self.nama = nama
        self.level = level.upper()
        self.info_tambahan = info_tambahan
        self.anak = None
        self.adik = None

    def tambah_anak(self, node_baru):
        """Menambahkan node anak baru ke akhir daftar sibling (pointer `adik`)."""
        if not isinstance(node_baru, ZoneNode):
            raise TypeError("node_baru harus berupa instance dari ZoneNode")

        if self.anak is None:
            self.anak = node_baru
        else:
            curr = self.anak
            while curr.adik is not None:
                curr = curr.adik
            curr.adik = node_baru
        return node_baru

    def daftar_anak(self):
        """Mengembalikan list seluruh anak langsung dari node ini."""
        hasil = []
        curr = self.anak
        while curr is not None:
            hasil.append(curr)
            curr = curr.adik
        return hasil

    def __repr__(self):
        if self.info_tambahan:
            return f"[{self.level}] {self.nama} ({self.info_tambahan})"
        return f"[{self.level}] {self.nama}"


def dfs_traversal(node, hasil=None):
    """
    Menelusuri tree secara Depth-First Search (Pre-order: node -> anak -> adik).
    Mengembalikan list objek ZoneNode sesuai urutan kunjungan DFS.
    """
    if hasil is None:
        hasil = []
    if node is None:
        return hasil

    hasil.append(node)

    # Kunjungi seluruh subtree anak pertama terlebih dahulu
    if node.anak is not None:
        dfs_traversal(node.anak, hasil)

    # Lanjutkan ke saudara kandung (sibling) pada level yang sama
    if node.adik is not None:
        dfs_traversal(node.adik, hasil)

    return hasil


def cetak_tree(node, indent="", adalah_terakhir=True, gunakan_warna=True):
    """
    Mencetak visualisasi City Zone Tree View ke terminal menggunakan DFS.
    """
    if node is None:
        return

    warna_reset = "\033[0m" if gunakan_warna else ""
    kode_warna = {
        "KOTA": "\033[96m",       # Cyan
        "KECAMATAN": "\033[93m",  # Kuning
        "KORIDOR": "\033[92m",    # Hijau
        "SUB-HALTE": "\033[97m",  # Putih terang
    }
    warna = kode_warna.get(node.level, "") if gunakan_warna else ""

    if indent == "":
        label_cabang = ""
        next_indent = ""
    else:
        label_cabang = "└── " if adalah_terakhir else "├── "
        next_indent = indent + ("    " if adalah_terakhir else "│   ")

    info = f" ({node.info_tambahan})" if node.info_tambahan else ""
    print(f"{indent}{label_cabang}{warna}[{node.level}] {node.nama}{info}{warna_reset}")

    anak_list = node.daftar_anak()
    for idx, anak in enumerate(anak_list):
        is_last = idx == len(anak_list) - 1
        cetak_tree(anak, next_indent, is_last, gunakan_warna=gunakan_warna)


def bangun_tree_transjakarta_default():
    """Membangun contoh struktur Multi-way Tree zona TransJakarta."""
    root = ZoneNode(
        "TransJakarta",
        "KOTA",
        "Pusat, Barat, Selatan, Utara, Timur",
    )

    # Kecamatan Kebayoran Baru
    kec_kebayoran = ZoneNode("Kebayoran Baru", "KECAMATAN", "Jakarta Selatan")
    kor_1 = ZoneNode("KORIDOR 1", "KORIDOR", "Blok M - Kota")
    kor_1.tambah_anak(ZoneNode("Blok M", "SUB-HALTE", "Jalur 1"))
    kor_1.tambah_anak(ZoneNode("CSW", "SUB-HALTE", "ASEAN"))
    kec_kebayoran.tambah_anak(kor_1)

    # Kecamatan Gambir
    kec_gambir = ZoneNode("Gambir", "KECAMATAN", "Jakarta Pusat")
    kor_2 = ZoneNode("KORIDOR 2", "KORIDOR", "Pulo Gadung - Monas")
    kor_2.tambah_anak(ZoneNode("Monas", "SUB-HALTE", "Terminus"))
    kec_gambir.tambah_anak(kor_2)

    root.tambah_anak(kec_kebayoran)
    root.tambah_anak(kec_gambir)
    return root


if __name__ == "__main__":
    tree_tj = bangun_tree_transjakarta_default()
    print("=== CITY ZONE TREE VIEW (DFS) ===")
    cetak_tree(tree_tj, gunakan_warna=False)

    print("\n=== URUTAN DFS TRAVERSAL ===")
    for i, n in enumerate(dfs_traversal(tree_tj), start=1):
        print(f"{i}. {n}")