"""
UNIT TEST UNTUK MULTI-WAY TREE ZONA TRANSJAKARTA
Branch: tim3/feat-tree | File: tests/test_zone_tree.py
"""

import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.zone_tree import ZoneNode, bangun_tree_transjakarta_default, dfs_traversal


class TestZoneTree(unittest.TestCase):
    def setUp(self):
        self.root = bangun_tree_transjakarta_default()

    def test_root_dan_anak_pertama(self):
        self.assertEqual(self.root.level, "KOTA")
        self.assertEqual(self.root.nama, "TransJakarta")
        self.assertIsNotNone(self.root.anak)
        self.assertEqual(self.root.anak.nama, "Kebayoran Baru")
        self.assertIsNotNone(self.root.anak.adik)
        self.assertEqual(self.root.anak.adik.nama, "Gambir")

    def test_tambah_banyak_anak_sebagai_sibling(self):
        kec = ZoneNode("Oebobo", "KECAMATAN")
        s1 = kec.tambah_anak(ZoneNode("Koridor A", "KORIDOR"))
        s2 = kec.tambah_anak(ZoneNode("Koridor B", "KORIDOR"))
        s3 = kec.tambah_anak(ZoneNode("Koridor C", "KORIDOR"))

        self.assertEqual(kec.anak, s1)
        self.assertEqual(s1.adik, s2)
        self.assertEqual(s2.adik, s3)
        self.assertIsNone(s3.adik)
        self.assertEqual([n.nama for n in kec.daftar_anak()], ["Koridor A", "Koridor B", "Koridor C"])

    def test_dfs_traversal_urutan_pre_order(self):
        hasil = dfs_traversal(self.root)
        nama_terurut = [node.nama for node in hasil]
        self.assertEqual(
            nama_terurut,
            [
                "TransJakarta",
                "Kebayoran Baru",
                "KORIDOR 1",
                "Blok M",
                "CSW",
                "Gambir",
                "KORIDOR 2",
                "Monas",
            ],
        )

    def test_tipe_data_tidak_valid(self):
        with self.assertRaises(TypeError):
            self.root.tambah_anak("bukan ZoneNode")


if __name__ == "__main__":
    unittest.main()
