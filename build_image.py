#!/usr/bin/env python3
"""Build entry.png for make.fun news-image-20261127.

Draws a one-page newspaper front page (1024x1024) with PIL only.
Deterministic: same input -> same bytes (PIL PNG is deterministic for
identical drawing calls). Run: python3 build_image.py

Layout: masthead + date banner, 1 lead + 9 featured boxes,
"World in brief" strip (20 one-liners), timeline strip, sources footer.
30 verified stories of Friday 27 November 2026 (see
news-image-20261127-prep.md). Claims are attributed ("said / claimed /
reported"); casualty figures use "at least".
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 232)
INK = (17, 17, 17)
RED = (178, 34, 34)
NAVY = (27, 58, 92)
GREY = (90, 86, 78)
LIGHT = (255, 255, 255)
RULE = (200, 192, 172)
GOLD = (255, 210, 120)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36  # margin

    # ---- top strip ----
    d.rectangle([0, 0, W, 8], fill=RED)
    d.text((M, 14), "WORLD NEWS  •  ONE DAY  •  ONE PAGE",
           font=font(SANS_B, 19), fill=INK)
    d.text((W - M - d.textlength("27 NOV 2026", font=font(SANS_B, 19)),
            14), "27 NOV 2026", font=font(SANS_B, 19), fill=INK)
    d.line([M, 42, W - M, 42], fill=INK, width=2)

    # ---- masthead ----
    title = "THE WORLD TODAY"
    tf = font(SERIF, 62)
    d.text(((W - d.textlength(title, font=tf)) / 2, 48), title,
           font=tf, fill=INK)
    d.line([M, 118, W - M, 118], fill=INK, width=3)

    # ---- date banner ----
    d.rectangle([M, 126, W - M, 166], fill=NAVY)
    date_txt = "FRIDAY, 27 NOVEMBER 2026"
    df = font(SANS_B, 32)
    d.text(((W - d.textlength(date_txt, font=df)) / 2, 133), date_txt,
           font=df, fill=LIGHT)
    stand = ("Thirty stories that defined the day — from Kuwait to Kyiv, "
             "Niamey to Wellington.")
    sf = font(SERIF_R, 19)
    d.text(((W - d.textlength(stand, font=sf)) / 2, 172), stand,
           font=sf, fill=GREY)

    # ---- lead story: Kuwait / Iran war ----
    y0 = 200
    d.rectangle([M, y0, W - M, y0 + 152], outline=INK, width=2)
    d.rectangle([M, y0, W - M, y0 + 30], fill=RED)
    d.text((M + 14, y0 + 4), "LEAD STORY  •  IRAN WAR",
           font=font(SANS_B, 18), fill=LIGHT)
    d.text((W - M - 14 - d.textlength("2 ITALIANS KILLED",
            font=font(SANS_B, 18)), y0 + 4), "2 ITALIANS KILLED",
           font=font(SANS_B, 18), fill=LIGHT)
    lx, ly = M + 14, y0 + 38
    lw = 620
    hl = font(SERIF, 29)
    ly = text_block(d, lx, ly, wrap(d, "Drone attack in Kuwait kills two "
           "Italians as Iran denies role", hl, lw), hl, INK, 34)
    body = ("Two Italian technicians were killed and two people wounded in a "
            "drone strike on an air-defence site. Syria and Saudi Arabia "
            "blame Iran; Iran denies it.")
    text_block(d, lx, ly + 4, wrap(d, body, font(SANS, 15), lw),
               font(SANS, 15), INK, 20)
    # ---- drone illustration (right of lead) ----
    ix0, iy0 = W - M - 268, y0 + 38
    ibox_h = 152 - 38 - 10
    d.rectangle([ix0, iy0, ix0 + 268, iy0 + ibox_h], fill=(232, 226, 208),
                outline=RULE, width=1)
    base = iy0 + ibox_h - 6
    # ground + facility blocks
    d.rectangle([ix0 + 12, base - 34, ix0 + 62, base], fill=NAVY)
    d.rectangle([ix0 + 70, base - 48, ix0 + 108, base], fill=(70, 90, 120))
    d.rectangle([ix0 + 116, base - 28, ix0 + 150, base], fill=NAVY)
    # radar mast
    d.line([ix0 + 200, base, ix0 + 200, iy0 + 22], fill=INK, width=3)
    d.ellipse([ix0 + 188, iy0 + 12, ix0 + 212, iy0 + 36], outline=INK, width=3)
    # impact burst
    cx, cy = ix0 + 88, iy0 + 34
    for dx, dy in [(0, 0), (12, -8), (-11, 6), (8, 12), (-8, -11)]:
        d.ellipse([cx + dx - 6, cy + dy - 6, cx + dx + 6, cy + dy + 6],
                  fill=RED)
    # drone, top right
    d.ellipse([ix0 + 228, iy0 + 12, ix0 + 242, iy0 + 26], fill=INK)
    d.line([ix0 + 218, iy0 + 19, ix0 + 252, iy0 + 19], fill=INK, width=3)

    # ---- featured grid: 3 cols x 3 rows ----
    gy = 360
    cell_w = (W - 2 * M - 16) // 2  # placeholder, replaced below
    cell_w = (W - 2 * M - 2 * 8) // 3
    cell_h = 118
    stories = [
        ("IRAN WAR  •  GULF OF OMAN", "US disables ship trying to run Iran blockade",
         "CENTCOM said it hit the Palau-flagged M/V Pacific Archer; crew "
         "unharmed. 15th vessel disabled since the blockade began.", "15TH SHIP"),
        ("WAR IN UKRAINE  •  KYIV", "Zelenskyy warns of new Russian mass strike",
         "Overnight missiles on Kyiv wounded seven. Trump said he pressed "
         "Putin to pull back; Zelenskyy called it 'strange' to call Putin "
         "a friend.", "KYIV HIT"),
        ("EUROPE  •  BRUSSELS", "EU leaders fail to agree €45bn Ukraine loan",
         "After 12+ hours, no deal on the €45bn loan for 2027 nor the "
         "2028–2034 budget; revisit in December. 24 of 27 backed it.", "€45BN"),
        ("WEATHER  •  UNITED STATES", "Thanksgiving storms leave nearly 1m without power",
         "Storms cut power to nearly a million US homes and businesses. "
         "Macy's parade postponed; 2,000+ flights delayed, 400+ "
         "cancelled.", "~1M OUT"),
        ("AFRICA  •  NIGER", "At least 13 Niger soldiers killed in Sanam attack",
         "Gunmen hit a National Guard compound near the Mali border; 20 "
         "wounded. The ministry called it a terrorist attack.", "AT LEAST 13"),
        ("POLITICS  •  NEW ZEALAND", "NZ coalition falls one seat short of majority",
         "Final results: the National-led coalition has 65 of 130 seats. "
         "PM Luxon must negotiate with centrist Opportunity or risk a "
         "new vote.", "65 / 130"),
        ("TECH  •  FRANCE", "AFP takes platform offline after cyberattack",
         "AFP took its Forum platform offline after an attack that began "
         "at 00:30 GMT. France faces unprecedented threats.", "00:30 GMT"),
        ("POLITICS  •  BANGLADESH", "Hasina sets 16 Dec return to Bangladesh",
         "Ousted PM, 79, sentenced to death in absentia, says she will "
         "return on Victory Day. Dhaka says she would be arrested at "
         "once.", "16 DEC"),
        ("ECONOMY  •  ARGENTINA", "Argentina bars central bank from printing money",
         "Deputies gave final approval: the bank's job is the currency's "
         "value, not funding spending — after 200%+ inflation in 2023.", "200%+"),
    ]
    for i, (kick, head, body, chip) in enumerate(stories):
        cx0 = M + (i % 3) * (cell_w + 8)
        cy0 = gy + (i // 3) * (cell_h + 8)
        d.rectangle([cx0, cy0, cx0 + cell_w, cy0 + cell_h],
                    outline=INK, width=2)
        d.text((cx0 + 10, cy0 + 6), kick, font=font(SANS_B, 11), fill=RED)
        d.text((cx0 + cell_w - 10 - d.textlength(chip, font=font(SANS_B, 11)),
                cy0 + 6), chip, font=font(SANS_B, 11), fill=NAVY)
        hl = font(SERIF, 17)
        hlines = wrap(d, head, hl, cell_w - 20)
        hy = cy0 + 26
        hy = text_block(d, cx0 + 10, hy, hlines, hl, INK, 20)
        text_block(d, cx0 + 10, hy + 2,
                   wrap(d, body, font(SANS, 12), cell_w - 20),
                   font(SANS, 12), INK, 14)

    # ---- World in brief ----
    by = gy + 3 * cell_h + 2 * 8 + 8  # 730
    d.rectangle([M, by, W - M, by + 26], fill=NAVY)
    d.text((M + 12, by + 4), "WORLD IN BRIEF  •  20 MORE STORIES OF 27 NOVEMBER",
           font=font(SANS_B, 15), fill=GOLD)
    brief = [
        "Samra, West Bank: Israeli forces demolish ~50 structures.",
        "Pakistan & Turkey pledge support for Saudi Arabia.",
        "Lebanon PM: proposal to keep UN peacekeepers past year-end.",
        "Gaza strikes killed 10, incl. Hamas official Khaled Abu Nada.",
        "Saudi-led coalition said it destroyed 50 Houthi targets.",
        "Two tankers reported hit by projectiles near Oman, Dubai.",
        "Zaporizhzhia nuclear plant lost external power again.",
        "North Korea paused weapons deliveries to Russia.",
        "India says a US trade deal is nearing completion.",
        "Ebola cases in Congo reach 12,021 amid fighting.",
        "Nigeria: clashes in Borgu, Niger State, killed 74 people.",
        "UN warns hunger will worsen in 16 hotspots to May 2027.",
        "Indonesia: Rio, its first homegrown panda, turns one.",
        "Spain's Hernandez de Cos chosen as next ECB president.",
        "Eight migrants died off Spain's Canary Islands.",
        "Thousands rally in Taiwan amid Chinese air activity.",
        "UK cyber incident takes DWP systems offline.",
        "South Korea repatriates North Korean nationals.",
        "Armenia announces departure of Russian border guards.",
        "Mexico protests a DEA tip line for reporting traffickers.",
    ]
    col_w = (W - 2 * M - 16) // 2
    bf = font(SANS, 13)
    yy = by + 32
    for i, item in enumerate(brief):
        col = i // 10
        row = i % 10
        x = M + 4 + col * (col_w + 16)
        y = yy + row * 17
        d.text((x, y), "•  " + item, font=bf, fill=INK)

    # ---- timeline strip ----
    ty = by + 32 + 10 * 17 + 6  # ~938
    d.line([M, ty + 8, W - M, ty + 8], fill=RULE, width=2)
    tl = font(SANS_B, 12)
    events = [
        ("00:00", "Kuwait attack"),
        ("00:30", "AFP cyberattack"),
        ("04:37", "Ras Tanura claim"),
        ("DAY", "EU summit: no deal"),
        ("FRI", "Pacific Archer hit"),
    ]
    seg = (W - 2 * M) // len(events)
    for i, (t, label) in enumerate(events):
        cx = M + i * seg + seg // 2
        d.ellipse([cx - 5, ty + 3, cx + 5, ty + 13], fill=RED)
        txt = t + "  " + label
        d.text((M + i * seg + 8, ty + 18), txt,
               font=tl, fill=INK)

    # ---- footer ----
    fy = ty + 40
    d.line([M, fy, W - M, fy], fill=INK, width=2)
    foot = ("Sources: Daily Summary of World, Reuters, AP, BBC, Al Jazeera. "
            "Events that happened or were first reported on 27 November 2026.")
    d.text((M, fy + 7), foot, font=font(SANS, 13), fill=GREY)

    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
