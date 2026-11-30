from collections import deque

# ==========================================
# ANGGOTA 3: DATA DAN TRAVERSAL BFS
# Branch: tim3/feat-data-bfs
# File: traversal.py (atau data_bfs.py)
# ==========================================


# ==========================================
# 1. KELAS NODE STRUKTUR POHON (TREE)
# ==========================================

class NodeTransjakarta:
    def __init__(self, level, nama, induk_koridor=None):
        self.level = level                  # "KORIDOR" atau "SUB-HALTE"
        self.nama = nama                    # Nama koridor atau halte
        self.induk_koridor = induk_koridor  # Nama koridor induk (jika level SUB-HALTE)
        self.anak = None                    # Pointer ke anak pertama
        self.adik = None                    # Pointer ke saudara/adik berikut


# ==========================================
# 2. DATA 26 RUTE TRANSJAKARTA
# ==========================================

DATA_KORIDOR = [
    {"kode": "1", "rute": "Blok M - Kota"},
    {"kode": "2", "rute": "Pulo Gadung - Monumen Nasional"},
    {"kode": "2A", "rute": "Pulo Gadung - Rawa Buaya"},
    {"kode": "3", "rute": "Kalideres - Monumen Nasional via Veteran"},
    {"kode": "3F", "rute": "Kalideres - Senayan Bank Jakarta"},
    {"kode": "3H", "rute": "Damai - Kota"},
    {"kode": "4", "rute": "Pulo Gadung - Galunggung"},
    {"kode": "4D", "rute": "Pulo Gadung - Kuningan"},
    {"kode": "5", "rute": "Kampung Melayu - Ancol"},
    {"kode": "5C", "rute": "Cililitan - Juanda"},
    {"kode": "6", "rute": "Ragunan - Galunggung"},
    {"kode": "6A", "rute": "Ragunan - Balai Kota via Kuningan"},
    {"kode": "6B", "rute": "Ragunan - Balai Kota via Semanggi"},
    {"kode": "6V", "rute": "Ragunan - Senayan Bank Jakarta"},
    {"kode": "7", "rute": "Kampung Melayu - Kampung Rambutan"},
    {"kode": "7F", "rute": "Kampung Rambutan - Juanda via Cempaka Putih"},
    {"kode": "8", "rute": "Lebak Bulus - Pasar Baru"},
    {"kode": "9", "rute": "Pinang Ranti - Pluit"},
    {"kode": "9A", "rute": "Cililitan - Grogol"},
    {"kode": "9C", "rute": "Pinang Ranti - Bundaran Senayan"},
    {"kode": "9N", "rute": "Pinang Ranti - Simpang Cawang"},
    {"kode": "10", "rute": "Tanjung Priok - PGC"},
    {"kode": "10H", "rute": "Tanjung Priok - Bundaran Senayan"},
    {"kode": "11", "rute": "Pulo Gebang - Kampung Melayu"},
    {"kode": "12", "rute": "Pluit - Tanjung Priok"},
    {"kode": "14", "rute": "Jakarta International Stadium - Senen"}
]


def isi_data():
    """Mengembalikan seluruh data koridor TransJakarta."""
    return DATA_KORIDOR


def tampilkan_data():
    """Menampilkan seluruh data koridor TransJakarta."""
    print("\n=== DATA KORIDOR TRANSJAKARTA ===")
    for data in isi_data():
        print(f"Koridor {data['kode']:<4}: {data['rute']}")
    print("--------------------------------")
    print(f"Total koridor: {len(DATA_KORIDOR)}")


# ==========================================
# 3. TRAVERSAL BREADTH-FIRST SEARCH (BFS)
# Sesuai Struktur PPT Anggota 3
# ==========================================

def cari_koridor_halte(root, nama_halte):
    """
    Menelusuri tree antrakoridor untuk mencari rute transit sub-halte
    menggunakan algoritma Breadth-First Search (BFS).
    """
    if not root:
        return []

    hasil = []
    antrean = deque([root])
    
    while antrean:
        curr = antrean.popleft()
        
        # Pengecekan sesuai slide PPT
        if curr.level == "SUB-HALTE" and curr.nama.lower() == nama_halte.lower():
            hasil.append(curr.induk_koridor)
            
        # Memasukkan anak node ke antrean BFS
        anak = curr.anak
        while anak:
            antrean.append(anak)
            anak = anak.adik
            
    return hasil


# ==========================================
# 4. PENGUJIAN DATA DAN BFS
# ==========================================

if __name__ == "__main__":
    tampilkan_data()

    # Contoh Simulasi Pembuatan Pohon (Tree) & Pengujian BFS
    # Root Utama Sistem TransJakarta
    root_utama = NodeTransjakarta("SYSTEM", "TransJakarta")

    # Contoh Koridor 1
    koridor_1 = NodeTransjakarta("KORIDOR", "Koridor 1")
    root_utama.anak = koridor_1

    # Sub-halte di Koridor 1
    halte_blkm = NodeTransjakarta("SUB-HALTE", "Blok M", induk_koridor="Koridor 1")
    halte_kota = NodeTransjakarta("SUB-HALTE", "Kota", induk_koridor="Koridor 1")
    
    koridor_1.anak = halte_blkm
    halte_blkm.adik = halte_kota

    # Contoh Koridor 6
    koridor_6 = NodeTransjakarta("KORIDOR", "Koridor 6")
    koridor_1.adik = koridor_6  # Sebagai saudara dari Koridor 1

    halte_ragunan = NodeTransjakarta("SUB-HALTE", "Ragunan", induk_koridor="Koridor 6")
    koridor_6.anak = halte_ragunan

    # Uji Pencarian BFS untuk halte "Blok M"
    target = "Blok M"
    hasil_pencarian = cari_koridor_halte(root_utama, target)
    
    print(f"\n--- PENGUJIAN BFS ---")
    print(f"Pencarian sub-halte '{target}' dilayani oleh koridor: {hasil_pencarian}")
    