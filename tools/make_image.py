#!/usr/bin/env python3
"""Draw entry.png: a one-page front page summing up the world news of
Friday, 27 November 2026. Pure Pillow, no network, deterministic output."""

import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

W, H = 1024, 1024
PAPER = (248, 245, 238)
INK = (20, 20, 20)
GREY = (70, 70, 70)
RED = (139, 26, 26)
RULE = (20, 20, 20)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(FONT_DIR + name, size)


F_MASTHEAD = font("DejaVuSerif-Bold.ttf", 86)
F_DATE = font("DejaVuSans-Bold.ttf", 30)
F_KICKER = font("DejaVuSans-Bold.ttf", 19)
F_HEAD = font("DejaVuSans-Bold.ttf", 27)
F_BODY = font("DejaVuSans.ttf", 20)
F_FOOT = font("DejaVuSans.ttf", 18)

# (kicker, headline, body) — six stories from 27 November 2026.
STORIES = [
    (
        "UNITED STATES",
        "Thanksgiving storm leaves nearly 1 million without power",
        "400+ flights cancelled and the Macy's parade postponed — "
        "its first delay in 100 years.",
    ),
    (
        "MIDDLE EAST",
        "Drone attack in Kuwait kills two Italians",
        "Iran denies any role in the strike; the United States says "
        "victory is near.",
    ),
    (
        "UKRAINE",
        "Zelenskyy warns of a new Russian mass strike",
        "Trump says he pressed Putin to pull back military "
        "aggression in Europe.",
    ),
    (
        "NEW ZEALAND",
        "Coalition wins — one seat short of a majority",
        "The National-led coalition takes 65 of 130 seats and needs "
        "a centrist party to govern.",
    ),
    (
        "NIGER",
        "At least 13 soldiers killed in Sanam attack",
        "Gunmen strike an army compound near the Mali border.",
    ),
    (
        "ARGENTINA",
        "Central bank barred from printing money for spending",
        "New law bans funding government spending by printing money.",
    ),
]


def wrap(text, fnt, width):
    """Wrap text to lines no wider than `width` pixels."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        line = ""
        for word in words:
            trial = (line + " " + word).strip()
            if fnt.getlength(trial) <= width:
                line = trial
            else:
                if line:
                    lines.append(line)
                line = word
        if line:
            lines.append(line)
    return lines


def draw_story(draw, x, y, width, kicker, headline, body):
    draw.text((x, y), kicker, font=F_KICKER, fill=RED)
    y += 30
    for line in wrap(headline, F_HEAD, width):
        draw.text((x, y), line, font=F_HEAD, fill=INK)
        y += 34
    y += 4
    for line in wrap(body, F_BODY, width):
        draw.text((x, y), line, font=F_BODY, fill=GREY)
        y += 26
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # Masthead.
    title = "WORLD NEWS"
    tw = draw.textlength(title, font=F_MASTHEAD)
    draw.text(((W - tw) / 2, 36), title, font=F_MASTHEAD, fill=INK)
    draw.line([(48, 150), (976, 150)], fill=RULE, width=3)
    date = "FRIDAY, 27 NOVEMBER 2026"
    dw = draw.textlength(date, font=F_DATE)
    draw.text(((W - dw) / 2, 166), date, font=F_DATE, fill=INK)
    draw.line([(48, 216), (976, 216)], fill=RULE, width=5)

    # Six stories: two columns, three rows.
    margin = 48
    gutter = 40
    col_w = (W - 2 * margin - gutter) // 2
    row_h = 228
    top = 248
    for i, (kicker, headline, body) in enumerate(STORIES):
        col = i % 2
        row = i // 2
        x = margin + col * (col_w + gutter)
        y = top + row * row_h
        draw_story(draw, x, y, col_w, kicker, headline, body)
        if col == 0:
            draw.line(
                [(x + col_w + gutter // 2, y + 6),
                 (x + col_w + gutter // 2, y + row_h - 34)],
                fill=(200, 195, 185),
                width=2,
            )

    # Footer.
    draw.line([(48, 952), (976, 952)], fill=RULE, width=2)
    foot = "Six stories from around the world  •  27 November 2026"
    fw = draw.textlength(foot, font=F_FOOT)
    draw.text(((W - fw) / 2, 968), foot, font=F_FOOT, fill=GREY)

    img.save(os.path.join(ROOT, "entry.png"), format="PNG", optimize=True)


if __name__ == "__main__":
    main()
