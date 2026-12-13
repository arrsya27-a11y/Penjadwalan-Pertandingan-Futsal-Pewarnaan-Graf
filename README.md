# Penjadwalan Turnamen Futsal dengan Pewarnaan Graf (Algoritma Welsh-Powell)

### Tautan Cepat Proyek
- **Kode Program Python:** [Lihat Kode Lengkap (`penjadwalan_futsal.py`)](./penjadwalan_futsal.py)
- **Simulasi Web Interaktif:** [Buka Simulasi di Browser](https://arrsya27-a11y.github.io/Penjadwalan-Pertandingan-Futsal-Pewarnaan-Graf/)

Proyek Mata Kuliah **Matematika Diskrit** - Kasus 1: penjadwalan turnamen futsal 6 tim.

**Pertanyaan utama:** turnamen futsal diikuti 6 tim (A-F) dengan 8 pertandingan. Berapa hari minimal agar tidak ada tim yang bermain lebih dari satu kali dalam satu hari?

**Jawaban:** **3 hari**. Jadwalnya dibentuk dengan pewarnaan graf (algoritma Welsh-Powell) dan dibuktikan minimal.

| Hari | Pertandingan | Keterangan |
|---|---|---|
| 1 | A-B, C-F, D-E | keenam tim bermain tepat sekali |
| 2 | A-C, B-E | tim D dan F beristirahat |
| 3 | A-D, B-C, E-F | keenam tim bermain tepat sekali |

![Graf pewarnaan](graf_pewarnaan.png)

---

## 1. Latar belakang

Turnamen yang jadwalnya tidak efisien memboroskan biaya sewa lapangan, waktu peserta, dan tenaga panitia. Jika jadwal disusun dengan coba-coba, mudah terjadi bentrok (satu tim bermain dua kali pada hari yang sama) dan jumlah hari menjadi lebih banyak dari yang diperlukan. Masalah ini dapat dimodelkan dengan **teori graf** dan diselesaikan secara sistematis dengan **pewarnaan graf**.

## 2. Data kasus

- Tim: A, B, C, D, E, F (6 tim)
- Pertandingan (8): A-B, A-C, A-D, B-C, B-E, C-F, D-E, E-F
- Aturan: satu tim hanya boleh bermain satu kali dalam satu hari.
- Asumsi: dalam satu hari boleh ada lebih dari satu pertandingan selama tidak ada tim yang sama, dan lapangan serta waktu tersedia cukup.

## 3. Model graf

| Istilah | Dalam kasus ini |
|---|---|
| Graf tim-pertandingan G | simpul = tim, sisi = pertandingan (6 simpul, 8 sisi) |
| Derajat simpul | banyak pertandingan yang dimainkan suatu tim |
| Graf konflik L(G) (*line graph*) | simpul = pertandingan; dua simpul dihubungkan jika kedua pertandingan memiliki tim yang sama |
| Warna | hari pertandingan (Hari 1, Hari 2, ...) |

Dua pertandingan yang berbagi tim tidak boleh dimainkan pada hari yang sama, sehingga pada graf konflik keduanya **harus berwarna berbeda**. Mewarnai simpul graf konflik sama artinya dengan **mewarnai sisi** graf tim-pertandingan. Jumlah warna minimal disebut **indeks kromatik** dan ditulis chi'(G).

## 4. Metode

1. Tetapkan daftar tim dan daftar pertandingan.
2. Hitung derajat tiap tim. Derajat terbesar, Delta(G), menjadi **batas bawah** jumlah hari.
3. Bangun graf konflik L(G) dari pertandingan yang berbagi tim.
4. Terapkan **algoritma Welsh-Powell** pada L(G):
   1. Urutkan simpul dari derajat terbesar ke terkecil.
   2. Beri warna baru ke simpul pertama yang belum berwarna.
   3. Telusuri simpul berikutnya sesuai urutan. Beri warna yang sama bila simpul itu tidak bertetangga dengan simpul yang sudah memakai warna tersebut.
   4. Ulangi langkah 2-3 sampai semua simpul berwarna.
5. Verifikasi jadwal: seluruh pertandingan terjadwal dan tidak ada tim yang bermain dua kali dalam satu hari.

### Flowchart

![Flowchart](flowchart.png)

```mermaid
flowchart TD
    A([Mulai]) --> B[/Input daftar tim dan pertandingan/]
    B --> C[Bentuk graf konflik: pertandingan yang berbagi tim dihubungkan]
    C --> D[Hitung derajat dan urutkan simpul dari terbesar ke terkecil]
    D --> E[Hari baru: beri warna ke simpul yang tidak bertetangga]
    E --> F{Semua pertandingan sudah berwarna?}
    F -- Tidak --> E
    F -- Ya --> G[Verifikasi: 8 laga terjadwal dan tidak ada bentrok]
    G --> H[/Cetak jadwal dan jumlah hari minimal/]
    H --> I([Selesai])
```

## 5. Hasil dan pembahasan

**Derajat tim:** A, B, C, dan E masing-masing 3 pertandingan; D dan F masing-masing 2. Jadi Delta(G) = 3.

**Urutan Welsh-Powell** (derajat pada graf konflik): A-B(4), A-C(4), B-C(4), B-E(4), A-D(3), C-F(3), D-E(3), E-F(3).

**Proses pewarnaan:**

| Hari (warna) | Simpul yang diwarnai | Alasan |
|---|---|---|
| 1 | A-B, C-F, D-E | A-B diambil lebih dulu. A-C, B-C, B-E, dan A-D dilewati karena berbagi tim dengan A-B. C-F dan D-E tidak berbagi tim dengan yang sudah dipilih |
| 2 | A-C, B-E | A-C diambil lebih dulu. B-C berbagi C dengan A-C. B-E tidak berbagi tim dengan A-C. A-D dan E-F dilewati |
| 3 | B-C, A-D, E-F | tersisa tiga pertandingan yang saling tidak berbagi tim |

**Mengapa 3 hari adalah yang minimal?**

- **Batas bawah:** tim A memainkan 3 pertandingan (A-B, A-C, A-D). Ketiganya harus di hari yang berbeda, sehingga dibutuhkan minimal 3 hari. Secara umum jumlah hari minimal sama atau lebih besar dari Delta(G) = 3. Alasan kedua: satu hari maksimal berisi 3 pertandingan (6 tim / 2), dan 8 pertandingan membutuhkan minimal ceil(8/3) = 3 hari.
- **Batas atas:** Welsh-Powell berhasil menjadwalkan seluruh pertandingan dalam 3 hari tanpa bentrok.
- Karena batas bawah = batas atas = 3, maka **chi'(G) = 3** dan jumlah hari minimal adalah **3 hari**.

**Keterbatasan:** model ini hanya memperhatikan aturan "satu tim satu pertandingan per hari". Kendala lain seperti jam operasional lapangan, jumlah lapangan, kuota laga per hari, atau waktu istirahat antarlaga belum dimodelkan. Algoritma Welsh-Powell juga bersifat heuristik; pada graf lain ia tidak selalu menghasilkan jumlah warna minimal, sehingga kode ini menyertakan pengecekan eksak (*backtracking*) untuk pembuktian.

Pendekatan yang sama dapat dipakai untuk jadwal ujian, rapat, atau turnamen lain.

## 6. Cara menjalankan

Kebutuhan: Python 3.8 atau lebih baru. Tidak memerlukan pustaka tambahan.

```bash
git clone [https://github.com/arrsya27-a11y/Penjadwalan-Pertandingan-Futsal-Pewarnaan-Graf.git](https://github.com/arrsya27-a11y/Penjadwalan-Pertandingan-Futsal-Pewarnaan-Graf.git)
cd Penjadwalan-Pertandingan-Futsal-Pewarnaan-Graf
python penjadwalan_futsal.py
```

Untuk mengganti data, ubah daftar `TIM` dan `PERTANDINGAN` di bagian atas file `penjadwalan_futsal.py`.

### Contoh keluaran

```text
================================================================
1. DATA MASUKAN
================================================================
Tim           : A, B, C, D, E, F
Pertandingan  : A-B, A-C, A-D, B-C, B-E, C-F, D-E, E-F
Jumlah        : 6 tim, 8 pertandingan

================================================================
2. DERAJAT TIM (banyak pertandingan tiap tim)
================================================================
  Tim A : 3 pertandingan
  Tim B : 3 pertandingan
  Tim C : 3 pertandingan
  Tim D : 2 pertandingan
  Tim E : 3 pertandingan
  Tim F : 2 pertandingan
  Derajat maksimum  Delta(G) = 3

================================================================
3. GRAF KONFLIK (pertandingan yang berbagi tim)
================================================================
  A-B (derajat 4) bertetangga dengan: ['A-C', 'A-D', 'B-C', 'B-E']
  A-C (derajat 4) bertetangga dengan: ['A-B', 'A-D', 'B-C', 'C-F']
  A-D (derajat 3) bertetangga dengan: ['A-B', 'A-C', 'D-E']
  B-C (derajat 4) bertetangga dengan: ['A-B', 'A-C', 'B-E', 'C-F']
  B-E (derajat 4) bertetangga dengan: ['A-B', 'B-C', 'D-E', 'E-F']
  C-F (derajat 3) bertetangga dengan: ['A-C', 'B-C', 'E-F']
  D-E (derajat 3) bertetangga dengan: ['A-D', 'B-E', 'E-F']
  E-F (derajat 3) bertetangga dengan: ['B-E', 'C-F', 'D-E']

================================================================
4. ALGORITMA WELSH-POWELL
================================================================
Urutan simpul (derajat terbesar -> terkecil):
  A-B(4), A-C(4), B-C(4), B-E(4), A-D(3), C-F(3), D-E(3), E-F(3)

  Warna/Hari 1 diberikan ke : A-B, C-F, D-E
  Warna/Hari 2 diberikan ke : A-C, B-E
  Warna/Hari 3 diberikan ke : B-C, A-D, E-F

================================================================
5. JADWAL PERTANDINGAN PER HARI
================================================================
  Hari 1 : A-B, C-F, D-E   (semua tim bermain tepat sekali)
  Hari 2 : A-C, B-E   (istirahat: D, F)
  Hari 3 : A-D, B-C, E-F   (semua tim bermain tepat sekali)

  Jumlah hari yang dipakai Welsh-Powell : 3

================================================================
6. VERIFIKASI JADWAL
================================================================
  Total pertandingan terjadwal : 8 dari 8
  Hasil : VALID (tidak ada tim yang bermain dua kali dalam satu hari)

================================================================
7. PEMBUKTIAN JUMLAH HARI MINIMAL
================================================================
  Batas bawah 1 : Delta(G) = 3 (tim dengan 3 laga butuh 3 hari berbeda)
  Batas bawah 2 : ceil(8 / 3) = 3 (satu hari maksimal 3 laga)
  Batas atas    : Welsh-Powell memakai 3 hari
  Pengecekan eksak (backtracking) : minimal 3 hari

  KESIMPULAN: jumlah hari minimal = 3 hari
```

## 7. Struktur kode

| Fungsi | Tugas |
|---|---|
| `hitung_derajat_tim` | menghitung banyak pertandingan tiap tim dan Delta(G) |
| `bangun_graf_konflik` | membentuk graf konflik (daftar ketetanggaan) |
| `welsh_powell` | mengurutkan simpul dan mewarnai menurut algoritma Welsh-Powell |
| `verifikasi_jadwal` | memeriksa semua pertandingan terjadwal dan tidak ada tim bermain dua kali sehari |
| `hari_minimal_eksak` | pengecekan eksak dengan backtracking untuk membuktikan jumlah hari minimal |

## 8. Isi repositori

```text
.
|-- README.md               penjelasan proyek (file ini)
|-- penjadwalan_futsal.py   kode program utama
|-- graf_pewarnaan.png      gambar graf hasil pewarnaan sisi
|-- flowchart.png           flowchart alur algoritma
|-- infografis.pdf          infografis proyek (ukuran F4)
```

## 9. Penyusun
Felicia Tiara Rosyadah | F1E126043
Mata kuliah Matematika Diskrit, Program Studi Sistem Informasi, Universitas Jambi, 2026
