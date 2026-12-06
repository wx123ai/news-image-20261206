#!/usr/bin/env python3
"""Build the Dec 6 2026 front page: THE DAILY GLOBE, one 1024x1024 PNG.

Draws a newspaper page from ten verified news stories of Sunday,
6 December 2026. Runs on Pillow at build time only. The drawing is
pure arithmetic on fixed inputs, so every run produces the same bytes.
"""
from PIL import Image, ImageDraw, ImageFont

PAGE = (1024, 1024)
BG = (247, 242, 231)
INK = (18, 18, 18)
ACCENT = (178, 34, 34)
MUTED = (90, 86, 78)
LINE = (60, 58, 52)
SKY = (214, 230, 242)
SEA = (52, 110, 150)
FAINT = (200, 194, 180)

FONTS = {
    "serif_b": "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",
    "serif": "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
    "sans_b": "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "sans": "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
}


def load(name, size):
    return ImageFont.truetype(FONTS[name], size)


def fit_lines(d, text, fnt, width):
    """Split text into lines that each fit inside width pixels."""
    out, cur = [], ""
    for word in text.split():
        cand = f"{cur} {word}".strip()
        if d.textlength(cand, font=fnt) <= width:
            cur = cand
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    for ln in out:
        assert d.textlength(ln, font=fnt) <= width, f"too wide: {ln!r}"
    return out


def para(d, lines, x, y, fnt, color, gap):
    for ln in lines:
        d.text((x, y), ln, font=fnt, fill=color)
        y += gap
    return y


def rule(d, x0, x1, y, w=1):
    d.line([(x0, y), (x1, y)], fill=LINE, width=w)


def masthead(d, w):
    m = 34
    r = w - m
    title = load("serif_b", 60)
    text = "THE DAILY GLOBE"
    tw = d.textlength(text, font=title)
    d.text(((w - tw) / 2, 26), text, font=title, fill=INK)
    rule(d, m, r, 100, 3)
    rule(d, m, r, 106)
    date = load("sans_b", 20)
    stamp = "SUNDAY, 6 DECEMBER 2026"
    dw = d.textlength(stamp, font=date)
    d.text(((w - dw) / 2, 118), stamp, font=date, fill=ACCENT)
    tag = load("sans", 14)
    motto = "ONE DAY  ·  ONE PAGE  ·  THE WORLD"
    mw = d.textlength(motto, font=tag)
    d.text(((w - mw) / 2, 146), motto, font=tag, fill=MUTED)


def ticker(d, w):
    m = 34
    r = w - m
    y = 172
    d.rectangle([m, y, r, y + 32], fill=INK)
    fnt = load("sans_b", 15)
    line = ("F-16 DOWN IN HORMUZ  •  RIYADH MISSILE DOWNED  •  "
            "REKO DIQ SIEGE ENDS  •  FUJIAN FIRE KILLS 26")
    assert d.textlength(line, font=fnt) <= r - m - 16, "ticker too wide"
    d.text((m + 8, y + 8), line, font=fnt, fill=BG)


def lead_story(d, w):
    m = 34
    r = w - m
    y = 220
    col_w = 560
    head = load("serif_b", 38)
    lines = fit_lines(d, "F-16 down in Hormuz; drone boat saves pilot",
                      head, col_w)
    y = para(d, lines, m, y, head, INK, 44)
    deck = load("serif", 19)
    body = ("A US fighter went down near the Strait of Hormuz; "
            "an unmanned boat picked the pilot up.")
    y = para(d, fit_lines(d, body, deck, col_w), m, y + 8, deck, INK, 25)
    credit = load("sans", 13)
    d.text((m, y + 10), "Reported by US officials and wire services.",
           font=credit, fill=MUTED)
    return y


def lead_art(d, w):
    m = 34
    r = w - m
    x0, y0, x1, y1 = m + 560 + 24, 220, r, 388
    d.rectangle([x0, y0, x1, y1], fill=SKY, outline=LINE, width=2)
    d.rectangle([x0, y1 - 52, x1, y1], fill=SEA)
    for wx in range(x0 + 10, x1 - 12, 28):
        d.arc([wx, y1 - 46, wx + 24, y1 - 32], start=200, end=340,
              fill=BG, width=2)
    # banking jet, top left of the panel
    jx, jy = x0 + 36, y0 + 30
    d.polygon([(jx, jy + 8), (jx + 92, jy + 20), (jx + 92, jy + 28),
               (jx, jy + 24)], fill=INK)
    d.polygon([(jx + 92, jy + 20), (jx + 122, jy + 24), (jx + 92, jy + 28)],
              fill=INK)
    d.polygon([(jx + 28, jy + 24), (jx + 42, jy + 42), (jx + 56, jy + 24)],
              fill=INK)
    # dashed descent from the jet to the water
    for i in range(7):
        px = jx + 92 - i * 10
        py = jy + 32 + i * 12
        d.line([(px, py), (px - 6, py + 8)], fill=ACCENT, width=2)
    # unmanned rescue boat on the sea
    bx, by = x0 + 176, y1 - 46
    d.polygon([(bx, by), (bx + 96, by), (bx + 84, by + 16), (bx + 12, by + 16)],
              fill=(240, 240, 240), outline=INK, width=2)
    d.rectangle([bx + 38, by - 14, bx + 58, by], fill=INK)
    d.line([(bx + 48, by - 14), (bx + 48, by - 26)], fill=INK, width=2)
    d.ellipse([bx + 44, by - 30, bx + 52, by - 22], fill=ACCENT)
    lab = load("sans_b", 12)
    d.text((x0 + 8, y0 + 6), "STRAIT OF HORMUZ", font=lab, fill=INK)


STORIES = [
    {"kick": "RIYADH",
     "head": "Saudi coalition downs a Houthi missile bound for Riyadh",
     "body": "Air defences also shot down a drone; the coalition then "
             "vowed a 'decisive' response against the Houthis."},
    {"kick": "PAKISTAN",
     "head": "Gunmen storm the Reko Diq mine; 8 killed, hostages freed",
     "body": "Militants seized the Barrick copper-gold site in "
             "Balochistan; 8 dead, including an Australian and two "
             "South Africans."},
    {"kick": "CHINA",
     "head": "Tunnel fire in Fujian kills 26, the deadliest in years",
     "body": "A truck caught fire in the Jikeng Tunnel late on Friday; "
             "most of the dead were bus passengers trapped behind it."},
    {"kick": "UNITED STATES",
     "head": "Trump defends his foreign policy at the Reagan Library",
     "body": "He touted the Venezuela takeover and the Iran strikes, and "
             "compared his record to Reagan's, weeks after midterm losses."},
    {"kick": "UNITED STATES",
     "head": "ICE agent shoots a man in Texas; accounts clash",
     "body": "Police say the man was hit in the torso and is critical; "
             "ICE says he was shot in the shoulder and is stable."},
    {"kick": "MIDDLE EAST",
     "head": "Gaza floods swamp tent camps as winter bites",
     "body": "Heavy rain has flooded more than 100,000 tents; aid groups "
             "warn of disease as meningitis cases rise."},
]

ALSO = [
    ("Trump names Mike Waltz as press secretary",
     "The UN ambassador starts on Jan 1, the third press secretary "
     "of the second term."),
    ("Court clears Fort Hood firing-squad execution",
     "The Supreme Court refused to halt Nidal Hasan's execution, "
     "set for Saturday at Fort Hood."),
    ("Huang got White House guidance before testifying",
     "Nvidia's chief was told to weigh security concerns before his "
     "House testimony, transcripts show."),
]


def story_grid(d, w):
    m = 34
    r = w - m
    cw = (r - m - 2 * 14) // 3
    ch = 168
    y0 = 420
    kick = load("sans_b", 13)
    head = load("serif_b", 20)
    body = load("serif", 14)
    for i, s in enumerate(STORIES):
        row, col = divmod(i, 3)
        x = m + col * (cw + 14)
        y = y0 + row * (ch + 12)
        d.text((x, y), s["kick"], font=kick, fill=ACCENT)
        y = para(d, fit_lines(d, s["head"], head, cw), x, y + 20,
                 head, INK, 24)
        para(d, fit_lines(d, s["body"], body, cw), x, y + 4, body, INK, 18)
        if col < 2:
            d.line([(x + cw + 7, y0 + row * (ch + 12) + 4),
                    (x + cw + 7, y0 + row * (ch + 12) + ch - 8)],
                   fill=FAINT, width=1)
    rule(d, m, r, 768, 2)


def also_today(d, w):
    m = 34
    r = w - m
    cw = (r - m - 2 * 14) // 3
    y = 784
    d.text((m, y), "ALSO TODAY", font=load("sans_b", 16), fill=ACCENT)
    head = load("serif_b", 17)
    body = load("serif", 13)
    for i, (hd, bd) in enumerate(ALSO):
        x = m + i * (cw + 14)
        y2 = para(d, fit_lines(d, hd, head, cw), x, y + 26, head, INK, 21)
        para(d, fit_lines(d, bd, body, cw), x, y2 + 2, body, MUTED, 17)


def footer(d, w):
    m = 34
    r = w - m
    rule(d, m, r, 948)
    fnt = load("sans", 12)
    line = ("All ten stories appear in 6 December 2026 reporting.  "
            "Full sources: SOURCES.md")
    fw = d.textlength(line, font=fnt)
    d.text(((w - fw) / 2, 958), line, font=fnt, fill=MUTED)
    line2 = "THE DAILY GLOBE  ·  6 DECEMBER 2026"
    fw2 = d.textlength(line2, font=fnt)
    d.text(((w - fw2) / 2, 980), line2, font=fnt, fill=MUTED)


def build():
    img = Image.new("RGB", PAGE, BG)
    d = ImageDraw.Draw(img)
    masthead(d, PAGE[0])
    ticker(d, PAGE[0])
    lead_story(d, PAGE[0])
    lead_art(d, PAGE[0])
    rule(d, 34, PAGE[0] - 34, 404, 2)
    story_grid(d, PAGE[0])
    also_today(d, PAGE[0])
    footer(d, PAGE[0])
    img.save("entry.png", format="PNG", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    build()
