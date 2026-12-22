# /// script
# requires-python = ">=3.11"
# dependencies = ["reportlab==5.1.3", "segno==1.6.6"]
# ///
"""Draw the A4 concept sheet from the two renders, vector artwork and text."""

import argparse
from pathlib import Path

import segno
from reportlab import rl_config
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase.pdfmetrics import registerFont, stringWidth
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

HERE = Path(__file__).resolve().parent
FONTS = {
    "R": "Inter-Regular.ttf",
    "B": "Inter-Bold.ttf",
    "T": "InterTight-Bold.ttf",
    "I": "InterTight-BoldItalic.ttf",
    "A": "ArchivoExpanded-BoldItalic.ttf",
    "M": "DMMono-Regular.ttf",
}
# Point readers to the plan that matches the printed figures.
PLAN = "https://github.com/markhaines/diy-vo2-max-tester/blob/533d2acf300e10d87295f46b4d3d778f579ec7b8/docs/build-plan.md"


def draw_sheet(pdf: Path, font_dir: Path) -> None:
    """All layout coordinates are points measured from the top left."""
    rl_config.useA85 = 0
    for key, filename in FONTS.items():
        registerFont(TTFont(key, str(font_dir / filename)))

    W, H = A4
    c = Canvas(
        str(pdf),
        pagesize=A4,
        initialFontName="R",
        initialFontSize=10,
        pageCompression=1,
        invariant=0,
    )
    c.setTitle("VO2MAX 3000 | DIY Indoor Cycling Analyser")
    c.setAuthor("DIY VO2 Max Tester Project")
    c.setSubject(
        "A mask and a five-litre analyser for estimating oxygen uptake on an indoor bike. Design concept, December 2026."
    )
    c.setCreator("VO2MAX 3000")
    black = "#101517"
    ink = "#121719"
    slate = "#3D454C"
    gray = "#B7C1C4"
    accent = "#D6FA37"
    white = "#FFFFFF"

    def fill(col):
        c.setFillColor(HexColor(col))

    def stroke(col):
        c.setStrokeColor(HexColor(col))

    def rec(x, y, w, h, col):
        fill(col)
        c.rect(x, H - y - h, w, h, fill=1, stroke=0)

    def poly(pts, col):
        p = c.beginPath()
        p.moveTo(pts[0][0], H - pts[0][1])
        for a, b in pts[1:]:
            p.lineTo(a, H - b)
        p.close()
        fill(col)
        c.drawPath(p, fill=1, stroke=0)

    def ln(pts, col=ink, w=0.8):
        c.saveState()
        stroke(col)
        c.setLineWidth(w)
        c.setLineJoin(1)
        c.setLineCap(1)
        p = c.beginPath()
        p.moveTo(pts[0][0], H - pts[0][1])
        for a, b in pts[1:]:
            p.lineTo(a, H - b)
        c.drawPath(p, stroke=1, fill=0)
        c.restoreState()

    def point(x, y, r, col, rim=None, sw=1):
        fill(col)
        if rim:
            stroke(rim)
            c.setLineWidth(sw)
        c.circle(x, H - y, r, fill=1, stroke=int(bool(rim)))

    def txt(x, y, s, ft="R", pt=10, col=black, spacing=0, sc=1, anchor="left", box=None):
        width = (stringWidth(s, ft, pt) + spacing * (len(s) - 1)) * sc
        if box and width > box:
            raise ValueError(f"Text exceeds its {box} pt box: {s}")
        ox = x - (width if anchor == "right" else width * 0.5 if anchor == "center" else 0)
        c.saveState()
        fill(col)
        t = c.beginText(ox, H - y)
        t.setFont(ft, pt)
        t.setCharSpace(spacing)
        t.setHorizScale(sc * 100)
        t.textOut(s)
        c.drawText(t)
        c.restoreState()
        return width

    def lines(x, y, arr, pt, ld, col, ft="R", box=None):
        for j, t in enumerate(arr):
            txt(x, y + j * ld, t, ft, pt, col, -0.06, box=box)

    def label(x, y, s, col, pt=8.4, spacing=1):
        txt(x, y, s, "M", pt, col, spacing)

    def rectlink(x, y, w, h, url=PLAN):
        c.linkURL(url, (x, H - y - h, x + w, H - y), relative=0, thickness=0)

    def img(f, x, y, w, h):
        c.drawImage(str(HERE / ("VO2MAX-3000-" + f + ".png")), x, H - y - h, w, h)

    def stripe(x, y, w, h, k, color):
        poly([(x + k, y), (x + w + k, y), (x + w, y + h), (x, y + h)], color)

    def qr(x, y, size, url):
        code = segno.make(url, micro=False, error="M", boost_error=False)
        matrix = list(code.matrix_iter(scale=1, border=4))
        a = size / len(matrix)
        rec(x, y, size, size, white)
        p = c.beginPath()
        for i, row in enumerate(matrix):
            for j, val in enumerate(row):
                if val:
                    p.rect(x + j * a, H - y - (i + 1) * a, a + 0.025, a + 0.025)
        fill(black)
        c.drawPath(p, stroke=0, fill=1)
        rectlink(x, y, size, size, url)

    # Panoramic photo
    rec(0, 0, W, H, black)
    hero = W * 856 / 1836
    img("cycling", 0, 0, W, hero)
    for j in range(3):
        stripe(28 + j * 7, 26, 4.6, 10.5, 4, accent)
    label(61, 34.5, "DIY  /  INDOOR CYCLING", white, 8.1, 0.96)
    txt(22, 99, "VO2MAX", "I", 57, white, -2.1, 0.923)
    txt(24, 158, "3000", "A", 72, accent, -3.0, 0.99)
    lines(
        29,
        194,
        ["Compare oxygen uptake at the same", "power from one ride to the next."],
        11.65,
        15.8,
        "#F4F7F7",
        "R",
        220,
    )
    label(29, 251, "CONCEPT RENDER   /   DEC 2026", gray, 7.6, 0.8)
    # Close-up. Use the whole image on the page. Blend the margin into the solid paper.
    top = hero
    prodw = 405
    prodh = prodw * 2 / 3
    bot = top + prodh
    paper = "#E5E8ED"
    rec(0, top, W, prodh, paper)
    img("product", 0, top, prodw, prodh)
    c.saveState()
    # The overlapping strokes build up to a solid colour at the photograph edge.
    fill(paper)
    for i in range(32):
        start = prodw - 17 + i * 17 / 32
        c.setFillAlpha(1 / (32 - i))
        c.rect(start, H - top - prodh, prodw - start + 1, prodh, fill=1, stroke=0)
    c.restoreState()
    rec(0, top - 1, W, 2.2, accent)

    def lead(pts):
        ln(pts, "#20282A", 0.78)
        x, y = pts[0]
        point(x, y, 4.8, black, white, 0.8)
        point(x, y, 2.15, accent)

    def detail(y, num, title, copy):
        x = 417
        label(x, y, "/ " + num, "#525A60", 7.6, 0.7)
        txt(x, y + 16, title, "T", 13, ink, -0.25, box=156)
        lines(x, y + 31, copy, 9.1, 12.3, slate, box=157)

    lead([(259, top + 53), (284, top + 28), (409, top + 28)])
    lead([(364, top + 147), (377, top + 147), (406, top + 112), (409, top + 112)])
    lead([(193, top + 175), (216, top + 212), (388, top + 212), (404, top + 196), (409, top + 196)])
    detail(
        top + 30,
        "01",
        "Oxygen and Humidity",
        [
            "An AO2 cell measures oxygen.",
            "Software uses humidity readings",
            "to correct for water vapour.",
        ],
    )
    detail(
        top + 114,
        "02",
        "3D-Printed Venturi",
        ["A sensor measures the pressure", "drop across the narrow outlet", "to estimate airflow."],
    )
    detail(
        top + 198,
        "03",
        "5 L Mixing Chamber",
        ["A fan and baffle mix air from", "several breaths before it reaches", "the oxygen cell."],
    )

    # Original explanatory pictograms
    def icon(kind, x, y, s):
        c.saveState()
        c.translate(x, H - y)
        c.scale(s, -s)
        c.setLineWidth(1.6)
        c.setLineJoin(1)
        c.setLineCap(1)
        stroke(ink)

        def trace(seq):
            p = c.beginPath()
            for i, e in enumerate(seq):
                if i == 0:
                    p.moveTo(*e)
                elif len(e) == 6:
                    p.curveTo(*e)
                else:
                    p.lineTo(*e)
            c.drawPath(p)

        if kind == "mask":
            trace(
                [(18, 5), (12, -1, 2, 2, 2, 12), (2, 17), (3, 21, 6, 21, 6, 29), (17, 29), (17, 26)]
            )
            trace([(19, 7), (24, 13), (25, 20), (19, 24), (11, 20), (10, 15), (19, 7)])
            trace([(13, 12), (4, 8)])
            trace([(11, 18), (4, 19)])
            c.circle(19, 16, 2.7)
            trace([(25, 15), (30, 15), (30, 20), (25, 20)])
        if kind == "tube":
            trace([(1, 6), (8, 6), (18, 6, 13, 22, 23, 22), (31, 22)])
            trace([(1, 12), (7, 12), (12, 12, 10, 28, 22, 28), (31, 28)])
            for a, b, d, e in [
                (4, 6, 4, 12),
                (8, 6, 7, 12),
                (12, 7, 9, 13),
                (15, 11, 11, 15),
                (16.5, 15, 12, 19),
                (18, 19, 13.5, 23),
                (20.5, 21, 17, 26),
                (24, 22, 23, 28),
                (28, 22, 28, 28),
            ]:
                c.line(a, b, d, e)
        if kind == "box":
            c.roundRect(2, 7, 28, 20, 2)
            c.line(2, 11, 30, 11)
            trace([(12, 7), (12, 3), (25, 3), (25, 7)])
            c.line(12, 11, 12, 23)
            c.circle(22, 19, 4.8)
            c.line(22, 14, 22, 24)
            c.line(17, 19, 27, 19)
            trace([(2, 15), (-1, 15), (-1, 20), (2, 20)])
            trace([(30, 15), (33, 15), (33, 20), (30, 20)])
        if kind == "pc":
            c.roundRect(3, 5, 26, 18, 1.5)
            trace([(3, 22), (0, 26), (32, 26), (29, 22)])
            trace([(7, 15), (11, 15), (14, 10), (18, 19), (21, 14), (25, 14)])
        c.restoreState()

    def chev(x, y):
        ln([(x, y - 3.8), (x + 4, y), (x, y + 3.8)], "#545F17", 1.2)

    rec(0, bot, W, 61, accent)
    for x, k, hd, sub in [
        (28, "mask", "Valved Mask", "Two one-way valves"),
        (172, "tube", "32 mm Hose", "Bench use only"),
        (302, "box", "Mixing Box", "Oxygen and flow"),
        (453, "pc", "Computer", "USB recording"),
    ]:
        icon(k, x, bot + 18, 0.79)
        txt(x + 33, bot + 28, hd, "T", 10.9, ink, -0.15)
        txt(x + 33, bot + 41, sub, "R", 8.1, ink, -0.08)
    for i in [153, 278, 430]:
        chev(i, bot + 30)
    # Time profile, price and QR
    a = bot + 61
    label(28, a + 27, "COMPARING RIDES", accent)
    txt(28, a + 53, "Five Minutes at Fixed Power", "T", 20.4, white, -0.45)
    lines(
        28,
        a + 72,
        [
            "The Pico 2 sends readings over USB. The computer uses",
            "the final two minutes to estimate average oxygen uptake.",
        ],
        9.35,
        13,
        gray,
        box=295,
    )
    left_x = 28
    w = 287
    ty = a + 101
    rec(left_x, ty, w * 0.6, 22, "#374247")
    rec(left_x + w * 0.6 + 1, ty, w * 0.4 - 1, 22, accent)
    txt(left_x + w * 0.3, ty + 14.6, "Let readings settle", "B", 8.7, white, anchor="center")
    txt(left_x + w * 0.8, ty + 14.6, "Average VO₂", "B", 8.7, ink, anchor="center")
    for i in range(6):
        x = left_x + w * i / 5
        ln([(x, ty + 23), (x, ty + 26)], "#809194", 0.65)
        txt(
            x,
            ty + 37,
            str(i) + " min" if i in [0, 3, 5] else str(i),
            "M",
            7.65,
            gray,
            anchor="left" if i == 0 else "right" if i == 5 else "center",
        )
    ln([(337, a + 19), (337, a + 142)], "#3C494C", 0.64)
    label(360, a + 27, "UK PARTS ESTIMATE", accent)
    txt(359, a + 57, "£197.52", "T", 31, white, -0.75)
    txt(360, a + 74, "£200 limit including VAT and delivery", "R", 9.2, gray, box=213)
    left = 360
    w2 = 207
    for idx, (label1, amt, col) in enumerate(
        [
            ("Box, sensors and testing", 156.63, accent),
            ("Mask assembly and delivery", 40.89, "#A0B5BE"),
            ("Remaining budget", 2.48, "#727F85"),
        ]
    ):
        rec(left, a + 87, amt / 200 * w2 - 0.7, 5.2, col)
        left += amt / 200 * w2
        rec(360, a + 105 + idx * 14.3, 5, 5, col)
        txt(371, a + 110 + idx * 14.3, label1, "R", 8.6, "#E3E9E9")
        txt(567, a + 110 + idx * 14.3, f"£{amt:.2f}", "M", 8.6, white, anchor="right")
    ln([(28, 765), (567, 765)], "#445052", 0.6)
    txt(28, 786, "Design Concept   /   Bench Testing Only", "T", 11.6, white, -0.05)
    lines(
        28,
        802,
        [
            "The breathing circuit needs an independent safety review before use.",
            "The renders show a proposed design. VO₂max accuracy remains untested.",
        ],
        8.6,
        12,
        gray,
        box=345,
    )
    txt(499, 796, "Build Plan", "T", 11, accent, anchor="right")
    txt(499, 811, "View on GitHub", "M", 7.6, gray, anchor="right")
    rectlink(390, 778, 115, 42)
    qr(514, 776, 53, PLAN)
    c.showPage()
    c.save()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--font-dir",
        type=Path,
        default=Path.home() / "Library/Fonts",
        help="Directory containing the six TrueType fonts listed in README.md",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=HERE.parent / "VO2MAX-3000.pdf",
        help="PDF to write (default: media/VO2MAX-3000.pdf)",
    )
    args = parser.parse_args()
    missing = [name for name in FONTS.values() if not (args.font_dir / name).is_file()]
    if missing:
        parser.error(
            f"Missing fonts in {args.font_dir}: {', '.join(missing)}. See {HERE / 'README.md'}"
        )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    draw_sheet(args.output, args.font_dir)
    print(args.output)


if __name__ == "__main__":
    main()
