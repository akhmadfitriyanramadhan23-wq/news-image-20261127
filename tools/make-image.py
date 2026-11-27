#!/usr/bin/env python3
"""The World Today — front page for Friday 27 November 2026.

A single 1024x1024 PNG newspaper page with 35 stories, each first
reported on 27 November 2026: three leads, ten more stories, twenty-two
briefs, plus a timeline, the day in numbers, a numbered world map and a
DATE CHECK box for the big 25–26 November stories that other round-ups
wrongly present as today's news.

PIL only. Fully deterministic: no clock, no network, no randomness.
Run `python3 tools/make-image.py` — it writes ../entry.png.
See NEWS.md (kept out of the repository) for the sources.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent.parent
OUT = HERE / "entry.png"

W, H = 1024, 1024
M = 32                      # side margin
CW = W - 2 * M              # content width
HW = (CW - 24) // 2         # half-column width

PAPER = (247, 242, 231)
INK = (17, 17, 17)
RED = (158, 27, 27)
GREY = (85, 85, 85)
SEA = (222, 232, 238)
LAND = (168, 178, 150)
NAVY = (38, 52, 74)
PANEL = (232, 226, 210)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

_fonts = {}


def font(path, size):
    if (path, size) not in _fonts:
        _fonts[(path, size)] = ImageFont.truetype(path, size)
    return _fonts[(path, size)]


def wrap(text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if fnt.getlength(trial) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# ------------------------------------------------------------------ stories
WHEN = [
    ("03:41", "Depardieu ruling reported"),
    ("05:16", "India SC PMLA ruling"),
    ("07:01", "ONS migration figures"),
    ("10:00", "NZ final count due"),
]

LEAD1_DECK = (
    "Net migration to the UK fell to 77,000 in the year to June 2026 — "
    "the lowest this century outside the pandemic. Asylum claims fell too."
)

LEAD2_DECK = (
    "Final count due this afternoon: about 400,000 special votes decide "
    "whether Luxon's coalition keeps its 67-of-131 majority."
)

LEAD3_DECK = (
    "Gukesh's Rio de Janeiro surprise, Sindarov's six-second escape: "
    "60 moves, scores level 1.5-1.5. Rest day today, Game 4 Saturday."
)

NUMBERS = [
    ("MIGRATION", "77,000 - UK, yr to Jun"),
    ("SPECIAL VOTES", "~400,000 - NZ count"),
    ("CHESS MOVES", "60 - Game 3 draw"),
    ("HOMES DARK", "500,000+ - US storm"),
    ("INDIA SCHEME", "Rs 11,000 cr"),
    ("SCHOOLKIDS", "16 killed - Gaza, Nov"),
    ("BLACK FRIDAY", "Today - UK sales"),
    ("MEGA MILLIONS", "$673m jackpot"),
]

SECOND = [
    "India SC: PMLA attachment needs a judicial member on the bench.",
    "India SC quashes Anand Mohan's early release; Bihar move illegal.",
    "Depardieu to stand trial for alleged rape of actress in 2018.",
    "Trump demands probe into 'fake' GDP after growth revised to 4.3%.",
    "India cabinet approves Rs 11,000-crore equipment scheme.",
    "China's drones are reshaping Asia's militaries.",
    "Schools in Germany and Denmark get bomb threats by email.",
    "Pope Francis diaries reveal visions of the devil, 2-year crisis.",
    "China sentences an official to death for spying.",
    "Solomon Islands may swap China pact for Australia treaty.",
]

BRIEFS = [
    "Black Friday today; half of deals no cheaper, Consumer NZ finds.",
    "Thanksgiving storm: 500,000+ homes dark; Macy's parade postponed.",
    "Pant plays NZ club match as 'Stan Stan', hits 128.",
    "Calvert-Lewin signs new Leeds deal to 2029.",
    "Fury: boxing chiefs assess mental health before fight.",
    "NHS flu surge; admissions spike, vaccinate now.",
    "~1m young Britons NEET, still stubbornly high.",
    "Tommy Robinson charged over phone PIN at Heathrow.",
    "Diana Award in administration; William 'sad'.",
    "Claude now turns artifacts into apps (Anthropic).",
    "Giant planet may lurk beyond Neptune, new evidence.",
    "Ferrari boss sets Hamilton, Leclerc target after clash.",
    "Australia braces for a severe bushfire season.",
    "Sydney battles a fire-ant outbreak.",
    "Iran singer Ahmadi gets 74 lashes for show sans hijab.",
    "Gunmen seize Cartagena supermarket; dozens held.",
    "Russia accuses Estonia of hostile actions.",
    "US Army detonates toxic explosives in Iowa.",
    "Saudi Jazan refinery attack kills Nepali worker.",
    "16 schoolchildren killed in Gaza this month.",
    "Barrett to captain All Blacks first time vs England.",
    "India: Congress slams 'super-tainted' majority bid.",
]

NOT_TODAY = [
    "Kuwait: 2 Italians killed in drone strike - 26 Nov",
    "Gaza: Hamas weighs reply as Israel kills 10 - 26 Nov",
    "Trump tells Putin to 'pull back' - 26 Nov",
    "Zelenskyy warns of grid attack - 26 Nov",
    "US tariffs on EU, China, 14 partners - 25 Nov",
    "Poundland in administration - 26 Nov",
    "Norse Atlantic halts all flights - 26 Nov",
    "Andy Taylor dies, 65 - 23 Nov (announced 25 Nov)",
]

PLACES = [
    ("1", "LONDON", 455, 12),
    ("2", "WELLINGTON", 875, 55),
    ("3", "GENEVA", 495, 20),
    ("4", "NEW DELHI", 680, 26),
    ("5", "WASHINGTON", 255, 28),
    ("6", "BEIJING", 790, 20),
    ("7", "CANBERRA", 845, 54),
]


# ------------------------------------------------------------------ drawing
class FrontPage:
    def __init__(self):
        self.img = Image.new("RGB", (W, H), PAPER)
        self.d = ImageDraw.Draw(self.img)
        self.y = 16
        self.d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=1)
        self.d.rectangle([15, 15, W - 16, H - 16], outline=INK, width=1)

    def rule(self, weight=1, colour=INK):
        self.d.line([(M, self.y), (W - M, self.y)], fill=colour, width=weight)

    def space(self, px):
        self.y += px

    def center(self, text, path, size, colour=INK):
        f = font(path, size)
        x = (W - self.d.textlength(text, font=f)) / 2
        self.d.text((x, self.y), text, font=f, fill=colour)
        self.y += int(size * 1.05)

    def head(self, text, size=14):
        self.d.text((M, self.y), text, font=font(SANS, size), fill=INK)
        self.y += size + 4

    def body(self, text, path, size, width, x=M, leading=None):
        f = font(path, size)
        step = leading if leading is not None else int(size * 1.3)
        for ln in wrap(text, f, width):
            self.d.text((x, self.y), ln, font=f, fill=INK)
            self.y += step


def migration_panel(d, x0, top, w, h):
    """Big 77,000 with a falling arrow."""
    d.rectangle([x0, top, x0 + w, top + h], fill=PANEL, outline=INK, width=1)
    d.text((x0 + 14, top + 6), "77,000", font=font(SERIF, 30), fill=RED)
    ax = x0 + 200
    d.line([(ax, top + 10), (ax, top + h - 12)], fill=RED, width=4)
    d.polygon([(ax - 8, top + h - 18), (ax + 8, top + h - 18),
               (ax, top + h - 6)], fill=RED)
    tx = x0 + 230
    d.text((tx, top + 5), "NET MIGRATION, YEAR TO JUNE 2026",
           font=font(SANS, 12), fill=INK)
    d.text((tx, top + 24), "LOWEST SINCE 1997 - ASYLUM CLAIMS ALSO FALL",
           font=font(SANS_R, 11), fill=GREY)


def ballot_panel(d, x0, y0, w, h):
    """Ballot box with a ticked slip."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=PANEL, outline=INK, width=1)
    d.text((x0 + 8, y0 + 3), "400,000 SPECIAL VOTES",
           font=font(SANS, 10), fill=RED)
    bx, by = x0 + 18, y0 + 20
    d.rectangle([bx, by, bx + 52, by + 18], fill=(250, 246, 236),
                outline=INK, width=1)
    d.line([(bx + 14, by + 1), (bx + 38, by + 1)], fill=INK, width=2)
    d.rectangle([bx + 62, by - 8, bx + 96, by + 10],
                fill=(255, 255, 255), outline=INK, width=1)
    d.line([(bx + 68, by + 1), (bx + 74, by + 7), (bx + 90, by - 5)],
           fill=RED, width=2)


def chess_panel(d, x0, y0, w, h):
    """One chess rank and the match score."""
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=PANEL, outline=INK, width=1)
    for i in range(8):
        fill = INK if i % 2 == 0 else (255, 255, 255)
        d.rectangle([x0 + 10 + i * 16, y0 + 8, x0 + 24 + i * 16, y0 + 24],
                    fill=fill, outline=INK, width=1)
    d.text((x0 + 150, y0 + 4), "60 MOVES - DRAW",
           font=font(SANS, 11), fill=INK)
    d.text((x0 + 150, y0 + 22), "SCORE 1.5-1.5",
           font=font(SANS, 11), fill=RED)


def second_lead(pg, x, tag, head1, head2, deck, panel):
    """One of the two smaller lead columns; returns its bottom y."""
    d = pg.d
    top = pg.y
    d.text((x, top), tag, font=font(SANS, 12), fill=RED)
    hf = font(SERIF, 21)
    d.text((x, top + 15), head1, font=hf, fill=INK)
    d.text((x, top + 38), head2, font=hf, fill=INK)
    yy = top + 65
    f = font(SANS_R, 12)
    for ln in wrap(deck, f, HW):
        d.text((x, yy), ln, font=f, fill=INK)
        yy += 14
    panel(d, x, yy + 3, HW, 44)
    return yy + 3 + 44


def build():
    pg = FrontPage()
    d = pg.d

    # masthead
    pg.center("THE WORLD TODAY", SERIF, 52)
    pg.center("FRIDAY,  27  NOVEMBER  2026", SANS, 18)
    pg.space(6)
    pg.center("THE DAY'S WORLD NEWS - ONE PAGE  •  35 STORIES, EACH FIRST REPORTED TODAY",
              SANS_R, 11, GREY)
    pg.space(5)
    pg.rule(3, RED)
    pg.space(4)
    pg.rule(1)
    pg.space(6)

    # timeline
    lab = "THE DAY IN TIME (WIB) - "
    lf = font(SANS, 11)
    d.text((M, pg.y), lab, font=lf, fill=RED)
    tx = M + d.textlength(lab, font=lf)
    bits = "  •  ".join("%s %s" % (t, what) for t, what in WHEN)
    d.text((tx, pg.y), bits, font=font(SANS_R, 11), fill=INK)
    pg.space(17)
    pg.rule(1)
    pg.space(6)

    # lead 1: migration
    d.text((M, pg.y), "MIGRATION  •  LEAD STORY", font=font(SANS, 12), fill=RED)
    pg.space(15)
    d.text((M, pg.y), "MIGRATION AT ITS LOWEST SINCE 1997",
           font=font(SERIF, 28), fill=INK)
    pg.space(31)
    pg.body(LEAD1_DECK, SERIF_R, 15, CW, leading=18)
    pg.space(3)
    migration_panel(d, M, pg.y, CW, 46)
    pg.space(49)
    d.text((M, pg.y),
           "ONS figures released just after midnight: 77,000 net migrants in the year to June 2026.",
           font=font(SANS_R, 10), fill=GREY)
    pg.space(13)
    pg.rule(1)
    pg.space(6)

    # leads 2 & 3
    col2 = M + HW + 24
    bottom = max(
        second_lead(pg, M, "ELECTION  •  NEW ZEALAND",
                    "NEW ZEALAND", "DECIDES TODAY", LEAD2_DECK, ballot_panel),
        second_lead(pg, col2, "SPORT  •  CHESS",
                    "CHESS STAYS", "LEVEL AT 1.5-1.5", LEAD3_DECK, chess_panel),
    )
    pg.y = bottom + 5
    pg.rule(1)
    pg.space(5)

    # the day in numbers
    pg.head("THE DAY IN NUMBERS", 13)
    seg = CW // 4
    for i, (name, val) in enumerate(NUMBERS):
        cx = M + (i % 4) * seg
        cy = pg.y + (i // 4) * 16
        kf = font(SANS, 12)
        d.text((cx, cy), name + " ", font=kf, fill=RED)
        d.text((cx + d.textlength(name + " ", font=kf), cy), val,
               font=font(SANS_R, 12), fill=INK)
    pg.space(34)
    d.text((M, pg.y),
           "US markets shut for Thanksgiving; the storm left 500,000+ homes dark. Black Friday sales open today.",
           font=font(SANS_R, 11), fill=GREY)
    pg.space(13)
    pg.rule(1)
    pg.space(5)

    # ten more
    pg.head("MORE OF THE DAY", 14)
    for i, item in enumerate(SECOND):
        sx = M + (i % 2) * (HW + 24)
        sy = pg.y + (i // 2) * 19
        nf = font(SANS, 13)
        num = str(i + 4)
        d.text((sx, sy), num, font=nf, fill=RED)
        nx = sx + d.textlength(num + "  ", font=nf)
        for ln in wrap(item, font(SANS_R, 12), HW - (nx - sx)):
            d.text((nx, sy), ln, font=font(SANS_R, 12), fill=INK)
            sy += 14
    pg.space(5 * 19 + 1)
    pg.rule(1)
    pg.space(5)

    # world map (rectangles, not blobs)
    pg.head("ON THE MAP", 14)
    mx0, my0 = M, pg.y
    mx1, my1 = W - M, pg.y + 62
    d.rectangle([mx0, my0, mx1, my1], fill=SEA, outline=INK, width=1)

    def land(x0, y0, x1, y1):
        d.rectangle([mx0 + x0, my0 + y0, mx0 + x1, my0 + y1], fill=LAND)

    land(60, 8, 330, 34)    # North America
    land(280, 40, 350, 58)  # South America
    land(470, 6, 530, 20)   # Europe
    land(480, 24, 550, 52)  # Africa
    land(560, 6, 860, 34)   # Asia
    land(820, 46, 890, 58)  # Australia
    for gx in range(mx0 + 80, mx1, 80):
        d.line([(gx, my0), (gx, my1)], fill=(200, 212, 220), width=1)
    for gy in range(my0 + 21, my1, 21):
        d.line([(mx0, gy), (mx1, gy)], fill=(200, 212, 220), width=1)
    for n, place, px, py in PLACES:
        cx, cy = mx0 + px, my0 + py
        d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=RED,
                  outline=(255, 255, 255), width=2)
        tf = font(SANS, 10)
        d.text((cx - d.textlength(n, font=tf) / 2, cy - 6), n,
               font=tf, fill=(255, 255, 255))
    pg.y = my1 + 3
    key = "  ".join("%s %s" % (n, p) for n, p, _, _ in PLACES)
    d.text((M, pg.y), key, font=font(SANS_R, 11), fill=GREY)
    pg.space(12)
    pg.rule(1)
    pg.space(5)

    # briefs
    pg.head("ALSO ON 27 NOVEMBER", 14)
    bf = font(SANS_R, 11)
    for i, item in enumerate(BRIEFS):
        bx = M + (i % 2) * (HW + 24)
        by = pg.y + (i // 2) * 12
        d.text((bx, by), "▪", font=bf, fill=RED)
        d.text((bx + 12, by), item, font=bf, fill=INK)
    pg.space(11 * 12 + 1)
    pg.rule(1)
    pg.space(5)

    # date check
    box_top = pg.y
    box_h = 78
    d.rectangle([M, box_top, W - M, box_top + box_h],
                fill=(238, 230, 214), outline=RED, width=2)
    d.text((M + 10, box_top + 5),
           "DATE CHECK - BIG STORIES THAT ARE NOT 27 NOVEMBER",
           font=font(SANS, 12), fill=RED)
    dcf = font(SANS_R, 11)
    for i, item in enumerate(NOT_TODAY):
        bx = M + 10 + (i % 2) * ((CW - 20) // 2)
        by = box_top + 22 + (i // 2) * 12
        d.text((bx, by), "✕  " + item, font=dcf, fill=INK)
    pg.y = box_top + box_h + 3
    pg.rule(1)
    pg.space(4)

    # footer
    pg.center("THE WORLD TODAY  •  FRIDAY 27 NOVEMBER 2026  •  SOURCES: REUTERS, AP, BBC, NYT, CHESS.COM",
              SANS, 11, GREY)
    print("final y:", pg.y, "canvas H:", H)
    assert pg.y <= H - 14, "overflow: y=%d > %d" % (pg.y, H)
    pg.img.save(OUT, format="PNG", optimize=True)
    print("saved", OUT, pg.img.size)


if __name__ == "__main__":
    build()
