#!/usr/bin/env python3
"""Render a preview sheet of every cursor in a set.

Builds the set for the web with mkcursor, then lays the 1x images out in a
grid, doubled in size, with each cursor's name and its hotspot marked in red.
The stylesheet gives one hotspot, for 1x, so the 2x images aren't used: a set's
2x art can be drawn differently. Animated cursors show their first frame.

    scripts/preview.py [--mkcursor PATH] SET [SET ...]

Writes SET/preview.png. Needs Pillow.
"""

import argparse
import re
import subprocess
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

COLUMNS = 8
PADDING = 16
LABEL_HEIGHT = 20
CHECKER = 8
RULE = re.compile(r'\.cursor-([\w-]+)\s*\{\s*cursor:\s*url\("([^"]+)"\)\s+(\d+)\s+(\d+)')


def checkerboard(width, height):
    board = Image.new("RGBA", (width, height), (255, 255, 255, 255))
    draw = ImageDraw.Draw(board)
    for y in range(0, height, CHECKER):
        for x in range((y // CHECKER) % 2 * CHECKER, width, CHECKER * 2):
            draw.rectangle([x, y, x + CHECKER - 1, y + CHECKER - 1], fill=(230, 230, 230, 255))
    return board


def cursors(web):
    """Yields (name, image, hotspot) doubled in size, in project order."""
    for name, file, x, y in RULE.findall((web / "cursors.css").read_text()):
        image = Image.open(web / file).convert("RGBA")
        image = image.resize((image.width * 2, image.height * 2), Image.NEAREST)
        yield name, image, (int(x) * 2, int(y) * 2)


def preview(mkcursor, project):
    with tempfile.TemporaryDirectory() as output:
        subprocess.run(
            [mkcursor, "--project", project, "build", "--target", "web", "--output", output],
            check=True,
        )
        items = list(cursors(Path(output) / "web"))

    font = ImageFont.load_default(size=12)
    side = max(max(image.width, image.height) for _, image, _ in items)
    cell_width, cell_height = side + PADDING * 2, side + PADDING * 2 + LABEL_HEIGHT
    rows = -(-len(items) // COLUMNS)
    columns = min(COLUMNS, len(items))
    sheet = Image.new("RGBA", (cell_width * columns, cell_height * rows), (255, 255, 255, 255))
    draw = ImageDraw.Draw(sheet)

    for index, (name, image, (hx, hy)) in enumerate(items):
        left = index % COLUMNS * cell_width + PADDING
        top = index // COLUMNS * cell_height + PADDING
        tile = checkerboard(side, side)
        offset = ((side - image.width) // 2, (side - image.height) // 2)
        tile.alpha_composite(image, offset)
        sheet.paste(tile, (left, top))
        x, y = left + offset[0] + hx, top + offset[1] + hy
        draw.line([x - 4, y, x + 4, y], fill=(220, 0, 0, 255))
        draw.line([x, y - 4, x, y + 4], fill=(220, 0, 0, 255))
        label = name if draw.textlength(name, font=font) <= cell_width - 4 else name[:14] + "…"
        draw.text((left + side // 2, top + side + 4), label, fill=(0, 0, 0, 255), font=font, anchor="ma")

    sheet.convert("RGB").save(Path(project) / "preview.png", optimize=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--mkcursor", default="mkcursor", help="the mkcursor command")
    parser.add_argument("sets", nargs="+", metavar="SET", help="a set's folder")
    arguments = parser.parse_args()
    for project in arguments.sets:
        preview(arguments.mkcursor, project)


if __name__ == "__main__":
    main()
