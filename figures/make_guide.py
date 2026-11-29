"""Render the six active constraints in the first two blocks."""
from argparse import ArgumentParser
from fractions import Fraction
from itertools import combinations
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

PAIR_CHOICES = tuple(combinations(range(3), 2))
INK = "#192d39"
PAPER = "#fcf8f1"
TEAL = "#14716e"
OCHRE = "#9c522b"


def draw_frame(block, pair, regular, bold):
    image = Image.new("RGB", (960, 470), PAPER)
    draw = ImageDraw.Draw(image)

    def text(x, y, value, size, fill=INK, strong=False):
        face = bold if strong else regular
        draw.text((x, y), value, font=ImageFont.truetype(face, size), fill=fill)

    text(36, 26, "Active constraints in two blocks", 34, strong=True)
    text(37, 79, f"Block {block}  ·  Pair {pair[0]} and {pair[1]}", 23, TEAL)
    for row in range(1, 3):
        y = 125 + (row - 1) * 106
        text(38, y + 22, f"Block {row}", 23, strong=True)
        for coordinate in range(3):
            x = 190 + 237 * coordinate
            chosen = row == block and coordinate in pair
            prefix = row < block and coordinate == 0
            color = TEAL if chosen else OCHRE if prefix else "#e9e5db"
            fg = "white" if chosen or prefix else INK
            draw.rounded_rectangle((x, y, x + 204, y + 83), 12, fill=color)
            text(x + 15, y + 9, f"({row}, {coordinate})", 22, fg, strong=True)
            text(x + 15, y + 47, str(Fraction(1, 2**row)), 21, fg)
            if chosen or prefix:
                text(x + 110, y + 48, "pair" if chosen else "prefix", 17, fg)

    weight = Fraction(1, 2**block)
    prefix_weights = [Fraction(1, 2**i) for i in range(1, block)]
    terms = [*prefix_weights, weight, weight]
    assert sum(terms) == 1
    text(38, 350, " + ".join(map(str, terms)) + " = 1", 31, strong=True)
    text(38, 406, "After earlier blocks vanish, the three pair equations force this block to vanish.", 19)
    return image


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--font", required=True)
    parser.add_argument("--bold", required=True)
    args = parser.parse_args()
    frames = [
        draw_frame(block, pair, args.font, args.bold)
        for block in range(1, 3)
        for pair in PAIR_CHOICES
    ]
    frames[0].save(
        Path(__file__).with_name("guide.gif"), save_all=True, append_images=frames[1:],
        duration=[1350] * len(frames), loop=0, optimize=False
    )
