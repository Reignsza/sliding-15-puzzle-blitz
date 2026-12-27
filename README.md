# sliding-15-puzzle-blitz

[![make.fun bounty](https://make.fun/badge/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012.svg)](https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)
[![rank](https://make.fun/badge/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012/Reignsza/sliding-15-puzzle-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)
[![reward](https://make.fun/badge/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012/Reignsza/sliding-15-puzzle-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012)
[![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Lisensi MIT](https://img.shields.io/badge/Lisensi-MIT-yellow.svg)](LICENSE)

Penyelesai sliding 15-puzzle tercepat dengan Python untuk bounty make.fun. Program membaca banyak papan 4x4 dan mengeluarkan urutan gerakan ubin yang valid menuju susunan tujuan untuk setiap papan.

## Slug

`u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012`

Bounty: https://make.fun/bounty/u-bryanphan-sliding-15-puzzle-blitz-fastest-solver-15911012

## Pendekatan

- Pencarian IDA* dengan heuristik Manhattan dan konflik linear.
- Tabel heuristik yang dihitung sekali untuk setiap ubin dan posisi.
- Representasi papan ringkas sebagai daftar 16 ubin.
- Pemangkasan gerakan balik langsung.
- Hanya menggunakan pustaka standar Python.

## Menjalankan

```bash
python3 main.py
```

Program membaca masukan dari stdin. Baris pertama berisi `T`, yaitu jumlah papan. Setiap papan diberikan sebagai 16 bilangan bulat dalam urutan baris-mayor; `0` menandai ubin kosong. Keenam belas bilangan tersebut dapat tersebar dalam beberapa baris.

Untuk setiap papan, program mengeluarkan satu baris berisi nilai ubin yang digerakkan ke ruang kosong, dipisahkan oleh spasi. Papan yang sudah tersusun menghasilkan baris kosong.

## Contoh

Masukan:

```text
1
1 2 3 4
5 6 7 8
9 10 11 12
13 14 0 15
```

Keluaran:

```text
15
```

## Berkas

- `main.py` — implementasi penyelesai sliding 15-puzzle.
- `LICENSE` — lisensi proyek.
- `README.md` — dokumentasi ini.

## Lisensi

Proyek ini dilisensikan di bawah Lisensi MIT. Lihat berkas [LICENSE](LICENSE) untuk rincian lengkap.
