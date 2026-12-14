#!/usr/bin/env python3
"""Make.fun entry: The Product Photo Prompt Formula.

Writes exactly two lines to output/entry.txt: one reusable fill-in
prompt template plus one filled example, under the 120-word brief
and inside the 1-780 character gate. The text is assembled from fixed
constants only, so repeated runs produce identical bytes: no
randomness, no clock, no network, no environment input.
"""
import os

# Line 1 is the reusable formula. Word choices, slot by slot:
# - Opening instruction ("Replace bracketed slots; keep defaults
#   otherwise") tells a seller the only edit needed, which is what
#   makes the formula reusable with one or two word swaps.
# - PRODUCT asks for color/material/size, the three facts an image
#   model cannot guess and that stop it inventing a different item.
# - "centered, filling 75% of frame" locks composition so every
#   product in a catalog sits at the same scale.
# - ANGLE defaults to a 45-degree three-quarter view at product
#   level: shows front plus depth without a top-down distortion.
# - LENS pins 85mm at f/8, ISO 100, tack-sharp: no wide-angle
#   stretching, deep focus so the whole product and label stay legible.
# - LIGHTING names one large softbox upper-left (10 o'clock), a white
#   bounce card right to lift shadows, and a soft shadow beneath to
#   ground the product instead of floating it.
# - BACKGROUND is seamless matte #FFFFFF with a faint floor
#   reflection and no horizon: pure marketplace white, still photographic.
# - STYLE locks clean e-commerce at 5500K for true colors and a
#   legible label; 1:1 matches square listing thumbnails.
# - The Negative line bans the usual failure modes: hands, props,
#   watermark, distortion.
TEMPLATE_LINE = (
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

# Line 2 is the filled example. It resolves only the PRODUCT slot
# (matte sage ceramic mug, 350ml) plus the shootable details a real
# photographer would need (handle right, steam-free, glaze texture
# visible), then states every other slot stays unchanged, proving
# the template needs no rewriting for a new product.
EXAMPLE_LINE = (
    "Filled example: matte sage ceramic mug, 350ml, handle right, "
    "steam-free, glaze texture visible, all other slots unchanged."
)


def compose_entry_text() -> str:
    """Join the template line and the filled example with one newline.

    No trailing newline here; the writer adds exactly one, so the file
    ends the way a plain text file should and stays byte-stable.
    """
    return "\n".join((TEMPLATE_LINE, EXAMPLE_LINE))


def write_entry_file(path: str, text: str) -> None:
    """Write *text* plus one final newline to *path* (mode 0644)."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    os.chmod(path, 0o644)


# Grading reads /output/entry.txt; a local checkout has no /output, so
# the same bytes also land in ./output/entry.txt for inspection. Both
# destinations get identical content because the text is a constant.
OUTPUT_DESTINATIONS = (
    "/output/entry.txt",
    os.path.join(os.getcwd(), "output", "entry.txt"),
)


def main() -> None:
    text = compose_entry_text()
    written = []
    for path in OUTPUT_DESTINATIONS:
        try:
            write_entry_file(path, text)
        except OSError:
            continue
        written.append(path)
        print(path)
    if not written:
        raise SystemExit("could not write entry.txt to any output path")


if __name__ == "__main__":
    main()
