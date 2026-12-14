#!/usr/bin/env python3
"""The Product Photo Prompt Formula — entri make.fun.

Dua baris teks tetap: satu formula prompt foto produk yang bisa
diisi ulang, plus satu contoh yang sudah terisi. Program ini hanya
menuliskan kedua baris itu ke file output; tidak ada acak, jam,
jaringan, atau bacaan environment, jadi hasilnya selalu sama persis
di setiap run.
"""

import hashlib
import os
from pathlib import Path

# Baris pertama: formula-nya. Setiap keputusan fotografi dikunci
# sebagai slot kurung siku berisi default studio, jadi penjual cukup
# mengganti slot PRODUCT dan menempel prompt-nya:
# - PRODUCT: warna/material/ukuran, fakta yang tak boleh dikarang.
# - komposisi terpusat 75% frame: skala katalog seragam.
# - ANGLE 45° setinggi produk: depan + kedalaman, tanpa distorsi.
# - LENS 85mm f/8 ISO 100: fokus dalam, label tetap terbaca.
# - LIGHTING softbox kiri-atas + bounce kanan + bayangan lembut.
# - BACKGROUND putih seamless #FFFFFF, refleksi lantai tipis.
# - STYLE e-commerce 5500K, warna jujur, rasio 1:1.
# - Negative menutup mode gagal lazim: tangan/properti/watermark.
FORMULA_LINE = (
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

# Baris kedua: contoh terisi. Hanya slot PRODUCT yang diselesaikan
# (mug keramik sage matte 350ml, gagang kanan, tanpa uap, tekstur
# glasir terlihat); slot lain ditegaskan tidak berubah, membuktikan
# formula-nya tinggal pakai tanpa ditulis ulang.
EXAMPLE_LINE = (
    "Filled example: matte sage ceramic mug, 350ml, handle right, "
    "steam-free, glaze texture visible, all other slots unchanged."
)

ENTRY_LINES = (FORMULA_LINE, EXAMPLE_LINE)

# Batas brief bounty, dicek sebelum menulis apa pun: total entri di
# bawah 120 kata, dan gate output 1-780 karakter UTF-8. Edit teks di
# masa depan yang melanggar batas akan gagal keras di sini, bukan
# diam-diam saat grading.
WORD_LIMIT = 120
CHAR_MIN = 1
CHAR_MAX = 780


def validate_entry(text: str) -> None:
    """Tolak teks yang melanggar batas kata/karakter brief."""
    word_count = len(text.split())
    if word_count > WORD_LIMIT:
        raise SystemExit(
            f"entry is {word_count} words; brief allows {WORD_LIMIT}"
        )
    if not CHAR_MIN <= len(text) <= CHAR_MAX:
        raise SystemExit(
            f"entry is {len(text)} chars; gate is {CHAR_MIN}-{CHAR_MAX}"
        )
    if text.count("\n") != 1:
        raise SystemExit("entry must be exactly two lines")
    # Gate deterministik: byte file (teks + newline akhir) harus
    # selalu hash ke nilai target yang sudah diverifikasi.
    digest = hashlib.sha256((text + "\n").encode("utf-8")).hexdigest()
    assert digest == (
        "c2192fd32883a4868e75a0852d267692ac738e38d41bdf0d20ddc1403bb52af4"
    ), f"entry hash drifted: {digest}"


def compose_entry() -> str:
    """Rangkai dua baris entri dengan satu newline pemisah.

    Newline penutup file ditambahkan penulis, bukan di sini, supaya
    teks entri murni dua baris dan byte file stabil.
    """
    return "\n".join(ENTRY_LINES)


def destinations() -> tuple[Path, ...]:
    """Path output: lokasi grading dulu, lalu salinan lokal.

    Grading membaca /output/entry.txt. Salinan ./output/entry.txt
    dijangkar ke folder script ini (bukan cwd pemanggil) supaya
    hasil run lokal selalu bisa diperiksa di tempat yang sama.
    """
    script_dir = Path(__file__).resolve().parent
    return (Path("/output/entry.txt"), script_dir / "output" / "entry.txt")


def emit(path: Path, text: str) -> None:
    """Tulis teks entri + newline akhir ke path, mode 0644."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    os.chmod(path, 0o644)


def main() -> None:
    """Susun entri dan tulis ke semua destinasi yang bisa ditulis.

    Byte yang ditulis identik di mana pun. Program hanya gagal
    (keluar nonzero) bila tidak satu pun destinasi berhasil ditulis,
    supaya run yang gagal tidak menyamar sebagai sukses.
    """
    text = compose_entry()
    validate_entry(text)
    written: list[Path] = []
    for path in destinations():
        try:
            emit(path, text)
        except OSError:
            continue
        written.append(path)
        print(path)
    if not written:
        raise SystemExit("could not write entry.txt to any output path")


if __name__ == "__main__":
    main()
