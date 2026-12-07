#!/usr/bin/env python3
"""Render 'The World Today — 6 December 2026' news image (1024x1024).

Draws a broadsheet-style front page with Pillow primitives only:
masthead, one lead story, four main stories and a two-column wire
section of short dated briefs. Deterministic: no clock, no random.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 231)
INK = (20, 20, 20)
MUTED = (92, 86, 76)
RED = (178, 34, 34)
NAVY = (27, 58, 92)
GOLD = (150, 108, 20)
CARD = (255, 253, 248)
LINE = (205, 196, 178)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def fit(draw, text, path, size, max_w):
    """Shrink font until text fits max_w on one line."""
    while size > 10 and draw.textlength(text, font=font(path, size)) > max_w:
        size -= 1
    return font(path, size)


def wrap(draw, text, fnt, max_w, max_lines=2):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = word
            if len(lines) == max_lines:
                break
    if cur and len(lines) < max_lines:
        lines.append(cur)
    return lines[:max_lines]


def chip(draw, x, y, text, bg, fg=(255, 255, 255)):
    fnt = font(SANS_B, 15)
    w = draw.textlength(text, font=fnt) + 18
    draw.rounded_rectangle([x, y, x + w, y + 26], radius=13, fill=bg)
    draw.text((x + 9, y + 4), text, font=fnt, fill=fg)
    return x + w


def badge(draw, cx, cy, num, color):
    draw.ellipse([cx - 17, cy - 17, cx + 17, cy + 17], fill=color)
    fnt = font(SANS_B, 19)
    tw = draw.textlength(num, font=fnt)
    draw.text((cx - tw / 2, cy - 12), num, font=fnt, fill=(255, 255, 255))


def icon_ship(draw, x, y, s, color):
    draw.polygon([(x, y + s * 0.6), (x + s, y + s * 0.6),
                  (x + s * 0.85, y + s * 0.9), (x + s * 0.15, y + s * 0.9)], fill=color)
    draw.rectangle([x + s * 0.62, y + s * 0.18, x + s * 0.8, y + s * 0.6], fill=color)
    draw.rectangle([x + s * 0.3, y + s * 0.38, x + s * 0.62, y + s * 0.6], fill=color)
    draw.line([(x + s * 0.12, y + s * 0.6), (x + s * 0.12, y + s * 0.2)], fill=color, width=3)


def icon_mountain(draw, x, y, s, color):
    draw.polygon([(x, y + s), (x + s * 0.45, y + s * 0.25), (x + s * 0.65, y + s * 0.5),
                  (x + s * 0.8, y + s * 0.35), (x + s, y + s)], fill=color)


def icon_bolt(draw, x, y, s, color):
    draw.polygon([(x + s * 0.55, y), (x + s * 0.2, y + s * 0.55), (x + s * 0.45, y + s * 0.55),
                  (x + s * 0.35, y + s), (x + s * 0.85, y + s * 0.4), (x + s * 0.58, y + s * 0.4)], fill=color)


def icon_star(draw, x, y, s, color):
    cx, cy, r = x + s / 2, y + s / 2, s / 2
    pts = [(cx, cy - r), (cx + r * 0.25, cy - r * 0.25), (cx + r, cy - r * 0.2),
           (cx + r * 0.4, cy + r * 0.2), (cx + r * 0.6, cy + r), (cx, cy + r * 0.45),
           (cx - r * 0.6, cy + r), (cx - r * 0.4, cy + r * 0.2), (cx - r, cy - r * 0.2),
           (cx - r * 0.25, cy - r * 0.25)]
    draw.polygon(pts, fill=color)


def icon_target(draw, x, y, s, color):
    for r in (s / 2, s / 3, s / 6):
        draw.ellipse([x + s / 2 - r, y + s / 2 - r, x + s / 2 + r, y + s / 2 + r],
                     outline=color, width=4)
    draw.ellipse([x + s / 2 - 4, y + s / 2 - 4, x + s / 2 + 4, y + s / 2 + 4], fill=color)


LEAD = {
    "tag": "GAZA · MIDDLE EAST",
    "head": "Israel kills Hamas military chief in pre-dawn strike",
    "body": "Nafiz Sobaih, Hamas's military chief and a successor to Yahya Sinwar, "
            "was killed before dawn on Sunday in a strike on a Gaza City apartment block. "
            "Six died and eight were wounded, Shifa Hospital said.",
    "stat": "3rd Hamas military chief killed since Sinwar (2024) · 3 other commanders also killed",
}

MAINS = [
    {"tag": "STRAIT OF HORMUZ · ENERGY", "color": NAVY, "icon": icon_ship,
     "head": "U.S. disables tanker breaching Iran blockade",
     "body": "CENTCOM said a U.S. aircraft disabled the Angola-flagged M/T Fogas in the "
             "Gulf of Oman on Sunday. Iran claimed five tankers ablaze; Houthis hit "
             "Riyadh's Faisaliah Tower.",
     "stat": "Brent crude $91.63 · 7 vessels disabled since July"},
    {"tag": "PAKISTAN · ASIA", "color": GOLD, "icon": icon_mountain,
     "head": "Reko Diq mine siege ends: 8 hostages dead",
     "body": "Pakistan said its forces killed all seven attackers at Barrick's "
             "Balochistan copper-gold site. Dead hostages: one Australian, two "
             "South Africans and five Pakistanis.",
     "stat": "Separatist-claimed attack · 3 nations' citizens killed"},
    {"tag": "UKRAINE · EUROPE", "color": RED, "icon": icon_bolt,
     "head": "Russian strikes kill 12; Kaniv dam targeted",
     "body": "Drone and missile attacks since Friday night hit several regions, "
             "Kyiv said, with the Kaniv dam on the Dnipro a main target. "
             "Zelensky arrived in London for talks.",
     "stat": "CIA: Putin unlikely to talk peace before spring"},
    {"tag": "UNITED STATES · AMERICAS", "color": NAVY, "icon": icon_star,
     "head": "Nidal Hasan executed — first since 1961",
     "body": "The former Army major who killed 13 people at Fort Hood in 2009 was "
             "put to death by firing squad in Texas. A Supreme Court appeal was "
             "rejected minutes before.",
     "stat": "First U.S. military execution in 65 years"},
]

BRIEFS = [
    ("PAPUA", "At least 62 dead in unrest; 11,100 flee homes"),
    ("SENEGAL", "~200 die in Bargny boat tragedy; president visits"),
    ("GAMBIA", "Polls close; Barrow seeks 3rd term, marbles vote"),
    ("SCIENCE", "Gaia maps 2 billion stars in landmark release"),
    ("SPORT", "Verstappen wins Abu Dhabi finale; Hadjar pole"),
    ("ISRAEL", "Eisenkot races midnight deadline on government"),
    ("USA", "Schumer to retire in 2028 after nearly 50 years"),
    ("AUSTRALIA", "Meta cut 1.5m under-16 accounts in ban year one"),
    ("ECUADOR", "El Niño floods, landslides: 1 dead, 3 missing"),
    ("CHANNEL", "Three migrants dead in two days of crossings"),
    ("DR CONGO", "Fighting nears Uvira a year after peace deal"),
    ("S. CHINA SEA", "China water-cannons Philippine vessel"),
    ("MARKETS", "Nasdaq −2.37%, Nikkei −2.70%; Brent $91.63"),
    ("TECH", "Nvidia probes Taiwan shipments, delays filing"),
    ("THE HAGUE", "ICC witness: Duterte controlled Davao police"),
    ("FOOTBALL", "Chelsea beat 10-man Liverpool 3–0"),
    ("AUSTRALIA", "Surfer killed by shark south of Narooma"),
    ("SRI LANKA", "120 arrested in online-scam raids"),
    ("CHINA", "Highway tunnel truck fire kills 26 in Fujian"),
    ("VENEZUELA", "Machado's convoy stoned; no injuries"),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    d.rectangle([0, 0, W, 10], fill=RED)
    title_f = font(SERIF, 64)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=title_f)
    d.text(((W - tw) / 2, 22), title, font=title_f, fill=INK)
    date_f = font(SANS_B, 27)
    date = "SUNDAY · 6 DECEMBER 2026"
    dw = d.textlength(date, font=date_f)
    d.text(((W - dw) / 2, 96), date, font=date_f, fill=RED)
    sub_f = font(SANS, 16)
    sub = "One day of world news in one image — events of 6 December 2026, in any time zone"
    sw = d.textlength(sub, font=sub_f)
    d.text(((W - sw) / 2, 130), sub, font=sub_f, fill=MUTED)
    d.line([(36, 158), (W - 36, 158)], fill=INK, width=3)
    d.line([(36, 164), (W - 36, 164)], fill=INK, width=1)

    # Lead story
    x0, y0, x1, y1 = 36, 170, W - 36, 346
    d.rounded_rectangle([x0, y0, x1, y1], radius=10, fill=CARD, outline=LINE, width=2)
    d.rectangle([x0, y0, x0 + 10, y1], fill=RED)
    badge(d, x0 + 40, y0 + 30, "1", RED)
    chip(d, x0 + 68, y0 + 17, LEAD["tag"], RED)
    icon_target(d, x1 - 84, y0 + 14, 56, RED)
    head_f = fit(d, LEAD["head"], SERIF, 32, x1 - x0 - 170)
    d.text((x0 + 28, y0 + 52), LEAD["head"], font=head_f, fill=INK)
    body_f = font(SANS, 16)
    lines = wrap(d, LEAD["body"], body_f, x1 - x0 - 56, max_lines=3)
    for i, ln in enumerate(lines):
        d.text((x0 + 28, y0 + 92 + i * 21), ln, font=body_f, fill=(45, 42, 38))
    stat_f = font(SANS_B, 15)
    d.text((x0 + 28, y1 - 26), "▸ " + LEAD["stat"], font=stat_f, fill=RED)

    # Four main stories, 2x2
    gx, gy, gw, gh, gap = 36, 356, 462, 164, 10
    for idx, story in enumerate(MAINS):
        cx = gx + (idx % 2) * (gw + gap)
        cy = gy + (idx // 2) * (gh + gap)
        d.rounded_rectangle([cx, cy, cx + gw, cy + gh], radius=10, fill=CARD,
                            outline=LINE, width=2)
        badge(d, cx + 26, cy + 24, str(idx + 2), story["color"])
        chip(d, cx + 52, cy + 11, story["tag"], story["color"])
        story["icon"](d, cx + gw - 54, cy + 6, 34, story["color"])
        hf = fit(d, story["head"], SERIF, 21, gw - 28)
        d.text((cx + 14, cy + 48), story["head"], font=hf, fill=INK)
        bf = font(SANS, 14.5)
        for i, ln in enumerate(wrap(d, story["body"], bf, gw - 28, max_lines=3)):
            d.text((cx + 14, cy + 76 + i * 19), ln, font=bf, fill=(45, 42, 38))
        sf = fit(d, "▸ " + story["stat"], SANS_B, 13.5, gw - 28)
        d.text((cx + 14, cy + gh - 24), "▸ " + story["stat"], font=sf, fill=story["color"])

    # Wire briefs
    wy = gy + 2 * gh + gap + 14
    d.line([(36, wy), (W - 36, wy)], fill=INK, width=2)
    wire_f = font(SANS_B, 19)
    d.text((36, wy + 8), "THE DAY IN BRIEF — 20 MORE STORIES OF 6 DECEMBER", font=wire_f, fill=INK)
    col_w = (W - 72 - 24) / 2
    bf = font(SANS, 13.5)
    tf = font(SANS_B, 13.5)
    row_h = 22
    for i, (tag, text) in enumerate(BRIEFS):
        col = 0 if i < 10 else 1
        row = i % 10
        bx = 36 + col * (col_w + 24)
        by = wy + 40 + row * row_h
        d.text((bx, by), tag, font=tf, fill=RED)
        tag_w = d.textlength(tag + "  ", font=tf)
        line = text
        if d.textlength(line, font=bf) > col_w - tag_w:
            while d.textlength(line + "…", font=bf) > col_w - tag_w and len(line) > 8:
                line = line[:-2]
            line = line.rstrip() + "…"
        d.text((bx + tag_w, by), line, font=bf, fill=(45, 42, 38))

    # Footer
    fy = wy + 40 + 10 * row_h + 8
    d.line([(36, fy), (W - 36, fy)], fill=INK, width=1)
    foot_f = font(SANS, 13.5)
    foot = ("SUNDAY 6 DECEMBER 2026 · Every story happened or was first reported on this day. "
            "Sources: Horizon daily brief, IQMIA, Mideast wire, NYT front page — 6 Dec 2026.")
    fw = d.textlength(foot, font=foot_f)
    if fw > W - 72:
        foot_f = fit(d, foot, SANS, 13, W - 72)
        fw = d.textlength(foot, font=foot_f)
    d.text(((W - fw) / 2, fy + 8), foot, font=foot_f, fill=MUTED)

    img.save("assets/entry.png", format="PNG", optimize=True)
    print("rendered assets/entry.png")


if __name__ == "__main__":
    main()
