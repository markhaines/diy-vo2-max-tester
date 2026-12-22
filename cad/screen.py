"""Draw the example screen that the renders show. The figures are made up, and agree with each other.

Usage: uv run --with pillow python cad/screen.py
"""
import pathlib

from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).parent
FONTS = pathlib.Path("~/Library/Fonts").expanduser()     # Archivo Expanded, free from Google Fonts
BACK, WHITE, GREY, LIME = "#0B0D10", "#F4F7F9", "#8B949E", "#B4F000"
im = Image.new("RGB", (1280, 960), BACK)
d = ImageDraw.Draw(im)


def text(x, y, words, size, colour=WHITE, anchor="ls"):
    try:
        font = ImageFont.truetype(FONTS / "ArchivoExpanded-Bold.ttf", size)
    except OSError:
        font = ImageFont.load_default(size)
    d.text((x, y), words, font=font, fill=colour, anchor=anchor)


text(56, 124, "STAGE 4", 80, LIME)
text(1080, 124, "12:40", 80, WHITE, "rs")
d.rounded_rectangle((1112, 66, 1212, 122), 8, outline=GREY, width=6)
d.rectangle((1213, 82, 1221, 106), fill=GREY)
d.rectangle((1123, 77, 1186, 111), fill=LIME)
text(44, 416, "3.42", 310)
text(1224, 308, "VO2", 84, GREY, "rs")
text(1224, 416, "L/min", 84, GREY, "rs")
trace = [0.10, 0.12, 0.11, 0.28, 0.34, 0.36, 0.35, 0.52, 0.57, 0.59, 0.58, 0.76, 0.82, 0.85, 0.84, 0.95]
points = [(56 + i * 1168 / 15, 570 - v * 120) for i, v in enumerate(trace)]
d.polygon(points + [(1224, 580), (56, 580)], fill="#26330A")
d.line(points, fill=LIME, width=14, joint="curve")
for x, value, unit in ((56, "48.9", "ml/kg/min"), (720, "104", "L/min air")):       # nothing under 2.5 mm tall
    text(x, 728, value, 132)
    text(x, 820, unit, 80, GREY)      # the cover hides the lowest 100 or so from the rider
im.save(HERE / "screen.png")
