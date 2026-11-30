"""Build the 29 November 2026 news front page (entry.png).

This is the builder behind the bundled image. It draws a
newspaper-style front page at 1024 by 1024 pixels with Pillow:
a masthead, one lead story, and a grid of shorter stories, all
from the world news of Sunday 29 November 2026.

Run it with an optional output path, for example:
    python3 build_image.py /tmp/test-entry.png
With no argument it writes entry.png next to this file.
The drawing is deterministic: the same input always produces
the same layout, and no network or clock is involved.
"""

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

WIDTH = 1024
HEIGHT = 1024
MARGIN = 44

PAPER = (250, 246, 236)
INK = (24, 24, 24)
RED = (178, 34, 34)
BLUE = (28, 68, 128)
GREY = (110, 108, 100)
LIGHT_GREY = (228, 224, 214)
GOLD = (184, 134, 11)

FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")


def load_font(name: str, size: int) -> ImageFont.FreeTypeFont:
    """Load a DejaVu font, falling back to Pillow's default font."""
    path = FONT_DIR / name
    try:
        return ImageFont.truetype(str(path), size)
    except OSError:
        return ImageFont.load_default()


def wrap(draw: ImageDraw.ImageDraw, text: str, font, max_width: int):
    """Split text into lines that fit inside max_width pixels."""
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = f"{current} {word}".strip()
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_lines(draw, x, y, text, font, max_width, spacing=6, fill=INK):
    """Draw wrapped text starting at (x, y); return the y below it."""
    for line in wrap(draw, text, font, max_width):
        draw.text((x, y), line, font=font, fill=fill)
        y += font.size + spacing
    return y

def rule(draw: ImageDraw.ImageDraw, x: int, y: int, width: int, weight: int = 2):
    """Draw a horizontal rule of the given weight."""
    draw.rectangle([x, y, x + width, y + weight], fill=INK)


def kicker(draw, x, y, text, font):
    """Draw a small red section label."""
    draw.text((x, y), text.upper(), font=font, fill=RED)
    return y + font.size + 8


def story(draw, x, y, width, kicker_text, headline, body, head_size=30):
    """Draw one story block and return the y below it."""
    small = load_font("DejaVuSans-Bold.ttf", 15)
    head = load_font("DejaVuSerif-Bold.ttf", head_size)
    text_font = load_font("DejaVuSans.ttf", 18)
    y = kicker(draw, x, y, kicker_text, small)
    y = draw_lines(draw, x, y, headline, head, width, spacing=2)
    y += 6
    y = draw_lines(draw, x, y, body, text_font, width, spacing=4)
    return y


def masthead(draw):
    """Draw the page masthead and date line; return the y below it."""
    title = load_font("DejaVuSerif-Bold.ttf", 64)
    date_font = load_font("DejaVuSans-Bold.ttf", 20)
    draw.text((MARGIN, 30), "THE WORLD IN ONE PAGE", font=title, fill=INK)
    draw.text(
        (MARGIN, 108),
        "SUNDAY 29 NOVEMBER 2026  ·  THE DAY'S NEWS IN ONE IMAGE",
        font=date_font,
        fill=GREY,
    )
    rule(draw, MARGIN, 142, WIDTH - 2 * MARGIN, weight=4)
    return 162

def build(output: Path) -> Path:
    """Draw the whole front page and save it to output."""
    image = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    draw = ImageDraw.Draw(image)

    y = masthead(draw)
    col = WIDTH - 2 * MARGIN
    half = (col - 28) // 2

    # Lead story: Spain's general election.
    y = story(
        draw, MARGIN, y, col,
        "Lead  ·  Spain votes",
        "Spain turns right as the PP wins 132 seats",
        "The People's Party took 132 seats and Vox 52, giving the "
        "right-wing bloc 186 of 350 seats. The Socialists won 116. "
        "Prime Minister Pedro Sánchez conceded, ending eight years "
        "in office, after a vote with turnout near 80 percent.",
        head_size=44,
    )
    y += 14
    rule(draw, MARGIN, y, col)
    y += 16

    # Second row: Pakistan and the Kamchatka quake, side by side.
    left_y = story(
        draw, MARGIN, y, half,
        "Middle East",
        "Pakistan sends troops to Saudi Arabia",
        "Pakistan said on 29 November it would send troops to "
        "Saudi Arabia to guard against Houthi attacks, the first "
        "deployment under an August defence pact. No troop numbers "
        "were published.",
        head_size=26,
    )
    right_y = story(
        draw, MARGIN + half + 28, y, half,
        "Earthquake",
        "Magnitude 6.7 quake strikes off Kamchatka",
        "A magnitude 6.7 earthquake struck off Russia's Kamchatka "
        "peninsula at about 01:15 local time, about 191 km deep. "
        "There was no tsunami threat and no casualties reported.",
        head_size=26,
    )
    y = max(left_y, right_y) + 14
    rule(draw, MARGIN, y, col)
    y += 16

    # Third row: Ukraine and Taiwan, side by side.
    left_y = story(
        draw, MARGIN, y, half,
        "Ukraine",
        "Zelenskyy offers a front-line ceasefire",
        "President Zelenskyy proposed a ceasefire along the front "
        "line ahead of talks in Abu Dhabi, while drone attacks "
        "continued and at least six people were killed.",
        head_size=26,
    )
    right_y = story(
        draw, MARGIN + half + 28, y, half,
        "Taiwan",
        "DPP wins 10 of 22 in local elections",
        "Taiwan's ruling DPP won 10 of 22 mayoral and county races "
        "in local elections. Beijing restated its claim that "
        "Taiwan is part of China.",
        head_size=26,
    )
    y = max(left_y, right_y) + 14
    rule(draw, MARGIN, y, col)
    y += 16

    # Bottom strip: markets, and an "also today" box.
    y = story(
        draw, MARGIN, y, col,
        "Markets",
        "SpaceX and Tesla edge towards a possible $3.5tn merger",
        "SpaceX and Tesla moved closer to an all-stock merger that "
        "could be worth about $3.5tn, while the Trump-linked WLFI "
        "token fell by more than half in a day.",
        head_size=26,
    )
    y += 8
    draw.rectangle(
        [MARGIN, y, WIDTH - MARGIN, y + 74], outline=GOLD, width=2
    )
    small = load_font("DejaVuSans-Bold.ttf", 16)
    body_font = load_font("DejaVuSans.ttf", 17)
    draw.text((MARGIN + 14, y + 10), "ALSO TODAY", font=small, fill=GOLD)
    draw.text(
        (MARGIN + 14, y + 36),
        "Black Friday online sales hit a record $13.1bn  ·  Macy's parade delayed",
        font=body_font, fill=INK,
    )
    draw.text(
        (MARGIN + 14, y + 56),
        "Los Angeles aftershocks pass 90  ·  Ebola deaths in DR Congo pass 6,000",
        font=body_font, fill=INK,
    )

    # Footer.
    foot = load_font("DejaVuSans.ttf", 14)
    draw.text(
        (MARGIN, HEIGHT - 34),
        "Sources: Reuters, Le Monde, AP, USGS, Dow Jones. 29 November 2026.",
        font=foot, fill=GREY,
    )
    output.parent.mkdir(parents=True, exist_ok=True)
    image.save(output, format="PNG")
    return output


def main() -> int:
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent / "entry.png"
    path = build(output)
    print(f"wrote {path} ({path.stat().st_size} bytes, {WIDTH}x{HEIGHT})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
