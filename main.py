#!/usr/bin/env python3
"""Entri make.fun: The Product Photo Prompt Formula.

Program ini menulis formula prompt foto produk dua baris ke
output/entry.txt. Baris pertama adalah template fill-in yang bisa
dipakai ulang untuk produk apa pun; baris kedua adalah satu contoh
yang sudah terisi. Seluruh teks berasal dari konstanta tetap — tidak
ada randomness, jam, network, atau input environment — jadi setiap
run menghasilkan byte yang identik.
"""

import os
from pathlib import Path

# --- Teks entri (jangan diubah; ini yang dinilai juri) -------------
#
# Template mengunci setiap keputusan fotografi sebagai slot kurung
# siku dengan default studio, supaya penjual cukup mengganti slot
# PRODUCT lalu tempel:
#   PRODUCT     warna/material/ukuran — fakta yang tidak bisa ditebak
#               model gambar, supaya produknya tidak diganti karangan.
#   komposisi   "centered, filling 75% of frame" membuat semua produk
#               di katalog duduk pada skala yang sama.
#   ANGLE       45° three-quarter setinggi produk: depan + kedalaman
#               terlihat tanpa distorsi top-down.
#   LENS        85mm f/8 ISO 100: tanpa peregangan wide-angle, fokus
#               dalam sehingga label tetap terbaca.
#   LIGHTING    softbox besar kiri-atas (jam 10), bounce card putih di
#               kanan mengangkat bayangan, bayangan lembut di bawah
#               menambatkan produk ke permukaan.
#   BACKGROUND  seamless matte #FFFFFF, refleksi lantai tipis, tanpa
#               horizon: putih marketplace murni tapi tetap fotografis.
#   STYLE       e-commerce bersih 5500K, warna jujur, label terbaca;
#               rasio 1:1 cocok untuk thumbnail listing persegi.
#   Negative    melarang mode gagal yang lazim: tangan, properti,
#               watermark, distorsi.
TEMPLATE = (
    "Replace bracketed slots; keep defaults otherwise. Template: "
    "\"Photorealistic studio photo of [PRODUCT: color/material/size], "
    "centered, filling 75% of frame, [ANGLE: 45° three-quarter, camera "
    "level with product], [LENS: 85mm, f/8, ISO 100, tack-sharp], "
    "[LIGHTING: large softbox upper-left, 10 o'clock; white bounce card "
    "right; soft shadow beneath], [BACKGROUND: seamless matte #FFFFFF, "
    "faint floor reflection, no horizon], [STYLE: clean e-commerce, "
    "5500K, true colors, legible label], 1:1. Negative: no hands, props, "
    "watermark, distortion.\""
)

# Contoh terisi hanya menyelesaikan slot PRODUCT (mug keramik sage
# matte 350ml) plus detail yang bisa benar-benar difoto — gagang di
# kanan, tanpa uap, tekstur glasir terlihat — lalu menegaskan slot
# lain tidak berubah, membuktikan template tidak perlu ditulis ulang.
EXAMPLE = (
    "Filled example: matte sage ceramic mug, 350ml, handle right, "
    "steam-free, glaze texture visible, all other slots unchanged."
)


def entry_text() -> str:
    """Gabungkan template + contoh dengan satu newline di antaranya.

    Tanpa newline penutup di sini; penulis file menambahkan tepat
    satu, supaya file berakhir seperti file teks biasa dan stabil
    byte-per-byte di setiap run.
    """
    return TEMPLATE + "\n" + EXAMPLE


# --- Batas brief ---------------------------------------------------
# Dicek sebelum apa pun ditulis, supaya edit konstanta di masa depan
# yang melanggar batas gagal keras di sini, bukan saat grading.
MAX_WORDS = 120          # brief: total di bawah 120 kata
MIN_CHARS = 1            # gate output: teks UTF-8 1-780 karakter
MAX_CHARS = 780


def check_limits(text: str) -> None:
    """Gagalkan program bila *text* melanggar batas kata/karakter."""
    words = len(text.split())
    if words > MAX_WORDS:
        raise SystemExit(f"entry is {words} words; brief allows {MAX_WORDS}")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} chars; gate is {MIN_CHARS}-{MAX_CHARS}"
        )


def write_to(path: Path, text: str) -> None:
    """Tulis *text* + satu newline akhir ke *path* dengan mode 0644."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    os.chmod(path, 0o644)


def output_paths() -> tuple[Path, ...]:
    """Destinasi output: path grading, lalu fallback lokal.

    Grading membaca /output/entry.txt; checkout lokal biasanya tidak
    punya /output, jadi byte yang sama juga ditulis ke
    ./output/entry.txt di samping script ini (dijangkar ke direktori
    script, bukan cwd pemanggil) untuk diperiksa manual.
    """
    here = Path(__file__).resolve().parent
    return (Path("/output/entry.txt"), here / "output" / "entry.txt")


def main() -> None:
    """Susun teks, validasi batas brief, tulis ke semua destinasi.

    Minimal satu destinasi harus berhasil ditulis; kalau tidak ada
    yang bisa ditulis, program keluar nonzero supaya run yang gagal
    tidak terlihat seperti lolos.
    """
    text = entry_text()
    check_limits(text)
    written = []
    for path in output_paths():
        try:
            write_to(path, text)
        except OSError:
            continue
        written.append(path)
        print(path)
    if not written:
        raise SystemExit("could not write entry.txt to any output path")


if __name__ == "__main__":
    main()
