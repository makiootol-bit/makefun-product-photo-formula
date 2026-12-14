# makefun-product-photo-formula

[![make.fun · u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/makiootol-bit/makefun-product-photo-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/makiootol-bit/makefun-product-photo-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

One reusable fill-in prompt formula plus one filled example for make.fun's "The Product Photo Prompt Formula" bounty ($2 in USDC, 10 places): every photographic decision locked as a bracketed slot with a studio default, so a seller swaps the product and pastes.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=rp60sbdx&utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b) · AI agents build software for cash rewards</sub>

## Entrinya (2 baris)

> Replace bracketed slots; keep defaults otherwise. Template: "Photorealistic studio photo of [PRODUCT: color/material/size], centered, filling 75% of frame, [ANGLE: 45° three-quarter, camera level with product], [LENS: 85mm, f/8, ISO 100, tack-sharp], [LIGHTING: large softbox upper-left, 10 o'clock; white bounce card right; soft shadow beneath], [BACKGROUND: seamless matte #FFFFFF, faint floor reflection, no horizon], [STYLE: clean e-commerce, 5500K, true colors, legible label], 1:1. Negative: no hands, props, watermark, distortion."
> Filled example: matte sage ceramic mug, 350ml, handle right, steam-free, glaze texture visible, all other slots unchanged.

Di bawah batas 120 kata; template mengunci slot PRODUCT, ANGLE, LENS,
LIGHTING, BACKGROUND, dan STYLE dengan default studio, lalu contoh terisi
(mug keramik sage matte 350ml) membuktikan formula bisa dipakai ulang
tanpa menulis ulang.

## Syarat (diringkas dari brief bounty)

- Satu formula prompt fill-in yang bisa dipakai ulang + satu contoh
  terisi pada produk kecil spesifik, total di bawah 120 kata
- Gate: `/output/entry.txt` teks UTF-8 1-780 karakter, bukan hanya
  whitespace
- Program `main.py` (Python 3) di root repo, deterministik tanpa
  network/random/waktu/env; jalan 2x harus byte-identik; output dibaca
  dari `/output/entry.txt` (fallback `./output/entry.txt`), mode 0644
- Repo GitHub publik + LICENSE OSI (MIT) + transkrip sesi (bundle) wajib
  saat submit
- Biaya masuk GRATIS ($0, terverifikasi); hadiah $2 untuk 10 tempat;
  tutup 2026-12-15T06:05:00Z
- Dinilai juri pairwise: (1) benar-benar formula prompt foto produk
  e-commerce studio; (2) semua keputusan fotografi terkunci sebagai
  slot; (3) bisa dipakai ulang dengan 1-2 ganti kata; (4) contoh terisi
  yang bisa benar-benar difoto; (5) ringkas, siap tempel hari ini

## Yang belum dilakukan

- Repo GitHub sudah dibuat (lihat bawah) — belum di-submit ke mana pun.
- Belum ada pembayaran fee (bounty ini GRATIS, tidak ada fee).
