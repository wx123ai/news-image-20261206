#!/usr/bin/env python3
"""Render the Dec 6 2026 newspaper front page to entry.png (1024x1024).

Own design, written from scratch for this entry. Pillow only, build-time.
No network, no randomness, no clock: the output is fully deterministic.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 231)
INK = (18, 18, 18)
RED = (178, 34, 34)
GREY = (90, 86, 78)
RULE = (60, 58, 52)
BLUE = (38, 84, 138)
SKY = (214, 230, 242)
SEA = (52, 110, 150)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; asserts every line fits max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    for ln in lines:
        assert draw.textlength(ln, font=fnt) <= max_w, f"line too wide: {ln!r}"
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    m = 36  # margin
    right = W - m

    # ---- Masthead ----
    title_f = font(SERIF_B, 62)
    title = "THE DAILY GLOBE"
    tw = d.textlength(title, font=title_f)
    d.text(((W - tw) / 2, 22), title, font=title_f, fill=INK)
    d.line([(m, 100), (right, 100)], fill=RULE, width=3)
    d.line([(m, 106), (right, 106)], fill=RULE, width=1)
    date_f = font(SANS_B, 20)
    date = "SUNDAY, 6 DECEMBER 2026"
    dw = d.textlength(date, font=date_f)
    d.text(((W - dw) / 2, 116), date, font=date_f, fill=RED)
    sub_f = font(SANS, 14)
    sub = "ONE DAY  ·  ONE PAGE  ·  THE WORLD"
    sw = d.textlength(sub, font=sub_f)
    d.text(((W - sw) / 2, 144), sub, font=sub_f, fill=GREY)

    # ---- Ticker ----
    ty = 172
    d.rectangle([m, ty, right, ty + 30], fill=INK)
    tick_f = font(SANS_B, 15)
    ticker = "F-16 DOWN IN HORMUZ  •  RIYADH MISSILE DOWNED  •  REKO DIQ SIEGE ENDS  •  FUJIAN FIRE KILLS 26"
    assert d.textlength(ticker, font=tick_f) <= right - m - 16, "ticker too wide"
    d.text((m + 8, ty + 7), ticker, font=tick_f, fill=PAPER)

    # ---- Lead story ----
    ly = 218
    lead_w = 560
    lead_head_f = font(SERIF_B, 40)
    head = "F-16 down in Hormuz; drone boat saves pilot"
    hl = wrap(d, head, lead_head_f, lead_w)
    y = draw_lines(d, hl, m, ly, lead_head_f, INK, 46)
    deck_f = font(SERIF, 19)
    deck = ("A US fighter went down near the Strait of Hormuz; "
            "an unmanned boat picked the pilot up.")
    y = draw_lines(d, wrap(d, deck, deck_f, lead_w), m, y + 8, deck_f, INK, 25)

    # Lead illustration: sky, sea, jet, drone boat, dashed rescue path
    ix0, iy0, ix1, iy1 = m + lead_w + 24, ly, right, ly + 168
    d.rectangle([ix0, iy0, ix1, iy1], fill=SKY, outline=RULE, width=2)
    # sea
    d.rectangle([ix0, iy1 - 52, ix1, iy1], fill=SEA)
    for wx in range(ix0 + 8, ix1 - 10, 26):
        d.arc([wx, iy1 - 44, wx + 22, iy1 - 30], start=200, end=340, fill=PAPER, width=2)
    # jet (top left, banking down)
    jx, jy = ix0 + 40, iy0 + 34
    d.polygon([(jx, jy + 10), (jx + 96, jy + 22), (jx + 96, jy + 30), (jx, jy + 26)],
              fill=INK)
    d.polygon([(jx + 96, jy + 22), (jx + 128, jy + 26), (jx + 96, jy + 30)], fill=INK)
    d.polygon([(jx + 30, jy + 26), (jx + 44, jy + 44), (jx + 58, jy + 26)], fill=INK)
    # dashed path from jet down to the boat
    for i in range(7):
        x0 = jx + 96 - i * 10
        y0 = jy + 34 + i * 12
        d.line([(x0, y0), (x0 - 6, y0 + 8)], fill=RED, width=2)
    # drone boat on the sea
    bx, by = ix0 + 176, iy1 - 46
    d.polygon([(bx, by), (bx + 96, by), (bx + 84, by + 16), (bx + 12, by + 16)],
              fill=(240, 240, 240), outline=INK, width=2)
    d.rectangle([bx + 38, by - 14, bx + 58, by], fill=INK)
    d.line([(bx + 48, by - 14), (bx + 48, by - 26)], fill=INK, width=2)
    d.ellipse([bx + 44, by - 30, bx + 52, by - 22], fill=RED)
    lab_f = font(SANS_B, 12)
    d.text((ix0 + 8, iy0 + 6), "STRAIT OF HORMUZ", font=lab_f, fill=INK)
    d.line([(m, 402), (right, 402)], fill=RULE, width=2)

    # ---- Six cards, 2 rows x 3 cols ----
    cards = [
        ("RIYADH", "Saudi coalition downs a Houthi missile bound for Riyadh",
         "Air defences also shot down a drone; the coalition then vowed a 'decisive' response against the Houthis."),
        ("PAKISTAN", "Gunmen storm the Reko Diq mine; 8 killed, hostages freed",
         "Militants seized the Barrick copper-gold site in Balochistan; 8 dead, including an Australian and two South Africans."),
        ("CHINA", "Tunnel fire in Fujian kills 26, the deadliest in years",
         "A truck caught fire in the Jikeng Tunnel late on Friday; most of the dead were bus passengers trapped behind it."),
        ("UNITED STATES", "Trump defends his foreign policy at the Reagan Library",
         "He touted the Venezuela takeover and the Iran strikes, and compared his record to Reagan's, weeks after midterm losses."),
        ("UNITED STATES", "ICE agent shoots a man in Texas; accounts clash",
         "Police say the man was hit in the torso and is critical; ICE says he was shot in the shoulder and is stable."),
        ("MIDDLE EAST", "Gaza floods swamp tent camps as winter bites",
         "Heavy rain has flooded more than 100,000 tents; aid groups warn of disease as meningitis cases rise."),
    ]
    cw = (right - m - 2 * 14) // 3
    ch = 168
    card_y0 = 418
    kick_f = font(SANS_B, 13)
    chead_f = font(SERIF_B, 20)
    cbody_f = font(SERIF, 14)
    for i, (kick, hd, body) in enumerate(cards):
        row, col = divmod(i, 3)
        x = m + col * (cw + 14)
        y = card_y0 + row * (ch + 12)
        d.text((x, y), kick, font=kick_f, fill=RED)
        y = draw_lines(d, wrap(d, hd, chead_f, cw), x, y + 20, chead_f, INK, 24)
        draw_lines(d, wrap(d, body, cbody_f, cw), x, y + 4, cbody_f, INK, 18)
        if col < 2:
            d.line([(x + cw + 7, y - 4), (x + cw + 7, card_y0 + row * (ch + 12) + ch - 8)],
                   fill=(200, 194, 180), width=1)
    d.line([(m, 766), (right, 766)], fill=RULE, width=2)

    # ---- Also today ----
    ay = 782
    d.text((m, ay), "ALSO TODAY", font=font(SANS_B, 16), fill=RED)
    also = [
        ("Trump names Mike Waltz as press secretary",
         "The UN ambassador starts on Jan 1, the third press secretary of the second term."),
        ("Court clears Fort Hood firing-squad execution",
         "The Supreme Court refused to halt Nidal Hasan's execution, set for Saturday at Fort Hood."),
        ("Huang got White House guidance before testifying",
         "Nvidia's chief was told to weigh security concerns before his House testimony, transcripts show."),
    ]
    ahead_f = font(SERIF_B, 17)
    abody_f = font(SERIF, 13)
    for i, (hd, body) in enumerate(also):
        x = m + i * (cw + 14)
        y = draw_lines(d, wrap(d, hd, ahead_f, cw), x, ay + 26, ahead_f, INK, 21)
        draw_lines(d, wrap(d, body, abody_f, cw), x, y + 2, abody_f, GREY, 17)

    # ---- Footer ----
    d.line([(m, 946), (right, 946)], fill=RULE, width=1)
    foot_f = font(SANS, 12)
    foot = "All ten stories appear in 6 December 2026 reporting.  Full sources: SOURCES.md"
    fw = d.textlength(foot, font=foot_f)
    d.text(((W - fw) / 2, 956), foot, font=foot_f, fill=GREY)
    foot2 = "THE DAILY GLOBE  ·  6 DECEMBER 2026"
    fw2 = d.textlength(foot2, font=foot_f)
    d.text(((W - fw2) / 2, 978), foot2, font=foot_f, fill=GREY)

    img.save("entry.png", format="PNG", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
