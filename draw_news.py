"""Draw the 3 December 2026 world-news front page (1024x1024 PNG).

Original artwork, drawn with Pillow shapes and type only.
Stories are the day's widely reported headlines, checked 2026-12-03:
Kyiv drone strikes, Buffett's death, Kim's Beijing state visit, the
Mauritania migrant-boat capsizing, India's parliament bills, and the
US Epstein-files bill, plus a strip of smaller headlines.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
CREAM = (247, 242, 231)
INK = (24, 24, 28)
RED = (190, 30, 38)
NAVY = (22, 34, 64)
GOLD = (201, 150, 39)
TEAL = (13, 92, 99)
PAPER = (255, 253, 247)
GREY = (92, 92, 98)

SERIF_BLACK = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Black.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Bold.ttf"
SANS_BLACK = "/usr/share/fonts/truetype/noto/NotoSans-Black.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, fill, width, leading):
    x, y = xy
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, label, color):
    draw.rectangle([x, y + 2, x + 14, y + 20], fill=color)
    draw.text((x + 22, y), label, font=font(SANS_BLACK, 21), fill=color)


def drone(draw, cx, cy, s, color):
    draw.ellipse([cx - s, cy - s // 3, cx + s, cy + s // 3], fill=color)
    for dx, dy in ((-s, -s // 2), (s, -s // 2), (-s, s // 2), (s, s // 2)):
        draw.line([cx, cy, cx + dx, cy + dy], fill=color, width=4)
        draw.ellipse([cx + dx - 9, cy + dy - 4, cx + dx + 9, cy + dy + 4],
                     outline=color, width=3)


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 118], fill=INK)
    d.text((36, 14), "THE WORLD TODAY", font=font(SERIF_BLACK, 58), fill=PAPER)
    d.text((38, 80), "Thursday 3 December 2026", font=font(SANS_BOLD, 27), fill=GOLD)
    d.text((W - 36, 34), "3 DEC", font=font(SANS_BLACK, 44), fill=RED, anchor="ra")
    d.text((W - 36, 82), "2026", font=font(SANS_BOLD, 24), fill=PAPER, anchor="ra")

    # Lead story: Kyiv
    d.rectangle([28, 134, 996, 408], fill=NAVY)
    # skyline silhouette
    base = 408
    for x, w, h in [(560, 70, 150), (640, 54, 105), (702, 86, 180),
                    (796, 60, 120), (864, 92, 165)]:
        d.rectangle([x, base - h, x + w, base], fill=(12, 20, 42))
        for wy in range(base - h + 16, base - 14, 26):
            for wx in range(x + 10, x + w - 12, 20):
                d.rectangle([wx, wy, wx + 8, wy + 11], fill=(240, 196, 90))
    # opera dome
    d.pieslice([742, 196, 842, 292], 180, 360, fill=(12, 20, 42))
    d.rectangle([788, 178, 796, 210], fill=(12, 20, 42))
    # flames
    for cx, cy, r in [(640, 382, 26), (700, 392, 20), (900, 388, 24)]:
        d.polygon([(cx - r, base), (cx, cy - r), (cx + r, base)], fill=(232, 110, 30))
        d.polygon([(cx - r // 2, base), (cx, cy), (cx + r // 2, base)], fill=(250, 190, 60))
    drone(d, 660, 190, 34, (235, 238, 245))
    drone(d, 880, 160, 26, (235, 238, 245))
    drone(d, 790, 120 + 40, 20, (190, 200, 220))
    kicker(d, 52, 152, "UKRAINE", (255, 120, 120))
    d.text((52, 182), "KYIV UNDER", font=font(SERIF_BLACK, 66), fill=PAPER)
    d.text((52, 250), "FIRE", font=font(SERIF_BLACK, 66), fill=(255, 120, 120))
    text_block(d, (52, 326),
               "Drones hit the centre; German embassy damaged, "
               "at least 24 killed across Ukraine",
               font(SANS_BOLD, 25), (225, 230, 242), 545, 30)

    # Four panels
    panels = [
        # x, y, accent, kicker, headline, sub
        (28, 424, GOLD, "UNITED STATES", "BUFFETT DIES AT 96",
         "Tributes pour in for the \u201cOracle of Omaha\u201d"),
        (516, 424, RED, "CHINA \u00b7 NORTH KOREA", "KIM IN BEIJING",
         "First state visit; Xi and Kim pledge closer ties"),
        (28, 640, TEAL, "MAURITANIA", "BOAT TRAGEDY",
         "Hundreds feared dead in capsizing"),
        (516, 640, (176, 92, 20), "INDIA", "A BIGGER HOUSE",
         "Up to 850 seats, one-third for women"),
    ]
    pw, ph = 480, 200
    for x, y, accent, kick, head, sub in panels:
        d.rectangle([x, y, x + pw, y + ph], fill=PAPER)
        d.rectangle([x, y, x + pw, y + 8], fill=accent)
        kicker(d, x + 24, y + 22, kick, accent)
        size = 43
        while d.textlength(head, font=font(SERIF_BLACK, size)) > pw - 48 and size > 30:
            size -= 2
        d.text((x + 24, y + 52), head, font=font(SERIF_BLACK, size), fill=INK)
        text_block(d, (x + 24, y + 112), sub, font(SANS_BOLD, 27), GREY, pw - 170, 34)

    # panel icons, bottom-right corners
    # Buffett: rising chart ending in a candle dot
    pts = [(372, 596), (404, 578), (428, 586), (458, 552), (486, 560)]
    d.line(pts, fill=GOLD, width=6)
    d.ellipse([478, 552, 494, 568], fill=RED)
    # Kim: two flags
    d.rectangle([884, 560, 888, 612], fill=INK)
    d.rectangle([888, 560, 936, 586], fill=RED)
    d.rectangle([940, 560, 944, 612], fill=INK)
    d.rectangle([944, 560, 986, 586], fill=(30, 70, 160))
    d.rectangle([944, 570, 986, 576], fill=PAPER)
    # Boat: hull and waves
    d.polygon([(372, 812), (488, 812), (462, 838), (396, 838)], fill=TEAL)
    d.line([430, 812, 430, 776], fill=INK, width=5)
    d.polygon([(430, 776), (430, 806), (458, 806)], fill=PAPER, outline=TEAL)
    for wx in range(356, 500, 28):
        d.arc([wx, 838, wx + 28, 856], 0, 180, fill=TEAL, width=4)
    # India: parliament dome
    d.pieslice([896, 776, 972, 848], 180, 360, fill=(176, 92, 20))
    d.rectangle([884, 812, 984, 820], fill=(176, 92, 20))
    for cx in range(892, 980, 16):
        d.rectangle([cx, 820, cx + 6, 842], fill=(176, 92, 20))

    # Epstein strip
    d.rectangle([28, 850, 996, 940], fill=INK)
    kicker(d, 52, 862, "UNITED STATES", GOLD)
    d.text((52, 886), "EPSTEIN FILES BILL PASSES SENATE",
           font=font(SERIF_BLACK, 34), fill=PAPER)
    d.text((996 - 24, 896), "heads to Trump", font=font(SANS_BOLD, 26),
           fill=GOLD, anchor="ra")

    # Also strip
    d.text((36, 950),
           "ALSO:  Michael Caine tributes at 93  \u00b7  Chinese cuisine wins UNESCO status",
           font=font(SANS_BOLD, 22), fill=INK)
    d.text((36, 982),
           "EU boards suspected Russian \u201cshadow fleet\u201d tanker  \u00b7  Cape Town: 122 bodies probe",
           font=font(SANS_BOLD, 22), fill=INK)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
