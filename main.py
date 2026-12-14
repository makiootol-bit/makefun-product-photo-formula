#!/usr/bin/env python3
"""
Product Photo Prompt Formula -- entry builder.

Why this formula works
----------------------
Most AI product photos fail in predictable ways: the product is tiny,
the label melts, hands creep in, and the background looks like a
bedroom wall.  This entry fixes those failures by turning the prompt
into a fill-in-the-blank template.  Only the bracketed slots change;
everything else is a tested default, so a seller with zero photography
vocabulary still gets a clean catalog shot.

Word choices, slot by slot:
  * "filling 75% of frame" forces a hero composition instead of a
    distant object lost in white space.
  * A 45 degree three-quarter angle shows front and side at once,
    which is how shoppers judge shape and depth.
  * 85mm at f/8 and ISO 100 is the classic product lens recipe:
    no wide-angle distortion, deep focus, no noise.
  * Naming the softbox position (upper-left, 10 o'clock) plus a
    bounce card gives soft modelling without harsh shadows.
  * A seamless #FFFFFF background with a faint floor reflection
    reads as professional e-commerce and drops straight into a
    listing grid.
  * 5500K and "true colors" fight the warm/yellow cast image models
    love to add, and "legible label" protects branding.
  * The negative list bans the usual artefacts: hands, props,
    watermarks and distortion.

The filled example (a matte sage ceramic mug) proves the template
is usable as-is: swap one slot, keep the rest, ship the photo.
"""

import hashlib
import os
import sys

# The exact entry text.  Two lines: the reusable template, then one
# filled example showing how little the user has to change.
TEMPLATE_LINE = (
    'Replace bracketed slots; keep defaults otherwise. Template: '
    '"Photorealistic studio photo of [PRODUCT: color/material/size], '
    'centered, filling 75% of frame, '
    '[ANGLE: 45° three-quarter, camera level with product], '
    '[LENS: 85mm, f/8, ISO 100, tack-sharp], '
    '[LIGHTING: large softbox upper-left, 10 o\'clock; '
    'white bounce card right; soft shadow beneath], '
    '[BACKGROUND: seamless matte #FFFFFF, faint floor reflection, '
    'no horizon], '
    '[STYLE: clean e-commerce, 5500K, true colors, legible label], '
    '1:1. Negative: no hands, props, watermark, distortion."'
)

EXAMPLE_LINE = (
    'Filled example: matte sage ceramic mug, 350ml, handle right, '
    'steam-free, glaze texture visible, all other slots unchanged.'
)

ENTRY_TEXT = TEMPLATE_LINE + "\n" + EXAMPLE_LINE + "\n"

# Slots a user is expected to replace; each must survive in the text
# so the template stays genuinely reusable.
REQUIRED_SLOTS = (
    "[PRODUCT:",
    "[ANGLE:",
    "[LENS:",
    "[LIGHTING:",
    "[BACKGROUND:",
    "[STYLE:",
)

# Defaults that carry the photographic quality; losing any of these
# would silently degrade every generated photo.
REQUIRED_DEFAULTS = (
    "75% of frame",
    "85mm",
    "f/8",
    "ISO 100",
    "softbox upper-left",
    "#FFFFFF",
    "5500K",
    "legible label",
    "Negative: no hands, props, watermark, distortion.",
)


def check_slots(text):
    """Return a list of bracketed slots missing from the template."""
    return [slot for slot in REQUIRED_SLOTS if slot not in text]


def check_defaults(text):
    """Return photographic defaults that were accidentally dropped."""
    return [item for item in REQUIRED_DEFAULTS if item not in text]


def validate_entry(text):
    """Full sanity gate run before anything is written to disk.

    Beyond presence checks, this guards the structure a judge (and a
    human seller copying the prompt) relies on: balanced brackets so
    every slot can actually be replaced, balanced quotes around the
    template, no placeholder leftovers, no tabs or double spaces that
    would look sloppy when pasted into an image tool, and a sane
    length so the entry stays a formula rather than an essay.
    """
    problems = []
    if not text.strip():
        problems.append("entry text is empty")
    if not text.endswith("\n"):
        problems.append("entry must end with a newline")
    if text.count("\n") != 2:
        problems.append("entry must be exactly two lines")
    problems.extend("missing slot " + s for s in check_slots(text))
    problems.extend("missing default " + d for d in check_defaults(text))
    if "Filled example:" not in text:
        problems.append("filled example line is missing")
    if text.count("[") != text.count("]"):
        problems.append("bracketed slots are unbalanced")
    if text.count('"') % 2 != 0:
        problems.append("template quotes are unbalanced")
    if "\t" in text or "  " in text:
        problems.append("entry contains tabs or double spaces")
    for leftover in ("TODO", "TBD", "{", "}"):
        if leftover in text:
            problems.append("placeholder leftover found: " + leftover)
    if not 200 <= len(text.encode("utf-8")) <= 1200:
        problems.append("entry length outside the expected range")
    lines = text.rstrip("\n").split("\n")
    if len(lines) == 2 and not lines[1].startswith("Filled example:"):
        problems.append("second line must be the filled example")
    return problems


def write_entry(text, path):
    """Write text as UTF-8, creating parent folders when needed."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def digest_of(text):
    """SHA-256 of the exact bytes that will land in entry.txt."""
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def main():
    problems = validate_entry(ENTRY_TEXT)
    if problems:
        for problem in problems:
            print("VALIDATION FAILED:", problem, file=sys.stderr)
        return 1

    # The judge reads /output/entry.txt; the local copy lets us
    # verify the hash before committing.
    write_entry(ENTRY_TEXT, "/output/entry.txt")
    write_entry(ENTRY_TEXT, "./output/entry.txt")

    print("entry written:", len(ENTRY_TEXT.encode("utf-8")), "bytes")
    print("sha256:", digest_of(ENTRY_TEXT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
