"""
Penjadwalan Turnamen Futsal dengan Pewarnaan Graf (Algoritma Welsh-Powell)
Proyek Matematika Diskrit - Kasus 1

Masalah:
    6 tim (A-F) memainkan 8 pertandingan. Tidak boleh ada tim yang bermain
    lebih dari satu kali dalam satu hari. Berapa hari minimal yang dibutuhkan?

Model:
    - Graf tim-pertandingan G : tim = simpul, pertandingan = sisi.
    - Graf konflik L(G) (line graph): pertandingan = simpul. Dua pertandingan
      dihubungkan oleh sisi jika keduanya melibatkan tim yang sama
      (tidak boleh dimainkan pada hari yang sama).
    - Warna pada L(G) = hari pertandingan.
    Mewarnai simpul L(G) sama artinya dengan mewarnai sisi G.
"""

from itertools import combinations
from math import ceil

# ---------------------------------------------------------------------------
# 1. DATA MASUKAN
# ---------------------------------------------------------------------------
TIM = ["A", "B", "C", "D", "E", "F"]

PERTANDINGAN = [
    ("A", "B"),
    ("A", "C"),
    ("A", "D"),
    ("B", "C"),
    ("B", "E"),
    ("C", "F"),
    ("D", "E"),
    ("E", "F"),
]


def nama(pertandingan):
    """Ubah ('A', 'B') menjadi label 'A-B'."""
    return f"{pertandingan[0]}-{pertandingan[1]}"


# ---------------------------------------------------------------------------
# 2. DERAJAT TIM (graf tim-pertandingan)
# ---------------------------------------------------------------------------
def hitung_derajat_tim(tim, pertandingan):
    """Derajat tim = banyaknya pertandingan yang dimainkan tim tersebut."""
    derajat = {t: 0 for t in tim}
    for a, b in pertandingan:
        derajat[a] += 1
        derajat[b] += 1
    return derajat


# ---------------------------------------------------------------------------
# 3. GRAF KONFLIK (line graph)
# ---------------------------------------------------------------------------
def bangun_graf_konflik(pertandingan):
    """
    Bentuk graf konflik dalam bentuk daftar ketetanggaan.
    Dua pertandingan bertetangga jika memiliki minimal satu tim yang sama.
    """
    graf = {nama(p): set() for p in pertandingan}
    for p, q in combinations(pertandingan, 2):
        if set(p) & set(q):  # ada tim yang sama
            graf[nama(p)].add(nama(q))
            graf[nama(q)].add(nama(p))
    return graf


# ---------------------------------------------------------------------------
# 4. ALGORITMA WELSH-POWELL
# ---------------------------------------------------------------------------
def welsh_powell(graf):
    """
    Langkah-langkah:
      1. Urutkan simpul dari derajat terbesar ke terkecil
         (jika derajat sama, urutan masukan dipertahankan).
      2. Beri warna baru (hari baru). Ambil simpul pertama yang belum berwarna
         dan beri warna tersebut.
      3. Telusuri sisa simpul yang belum berwarna menurut urutan. Beri warna
         yang sama bila simpul itu TIDAK bertetangga dengan simpul yang sudah
         memakai warna tersebut.
      4. Ulangi langkah 2-3 sampai semua simpul berwarna.

    Mengembalikan (warna, urutan, log):
      warna  : dict simpul -> nomor hari
      urutan : daftar simpul setelah diurutkan
      log    : catatan proses per hari (untuk dicetak)
    """
    urutan = sorted(graf, key=lambda v: -len(graf[v]))  # sorted bersifat stabil
    warna = {}
    log = []
    hari = 0
    while len(warna) < len(graf):
        hari += 1
        terpilih = []
        for v in urutan:
            if v in warna:
                continue
            if all(u not in graf[v] for u in terpilih):
                warna[v] = hari
                terpilih.append(v)
        log.append((hari, terpilih))
    return warna, urutan, log


# ---------------------------------------------------------------------------
# 5. VERIFIKASI JADWAL
# ---------------------------------------------------------------------------
def verifikasi_jadwal(jadwal, tim, pertandingan):
    """
    Periksa tiga hal:
      (a) semua pertandingan terjadwal tepat satu kali,
      (b) tidak ada pertandingan di luar daftar,
      (c) tidak ada tim yang bermain lebih dari sekali dalam satu hari.
    Mengembalikan (valid, daftar_pesan_kesalahan).
    """
    kesalahan = []

    terjadwal = [nama(p) for hari in jadwal.values() for p in hari]
    seharusnya = [nama(p) for p in pertandingan]

    if sorted(terjadwal) != sorted(seharusnya):
        kurang = set(seharusnya) - set(terjadwal)
        lebih = [m for m in terjadwal if terjadwal.count(m) > 1 or m not in seharusnya]
        if kurang:
            kesalahan.append(f"Pertandingan belum terjadwal: {sorted(kurang)}")
        if lebih:
            kesalahan.append(f"Pertandingan berulang / tidak dikenal: {sorted(set(lebih))}")

    for hari, daftar in jadwal.items():
        pemain = [t for p in daftar for t in p]
        for t in tim:
            if pemain.count(t) > 1:
                kesalahan.append(f"Hari {hari}: tim {t} bermain {pemain.count(t)} kali")

    return len(kesalahan) == 0, kesalahan


# ---------------------------------------------------------------------------
# 6. PEMBUKTIAN JUMLAH HARI MINIMAL (pengecekan eksak)
# ---------------------------------------------------------------------------
def bisa_diwarnai(graf, k):
    """Backtracking: apakah graf bisa diwarnai dengan paling banyak k warna?"""
    simpul = sorted(graf, key=lambda v: -len(graf[v]))
    warna = {}

    def cari(i):
        if i == len(simpul):
            return True
        v = simpul[i]
        for c in range(1, k + 1):
            if all(warna.get(u) != c for u in graf[v]):
                warna[v] = c
                if cari(i + 1):
                    return True
                del warna[v]
        return False

    return cari(0)


def hari_minimal_eksak(graf):
    """Cari k terkecil sehingga graf konflik dapat diwarnai dengan k warna."""
    k = 1
    while not bisa_diwarnai(graf, k):
        k += 1
    return k


# ---------------------------------------------------------------------------
# 7. PROGRAM UTAMA
# ---------------------------------------------------------------------------
def garis(judul):
    print("\n" + "=" * 64)
    print(judul)
    print("=" * 64)


def main():
    garis("1. DATA MASUKAN")
    print("Tim           :", ", ".join(TIM))
    print("Pertandingan  :", ", ".join(nama(p) for p in PERTANDINGAN))
    print("Jumlah        :", len(TIM), "tim,", len(PERTANDINGAN), "pertandingan")

    garis("2. DERAJAT TIM (banyak pertandingan tiap tim)")
    derajat_tim = hitung_derajat_tim(TIM, PERTANDINGAN)
    for t in TIM:
        print(f"  Tim {t} : {derajat_tim[t]} pertandingan")
    delta = max(derajat_tim.values())
    print(f"  Derajat maksimum  Delta(G) = {delta}")

    garis("3. GRAF KONFLIK (pertandingan yang berbagi tim)")
    graf = bangun_graf_konflik(PERTANDINGAN)
    for v, tetangga in graf.items():
        print(f"  {v} (derajat {len(tetangga)}) bertetangga dengan: {sorted(tetangga)}")

    garis("4. ALGORITMA WELSH-POWELL")
    warna, urutan, log = welsh_powell(graf)
    print("Urutan simpul (derajat terbesar -> terkecil):")
    print("  " + ", ".join(f"{v}({len(graf[v])})" for v in urutan))
    print()
    for hari, terpilih in log:
        print(f"  Warna/Hari {hari} diberikan ke : {', '.join(terpilih)}")

    garis("5. JADWAL PERTANDINGAN PER HARI")
    jadwal = {}
    for p in PERTANDINGAN:
        jadwal.setdefault(warna[nama(p)], []).append(p)
    for hari in sorted(jadwal):
        daftar = ", ".join(nama(p) for p in jadwal[hari])
        main_ = sorted({t for p in jadwal[hari] for t in p})
        istirahat = [t for t in TIM if t not in main_]
        ket = "semua tim bermain tepat sekali" if not istirahat else f"istirahat: {', '.join(istirahat)}"
        print(f"  Hari {hari} : {daftar}   ({ket})")
    print(f"\n  Jumlah hari yang dipakai Welsh-Powell : {len(jadwal)}")

    garis("6. VERIFIKASI JADWAL")
    valid, pesan = verifikasi_jadwal(jadwal, TIM, PERTANDINGAN)
    total = sum(len(d) for d in jadwal.values())
    print(f"  Total pertandingan terjadwal : {total} dari {len(PERTANDINGAN)}")
    if valid:
        print("  Hasil : VALID (tidak ada tim yang bermain dua kali dalam satu hari)")
    else:
        print("  Hasil : TIDAK VALID")
        for m in pesan:
            print("   -", m)

    garis("7. PEMBUKTIAN JUMLAH HARI MINIMAL")
    batas_bawah_1 = delta
    batas_bawah_2 = ceil(len(PERTANDINGAN) / (len(TIM) // 2))
    batas_atas = len(jadwal)
    eksak = hari_minimal_eksak(graf)
    print(f"  Batas bawah 1 : Delta(G) = {batas_bawah_1} "
          f"(tim dengan {delta} laga butuh {delta} hari berbeda)")
    print(f"  Batas bawah 2 : ceil({len(PERTANDINGAN)} / {len(TIM) // 2}) = {batas_bawah_2} "
          f"(satu hari maksimal {len(TIM) // 2} laga)")
    print(f"  Batas atas    : Welsh-Powell memakai {batas_atas} hari")
    print(f"  Pengecekan eksak (backtracking) : minimal {eksak} hari")
    if max(batas_bawah_1, batas_bawah_2) == batas_atas == eksak:
        print(f"\n  KESIMPULAN: jumlah hari minimal = {batas_atas} hari")


if __name__ == "__main__":
    main()
