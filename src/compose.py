#!/usr/bin/env python3
"""Render entry.png: the world's news of Friday 4 December 2026, drawn entirely in code."""
import json, math, os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FD = os.path.join(HERE, 'fonts') + '/'
def F(name, size): return ImageFont.truetype(FD + name, size)
SER_B = lambda s: F('DejaVuSerif-Bold.ttf', s)
SER = lambda s: F('DejaVuSerif.ttf', s)
SER_I = lambda s: F('DejaVuSerif-Italic.ttf', s) if os.path.exists(FD+'DejaVuSerif-Italic.ttf') else F('DejaVuSerif.ttf', s)
SANS = lambda s: F('DejaVuSans.ttf', s)
SANS_B = lambda s: F('DejaVuSans-Bold.ttf', s)
SANS_C = lambda s: F('DejaVuSansCondensed.ttf', s) if os.path.exists(FD+'DejaVuSansCondensed.ttf') else F('DejaVuSans.ttf', s)
SANS_CB = lambda s: F('DejaVuSansCondensed-Bold.ttf', s) if os.path.exists(FD+'DejaVuSansCondensed-Bold.ttf') else F('DejaVuSans-Bold.ttf', s)

NAVY = (22, 33, 56); CREAM = (249, 244, 233); PAPER = (255, 253, 248); RED = (176, 38, 30)
GOLD = (214, 164, 58); TEAL = (18, 112, 116); INK = (30, 30, 34); GREY = (110, 108, 104)
LINE = (214, 205, 188); GREEN = (21, 112, 92); NAVYB = (28, 42, 74); AMBER = (168, 112, 20)
BADGE = {'CONFIRMED': GREEN, 'OFFICIAL': NAVYB, 'CLAIM': RED, 'REPORTED': AMBER}

W = H = 1024
im = Image.new('RGB', (W, H), CREAM)
d = ImageDraw.Draw(im)

def tw(t, f): return d.textlength(t, font=f)
def wrap(t, f, w):
    out, cur = [], ''
    for word in t.split():
        nxt = (cur + ' ' + word).strip()
        if tw(nxt, f) <= w: cur = nxt
        else: out.append(cur); cur = word
    if cur: out.append(cur)
    return out
def spaced(x, y, t, f, fill, sp=2):
    for ch in t:
        d.text((x, y), ch, font=f, fill=fill); x += tw(ch, f) + sp
    return x

# ---------------------------------------------------------------- scenes
def flag(x, y, w, h, cols, vertical=False):
    n = len(cols)
    for i, c in enumerate(cols):
        if vertical: d.rectangle([x + i * w / n, y, x + (i + 1) * w / n, y + h], fill=c)
        else: d.rectangle([x, y + i * h / n, x + w, y + (i + 1) * h / n], fill=c)

def scene(kind, x, y, w, h):
    X = lambda f: x + f * w; Y = lambda f: y + f * h
    if kind == 'kyiv':
        # night vigil: 13 candles under a black-ribboned flag, missile streak overhead
        d.rectangle([x, y, x + w, y + h], fill=(34, 30, 58))
        for sx, sy in [(.05, .1), (.22, .18), (.4, .08), (.58, .2), (.9, .12)]:
            d.ellipse([X(sx), Y(sy), X(sx) + 2, Y(sy) + 2], fill=(220, 220, 240))
        d.rectangle([x, Y(.84), x + w, y + h], fill=(22, 20, 40))
        for i in range(13):
            cx = X(.12 + i * .037); top = Y(.6 + (i % 2) * .05)
            d.rectangle([cx - 3, top, cx + 3, Y(.86)], fill=(244, 236, 214))
            d.ellipse([cx - 4, top - 11, cx + 4, top - 1], fill=(255, 196, 70))
            d.ellipse([cx - 2, top - 7, cx + 2, top - 2], fill=(255, 246, 200))
        fx, fy = X(.3), Y(.05)
        d.line([fx - 2, fy, fx - 2, Y(.5)], fill=(200, 200, 210), width=2)
        flag(fx, fy, 40, 24, [(0, 87, 183), (255, 215, 0)])
        d.polygon([(fx + 26, fy), (fx + 40, fy), (fx + 14, fy + 24), (fx, fy + 24)], fill=(20, 20, 20))
        d.line([(X(1.0), Y(.02)), (X(.8), Y(.28))], fill=(255, 120, 60), width=3)
        for r, c in [(11, (255, 140, 60)), (6, (255, 220, 140))]:
            d.ellipse([X(.8) - r, Y(.28) - r, X(.8) + r, Y(.28) + r], outline=c, width=2)
        t = '13'; f = SER_B(22); d.text((X(.66), Y(.38)), t, font=f, fill=(255, 210, 120))
        d.text((X(.66) + tw(t, f) + 6, Y(.5)), 'mourned', font=SANS_B(9), fill=(220, 210, 230))
    elif kind == 'papua':
        # map view: New Guinea island, Papua highlighted, Wamena marker, toll counter, tents
        d.rectangle([x, y, x + w, y + h], fill=(232, 222, 200))
        isl = [(.12, .55), (.2, .38), (.32, .34), (.42, .42), (.5, .36), (.6, .44), (.7, .5), (.78, .62), (.72, .72), (.58, .66), (.46, .72), (.34, .66), (.22, .7)]
        d.polygon([(X(a), Y(b)) for a, b in isl], fill=(196, 160, 112), outline=(140, 106, 70))
        west = [p for p in isl if p[0] <= .5] + [(.5, .7)]
        d.polygon([(X(a), Y(b)) for a, b in isl[:5] + [(.5, .7), (.46, .72), (.34, .66), (.22, .7)]], fill=(214, 120, 70), outline=(140, 70, 40))
        d.line([X(.5), Y(.36), X(.5), Y(.72)], fill=(120, 80, 50), width=1)
        mx, my = X(.36), Y(.5)
        d.ellipse([mx - 9, my - 9, mx + 9, my + 9], outline=(150, 20, 20), width=2)
        d.ellipse([mx - 3, my - 3, mx + 3, my + 3], fill=(150, 20, 20))
        d.text((mx - 18, my + 10), 'Wamena', font=SANS_B(8), fill=(90, 30, 20))
        for i in range(4):
            tx = X(.62 + i * .06); ty = Y(.9)
            d.polygon([(tx - 8, ty), (tx, ty - 12), (tx + 8, ty)], fill=(70, 110, 150))
        d.rounded_rectangle([X(.8), Y(.06), X(.97), Y(.66)], 3, fill=(150, 20, 20))
        t = '62'; f = SER_B(20); d.text((X(.885) - tw(t, f) / 2, Y(.1)), t, font=f, fill='white')
        t = 'dead'; f = SANS_B(9); d.text((X(.885) - tw(t, f) / 2, Y(.46)), t, font=f, fill=(255, 220, 210))
        d.text((X(.1), Y(.82)), '11,111 displaced', font=SANS_B(8), fill=(60, 60, 70))
    elif kind == 'tanker':
        # chart of the Strait of Hormuz: coasts, shipping lane, three unconfirmed blast markers
        d.rectangle([x, y, x + w, y + h], fill=(150, 196, 204))
        d.polygon([(x, y), (x + w, y), (x + w, Y(.22)), (X(.7), Y(.3)), (X(.5), Y(.24)), (X(.3), Y(.34)), (x, Y(.4))], fill=(226, 206, 160))
        d.polygon([(X(.55), y + h), (X(.62), Y(.62)), (X(.72), Y(.5)), (X(.8), Y(.58)), (X(.86), Y(.8)), (x + w, Y(.86)), (x + w, y + h)], fill=(226, 206, 160))
        d.polygon([(x, y + h), (x, Y(.88)), (X(.3), Y(.82)), (X(.5), Y(.9)), (X(.55), y + h)], fill=(226, 206, 160))
        d.text((X(.14), Y(.06)), 'IRAN', font=SANS_B(10), fill=(110, 80, 40))
        d.text((X(.76), Y(.82)), 'OMAN', font=SANS_B(9), fill=(110, 80, 40))
        pts = [(X(i / 30), Y(.6 - .12 * math.sin(i / 30 * math.pi))) for i in range(31)]
        for i in range(0, 30, 2): d.line([pts[i], pts[i + 1]], fill=(255, 255, 255), width=2)
        for k, fx in enumerate((.22, .48, .9)):
            px, py = X(fx), Y(.6 - .12 * math.sin(fx * math.pi))
            for a in range(0, 360, 40):
                d.line([px, py, px + 11 * math.cos(math.radians(a)), py + 11 * math.sin(math.radians(a))], fill=(200, 50, 30), width=2)
            d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=(240, 200, 60))
        d.text((X(.3), Y(.72)), 'Strait of Hormuz', font=SER_I(9), fill=(20, 60, 80))
    elif kind == 'bank':
        d.rectangle([x, y, x + w, y + h], fill=(232, 240, 236))
        d.polygon([(X(.1), Y(.35)), (X(.5), Y(.08)), (X(.9), Y(.35))], fill=(30, 110, 110))
        d.rectangle([X(.1), Y(.35), X(.9), Y(.42)], fill=(30, 110, 110))
        for i in range(7): d.rectangle([X(.14 + i * .11), Y(.45), X(.18 + i * .11), Y(.88)], fill=(150, 170, 165))
        d.rectangle([X(.08), Y(.88), X(.92), y + h], fill=(30, 110, 110))
        d.rounded_rectangle([X(.3), Y(.42), X(.7), Y(.86)], 3, fill=PAPER, outline=RED, width=2)
        t = '6.00%'; f = SER_B(17); d.text((X(.5) - tw(t, f) / 2, Y(.46)), t, font=f, fill=RED)
    elif kind == 'jobs':
        d.rectangle([x, y, x + w, y + h], fill=(246, 242, 236))
        pts = [(.08, .45), (.25, .35), (.42, .42), (.58, .38), (.74, .7), (.92, .55)]
        for gx in (.25, .5, .75): d.line([X(gx), Y(.1), X(gx), Y(.95)], fill=(225, 218, 205))
        d.line([(X(a), Y(b)) for a, b in pts], fill=RED, width=3)
        for a, b in pts: d.ellipse([X(a) - 3, Y(b) - 3, X(a) + 3, Y(b) + 3], fill=RED)
        t = '−6,000'; f = SER_B(16); d.text((X(.97) - tw(t, f), Y(.08)), t, font=f, fill=RED)
    elif kind == 'chip':
        d.rectangle([x, y, x + w, y + h], fill=(26, 32, 48))
        cx, cy = X(.6), Y(.55)
        d.rectangle([cx - 16, cy - 16, cx + 16, cy + 16], fill=(214, 164, 58))
        d.rectangle([cx - 9, cy - 9, cx + 9, cy + 9], fill=(26, 32, 48))
        for i in range(-12, 13, 6):
            for s in (-1, 1):
                d.line([cx + i, cy + s * 16, cx + i, cy + s * 23], fill=(214, 164, 58), width=2)
                d.line([cx + s * 16, cy + i, cx + s * 23, cy + i], fill=(214, 164, 58), width=2)
        d.line([(X(.12), Y(.3)), (X(.22), Y(.4)), (X(.3), Y(.35)), (X(.42), Y(.85))], fill=(232, 80, 70), width=3)
        d.text((X(.78), Y(.06)), '−7.8%', font=SER_B(15), fill=(240, 110, 100))
    elif kind == 'train':
        d.rectangle([x, y, x + w, y + h], fill=(250, 226, 196))
        d.rectangle([x, Y(.82), x + w, Y(.86)], fill=(90, 70, 60))
        d.polygon([(X(.02), Y(.25)), (X(.82), Y(.25)), (X(.96), Y(.55)), (X(.82), Y(.8)), (X(.02), Y(.8))], fill=(170, 40, 36))
        for i in range(6): d.rectangle([X(.07 + i * .12), Y(.35), X(.15 + i * .12), Y(.52)], fill=(250, 240, 220))
        d.rectangle([X(.02), Y(.62), X(.82), Y(.67)], fill=(214, 164, 58))
    elif kind == 'flood':
        d.rectangle([x, y, x + w, y + h], fill=(160, 176, 190))
        for i in range(14): d.line([X(.03 + i * .07), Y(.02), X(.0 + i * .07), Y(.25)], fill=(110, 130, 150), width=1)
        d.polygon([(X(.15), Y(.5)), (X(.3), Y(.3)), (X(.45), Y(.5))], fill=(150, 60, 40))
        d.rectangle([X(.18), Y(.5), X(.42), Y(.8)], fill=(230, 210, 170))
        d.polygon([(X(.6), Y(.55)), (X(.72), Y(.38)), (X(.84), Y(.55))], fill=(150, 60, 40))
        d.rectangle([X(.62), Y(.55), X(.82), Y(.8)], fill=(230, 210, 170))
        d.rectangle([x, Y(.66), x + w, y + h], fill=(120, 92, 56))
        for k in range(3):
            yy = Y(.7 + k * .1)
            d.line([(X(i / 20), yy + (3 if i % 2 else -3)) for i in range(21)], fill=(196, 168, 120), width=2)
        flag(X(.88), Y(.1), 24, 16, [(255, 221, 0), (255, 221, 0), (3, 78, 162), (237, 28, 36)])
    elif kind == 'heli':
        d.rectangle([x, y, x + w, y + h], fill=(206, 228, 214))
        d.rectangle([x, Y(.8), x + w, y + h], fill=(196, 170, 110))
        for a in (.08, .9):
            d.rectangle([X(a) - 2, Y(.45), X(a) + 2, Y(.8)], fill=(90, 60, 30))
            d.ellipse([X(a) - 16, Y(.18), X(a) + 16, Y(.55)], fill=(60, 120, 60))
        d.ellipse([X(.3), Y(.4), X(.55), Y(.78)], fill=(40, 70, 60))
        d.polygon([(X(.53), Y(.52)), (X(.8), Y(.55)), (X(.8), Y(.6)), (X(.53), Y(.68))], fill=(40, 70, 60))
        d.line([X(.18), Y(.32), X(.68), Y(.42)], fill=(30, 30, 30), width=3)
        d.line([X(.43), Y(.37), X(.43), Y(.42)], fill=(30, 30, 30), width=3)
        d.line([X(.3), Y(.82), X(.58), Y(.86)], fill=(30, 30, 30), width=3)
        flag(X(.62), Y(.08), 30, 18, [(0, 0, 0), (187, 0, 0), (0, 102, 0)])
    elif kind == 'heat':
        d.rectangle([x, y, x + w, y + h], fill=(252, 226, 180))
        cx, cy = X(.22), Y(.48)
        for a in range(0, 360, 30):
            d.line([cx, cy, cx + 30 * math.cos(math.radians(a)), cy + 30 * math.sin(math.radians(a))], fill=(232, 140, 40), width=2)
        d.ellipse([cx - 18, cy - 18, cx + 18, cy + 18], fill=(240, 160, 40))
        d.text((X(.48), Y(.28)), '41.7°', font=SER_B(20), fill=RED)
        tx = X(.88); d.rounded_rectangle([tx - 4, Y(.12), tx + 4, Y(.72)], 4, fill=PAPER, outline=(120, 40, 30))
        d.rectangle([tx - 2, Y(.3), tx + 2, Y(.75)], fill=RED); d.ellipse([tx - 9, Y(.68), tx + 9, Y(.92)], fill=RED)
    elif kind == 'strike':
        d.rectangle([x, y, x + w, y + h], fill=(232, 236, 232))
        d.rectangle([x, Y(.82), x + w, Y(.86)], fill=(90, 90, 90))
        d.rectangle([X(.03), Y(.3), X(.66), Y(.78)], fill=(30, 110, 110))
        for i in range(5): d.rectangle([X(.06 + i * .12), Y(.4), X(.14 + i * .12), Y(.55)], fill=(240, 240, 236))
        d.rectangle([X(.68), Y(.22), X(.97), Y(.62)], fill=RED)
        t = '24H'; f = SANS_B(16); d.text((X(.825) - tw(t, f) / 2, Y(.3)), t, font=f, fill='white')
        flag(X(.04), Y(.04), 30, 18, [(0, 146, 70), (255, 255, 255), (206, 43, 55)], vertical=True)
    elif kind == 'f1':
        d.rectangle([x, y, x + w, y + h], fill=(214, 226, 236))
        d.rectangle([x, Y(.55), x + w, y + h], fill=(80, 84, 92))
        for i in range(10): d.rectangle([X(i * .1), Y(.55), X(i * .1 + .05), Y(.6)], fill=RED if i % 2 else 'white')
        d.polygon([(X(.12), Y(.8)), (X(.2), Y(.66)), (X(.5), Y(.64)), (X(.62), Y(.7)), (X(.8), Y(.72)), (X(.8), Y(.82))], fill=(255, 128, 0))
        d.rectangle([X(.08), Y(.66), X(.13), Y(.82)], fill=(30, 30, 30))
        for a in (.22, .68): d.ellipse([X(a) - 9, Y(.74), X(a) + 9, Y(.96)], fill=(20, 20, 20))
        t = '1:25.178'; f = SANS_B(14); d.rectangle([X(.55), Y(.1), X(.55) + tw(t, f) + 10, Y(.1) + 22], fill=(20, 20, 20))
        d.text((X(.55) + 5, Y(.1) + 3), t, font=f, fill=(255, 210, 60))
    elif kind == 'brain':
        d.rectangle([x, y, x + w, y + h], fill=(20, 36, 52))
        cx, cy = X(.62), Y(.52)
        d.ellipse([cx - 40, cy - 28, cx + 40, cy + 28], outline=(200, 220, 230), width=2)
        d.arc([cx - 30, cy - 20, cx + 10, cy + 20], 0, 300, fill=(140, 170, 190), width=1)
        d.arc([cx - 5, cy - 18, cx + 30, cy + 15], 60, 360, fill=(140, 170, 190), width=1)
        d.ellipse([cx + 5, cy - 6, cx + 20, cy + 9], fill=(250, 190, 60))
        for r in (14, 26, 38): d.arc([X(.12) - r, cy - r, X(.12) + r, cy + r], -35, 35, fill=(90, 200, 220), width=2)
    elif kind == 'rocket':
        d.rectangle([x, y, x + w, y + h], fill=(30, 40, 70))
        for sx, sy in [(.1, .2), (.3, .1), (.8, .25), (.9, .6), (.15, .6)]: d.ellipse([X(sx), Y(sy), X(sx) + 2, Y(sy) + 2], fill='white')
        cx = X(.42)
        d.rectangle([cx - 6, Y(.18), cx + 6, Y(.72)], fill=(240, 240, 240))
        d.polygon([(cx - 6, Y(.18)), (cx, Y(.04)), (cx + 6, Y(.18))], fill=(240, 240, 240))
        d.polygon([(cx - 6, Y(.72)), (cx, Y(.98)), (cx + 6, Y(.72))], fill=(250, 160, 40))
        for a in (.7, .82):
            sx = X(a); sy = Y(.35 if a < .8 else .55)
            d.rectangle([sx - 5, sy - 4, sx + 5, sy + 4], fill=(200, 200, 210))
            d.rectangle([sx - 18, sy - 2, sx - 7, sy + 2], fill=(60, 110, 200)); d.rectangle([sx + 7, sy - 2, sx + 18, sy + 2], fill=(60, 110, 200))
    elif kind == 'film':
        d.rectangle([x, y, x + w, y + h], fill=(246, 232, 210))
        d.rectangle([X(.08), Y(.38), X(.48), Y(.9)], fill=(30, 30, 34))
        d.polygon([(X(.08), Y(.38)), (X(.46), Y(.2)), (X(.48), Y(.3)), (X(.1), Y(.48))], fill=(30, 30, 34))
        for i in range(4): d.polygon([(X(.13 + i * .09), Y(.35 - i * .04)), (X(.17 + i * .09), Y(.33 - i * .04)), (X(.18 + i * .09), Y(.41 - i * .04)), (X(.14 + i * .09), Y(.43 - i * .04))], fill='white')
        t = '19'; f = SER_B(24); d.text((X(.72) - tw(t, f) / 2, Y(.0)), t, font=f, fill=(176, 120, 20))
        t = 'nominations'; f = SANS_B(10); d.text((X(.72) - tw(t, f) / 2, Y(.68)), t, font=f, fill=INK)


BADGE = {'CONFIRMED': GREEN, 'OFFICIAL': NAVYB, 'CLAIM': RED, 'REPORTED': AMBER, 'STUDY': (102, 64, 140)}
SANS_C = lambda s: F('DejaVuSansCondensed.ttf', s)
SANS_CB = lambda s: F('DejaVuSansCondensed-Bold.ttf', s)
SERC_B = lambda s: F('DejaVuSerifCondensed-Bold.ttf', s)

# ---------------------------------------------------------------- extra scenes
def scene2(kind, x, y, w, h):
    X = lambda f: x + f * w; Y = lambda f: y + f * h
    if kind == 'rout':
        d.rectangle([x, y, x + w, y + h], fill=(24, 34, 62))
        panels = [('KOSPI', '−5.01%', [0, .1, .05, .2, .45, .6, .95, 1.0]),
                  ('NVIDIA', '−7.8%', [0, .05, .15, .1, .4, .7, .85, 1.0]),
                  ('NASDAQ', '−2.37%', [0, .1, .2, .25, .5, .55, .8, 1.0])]
        pw = (w - 46) / 3
        for i, (lab, pct, ys) in enumerate(panels):
            px = x + 38 + i * (pw + 4)
            d.rectangle([px, y + 4, px + pw, y + h - 4], fill=(34, 48, 84))
            d.text((px + 6, y + 7), lab, font=SANS_B(10), fill=(200, 210, 230))
            f = SANS_B(15); d.text((px + 6, y + 20), pct, font=f, fill=(255, 120, 100))
            pts = [(px + 8 + k * (pw - 16) / (len(ys) - 1), y + 44 + v * (h - 56)) for k, v in enumerate(ys)]
            d.line(pts, fill=(255, 110, 90), width=3)
            for gx in range(1, 4): d.line([px + 6, y + 44 + gx * (h - 56) / 4, px + pw - 6, y + 44 + gx * (h - 56) / 4], fill=(52, 66, 104))
            d.line(pts, fill=(255, 110, 90), width=3)
    elif kind == 'boat':
        d.rectangle([x, y, x + w, Y(.55)], fill=(40, 56, 92))
        d.rectangle([x, Y(.55), x + w, y + h], fill=(28, 70, 104))
        d.ellipse([X(.8), Y(.12), X(.8) + 14, Y(.12) + 14], fill=(240, 230, 200))
        for k in range(4):
            yy = Y(.65 + k * .09)
            d.line([(X(i / 24), yy + (2 if i % 2 else -2)) for i in range(25)], fill=(70, 120, 150), width=1)
        d.polygon([(X(.28), Y(.62)), (X(.58), Y(.5)), (X(.6), Y(.6)), (X(.34), Y(.74))], fill=(150, 120, 90))
        for fx in (.68, .76, .84): d.ellipse([X(fx) - 4, Y(.72) - 3, X(fx) + 4, Y(.72) + 3], fill=(240, 120, 40))
        d.text((X(.05), Y(.12)), 'off Chebba', font=SER_I(10), fill=(210, 214, 230))
    else:
        scene(kind, x, y, w, h)

# ---------------------------------------------------------------- data
LEADS = [
 dict(n=1, tag='UKRAINE · WAR', stamp='DAY OF MOURNING', head='Kyiv mourns its dead, then missiles return',
      body='Flags at half-mast Friday for 13 killed in strikes on 2–3 Dec. By evening the mayor reported a new ballistic-missile attack.',
      why='Mourning and a fresh attack on the same day.',
      src='Reuters · Kyiv city administration', badge='CONFIRMED', scene='kyiv', geo=(50.45, 30.52)),
 dict(n=2, tag='MARKETS · AI', head='AI-stock rout from Seoul to Wall Street',
      body='Kospi closed 5.01% lower. Nvidia fell 7.8% and the Nasdaq 2.37% after a WSJ report put OpenAI\'s revenue ~20% below target.',
      why='AI doubts hit two continents; Bitcoin fell below $50,000.',
      src='SE Daily · MarketWatch · Reuters', badge='CONFIRMED', scene='rout', geo=(37.57, 126.98), geo2=(40.7, -74.0)),
 dict(n=3, tag='INDONESIA · PAPUA', head='Papua toll climbs to 62',
      body='Police said on Friday that 62 people had died and 69 were injured after days of unrest in Indonesia\'s Papua region.',
      why='11,111 people have been displaced, police say.',
      src='CNA · Indonesian police', badge='OFFICIAL', scene='papua', geo=(-4.1, 138.9)),
]
CARDS = [
 dict(n=4, tag='INDIA · ECONOMY', head='India lifts repo rate to 6.00%', body='Surprise half-point hike by the RBI; inflation at 6.1%.', src='RBI · The Pioneer', badge='OFFICIAL', scene='bank', geo=(19.07, 72.88)),
 dict(n=5, tag='USA · JOBS', head='US payrolls shrink by 6,000', body='November jobs vs +90,000 expected; jobless rate 4.0%.', src='BLS · CNBC', badge='OFFICIAL', scene='jobs', geo=(38.9, -77.0)),
 dict(n=6, tag='IRAN · HORMUZ', head='Iran says 3 tankers hit mines', body='IRGC claim; no ship named, not independently verified.', src='IRGC · OilPrice.com', badge='CLAIM', scene='tanker', geo=(26.6, 56.3)),
 dict(n=7, tag='TUNISIA · MIGRATION', head='Migrant boat sinks: 23 dead', body='Italy-bound boat went down off Chebba; search goes on.', src='State radio · Al Jazeera', badge='CONFIRMED', scene='boat', geo=(35.24, 11.1)),
 dict(n=8, tag='ITALY · LABOUR', head='24-hour general strike', body='Grassroots unions halt trains, flights and schools.', src='US Embassy in Italy', badge='REPORTED', scene='strike', geo=(41.9, 12.5)),
 dict(n=9, tag='AUSTRALIA · HEAT', head='Sydney hits 41.7°C', body='Summer\'s first big heatwave; total fire bans in force.', src='Weatherzone · BoM', badge='CONFIRMED', scene='heat', geo=(-33.87, 151.2)),
 dict(n=10, tag='ECUADOR · FLOODS', head='Floods hit 13 provinces', body='1,343 people affected in 24 hours; 10 landslides.', src='Primicias · SNGR', badge='OFFICIAL', scene='flood', geo=(-1.8, -78.2)),
 dict(n=11, tag='UAE · SPORT · F1', head='Norris fastest in Abu Dhabi', body='Practice 2 in 1:25.178, 0.141 s ahead of Verstappen.', src='F1 timing · BBC Sport', badge='OFFICIAL', scene='f1', geo=(24.47, 54.6)),
 dict(n=12, tag='USA · SCIENCE', head='Ultrasound spots brain tumours', body='Caltech contrast agent finds glioblastoma in mice.', src='Nature Biomedical Eng.', badge='STUDY', scene='brain', geo=(34.14, -118.13)),
 dict(n=13, tag='USA · SPACE', head='Falcon 9 lofts radar satellites', body='Canada\'s MDA Chorus aboard; lift-off 12:55 UTC.', src='Spaceflight Now', badge='CONFIRMED', scene='rocket', geo=(28.5, -80.6)),
]
BRIEFS = [
 ('USA', 'Bolton gets 6 months over classified info', 'POLITICO'),
 ('S. KOREA', 'Yoon\'s term cut to 23 years', 'YONHAP'),
 ('PHILIPPINES', 'VP Sara Duterte takes the stand', 'PHILSTAR'),
 ('URUGUAY', 'Milei takes Mercosur chair', 'RIO TIMES'),
 ('CHESS', 'Game 9 drawn; Sindarov leads 5½–3½', 'FIDE'),
 ('FOOTBALL', 'Ten-man PSG win 2-0 at Toulouse', 'REUTERS'),
 ('CRICKET', 'S. Africa win by 123 runs', 'CRICINFO'),
 ('FILM', '"The Odyssey" leads Critics Choice, 19 nods', 'RTÉ'),
 ('KENYA', 'Police helicopter crash-lands', 'KENYANS.CO.KE'),
 ('SAUDI', 'Houthi missile intercepted over Riyadh', 'SPA'),
 ('PAKISTAN', 'Militants seize Reko Diq hostages', 'REUTERS'),
 ('SOMALIA', 'Cholera cases hit a yearly high', 'WHO'),
 ('CANADA', 'Adds 24,000 jobs; jobless rate 6.4%', 'STATCAN'),
 ('UK / FRANCE', 'Call Russian "transcript" fake', 'GOV.UK'),
 ('AUSTRALIA', 'Court: Woolworths discounts misled', 'ABC'),
 ('SHIPPING', 'IMO agrees emissions plan', 'EU COMMISSION'),
]
NUMBERS = [('−5.01%', "Seoul's Kospi, one day"), ('62', 'dead in Papua unrest'), ('23', 'dead in boat off Tunisia'),
           ('6.00%', 'India repo rate, +0.50'), ('−6,000', 'US jobs in November'), ('41.7°C', 'Sydney Airport')]
N_TOTAL = len(LEADS) + len(CARDS) + len(BRIEFS)

# ---------------------------------------------------------------- header
d.rectangle([0, 0, W, 92], fill=NAVY)
spaced(18, 9, 'THE WORLD IN ONE DAY', SANS_B(12), GOLD, 3)
d.text((16, 22), 'Friday 4 December 2026', font=SER_B(46), fill=(250, 246, 236))
d.text((18, 72), 'Kyiv mourns, then missiles return  ·  AI-stock rout from Seoul to Wall Street  ·  23 dead off Tunisia', font=SANS_B(13), fill=(220, 226, 238))
for t, f, c, yy in [(f'{N_TOTAL} STORIES', SANS_B(22), (250, 246, 236), 10), ('6 CONTINENTS', SANS_B(12), GOLD, 38), ('ALL DATED 4 DEC · TIMES UTC', SANS_B(11), GOLD, 54)]:
    d.text((1008 - tw(t, f), yy), t, font=f, fill=c)
d.rectangle([0, 92, W, 95], fill=RED)

# numbers band
NY = 100
d.rounded_rectangle([12, NY, 1012, NY + 58], 4, fill=PAPER, outline=LINE)
d.rectangle([12, NY, 106, NY + 58], fill=RED)
d.text((20, NY + 13), 'FRIDAY', font=SANS_CB(12), fill='white'); d.text((20, NY + 30), 'IN NUMBERS', font=SANS_CB(12), fill='white'); assert tw('IN NUMBERS', SANS_CB(12)) < 84, tw('IN NUMBERS', SANS_CB(12))
cw = (1012 - 112) / len(NUMBERS)
for i, (big, cap) in enumerate(NUMBERS):
    x0 = 114 + i * cw
    if i: d.line([x0 - 5, NY + 8, x0 - 5, NY + 50], fill=LINE)
    fb = SER_B(25)
    while tw(big, fb) > cw - 14: fb = SER_B(fb.size - 1)
    d.text((x0 + 4, NY + 4), big, font=fb, fill=INK)
    fc = SANS_C(11)
    d.text((x0 + 4, NY + 38), cap, font=fc, fill=GREY); assert tw(cap, fc) < cw - 8, cap

# ---------------------------------------------------------------- cards
def stamp(x, y, t, big):
    f = SANS_B(12 if big else 10); bw = tw(t, f) + 14
    d.rectangle([x - bw, y, x, y + (20 if big else 16)], fill=RED)
    d.text((x - bw + 7, y + 3), t, font=f, fill='white')

def card(c, x, y, w, h, big):
    global d
    d.rounded_rectangle([x, y, x + w, y + h], 4, fill=PAPER, outline=LINE)
    ih = 98 if big else 54
    tmp = Image.new('RGB', (w - 2, ih), PAPER); keep = d; d = ImageDraw.Draw(tmp)
    scene2(c['scene'], 0, 0, w - 2, ih); d = keep; im.paste(tmp, (x + 1, y + 1))
    if big and c.get('stamp'): stamp(x + w - 1, y + 1, c['stamp'], True)
    r = 13 if big else 11
    d.ellipse([x + 8, y + 8, x + 8 + 2 * r, y + 8 + 2 * r], fill=RED, outline='white', width=2)
    t = str(c['n']); f = SANS_B(14 if big else 12); d.text((x + 8 + r - tw(t, f) / 2, y + 8 + r - (9 if big else 8)), t, font=f, fill='white')
    pad = 12 if big else 8
    yy = y + ih + (9 if big else 6)
    d.text((x + pad, yy), c['tag'], font=SANS_B(11) if big else SANS_CB(10), fill=RED)
    if not big:
        b = c['badge']; fbg = SANS_CB(9); bw = tw(b, fbg) + 10
        assert x + pad + tw(c['tag'], SANS_CB(10)) + 4 < x + w - pad - bw, c['n']
        d.rounded_rectangle([x + w - pad - bw, yy - 1, x + w - pad, yy + 12], 2, fill=BADGE[b])
        d.text((x + w - pad - bw + 5, yy), b, font=fbg, fill='white')
    yy += 16 if big else 14
    fh = SER_B(22) if big else SERC_B(16); lh = 26 if big else 18
    lines = wrap(c['head'], fh, w - 2 * pad); assert len(lines) <= 2, (c['n'], lines)
    for ln in lines: d.text((x + pad, yy), ln, font=fh, fill=INK); yy += lh
    yy += 3 if big else 1
    fb = SANS_C(13 if big else 12); lb = 16 if big else 13
    lines = wrap(c['body'], fb, w - 2 * pad)
    for ln in lines: d.text((x + pad, yy), ln, font=fb, fill=(52, 52, 56)); yy += lb
    if big:
        yy += 5
        fw = SANS_C(12); lab = 'WHY IT MATTERS '
        wl = wrap(c['why'], fw, w - 2 * pad - 10 - tw(lab, SANS_CB(12)))
        bh = 8 + 15 * len(wl)
        d.rectangle([x + pad, yy, x + w - pad, yy + bh], fill=(244, 236, 222)); d.rectangle([x + pad, yy, x + pad + 3, yy + bh], fill=RED)
        d.text((x + pad + 8, yy + 4), lab, font=SANS_CB(12), fill=RED)
        for k, ln in enumerate(wl): d.text((x + pad + 8 + tw(lab, SANS_CB(12)), yy + 4 + 15 * k), ln, font=fw, fill=INK)
        yy += bh
    fs = SANS_C(11 if big else 10)
    src = 'Fri 4 Dec · ' + c['src']
    print('fit', c['n'], y + h - 20 - yy)
    d.text((x + pad, y + h - (19 if big else 16)), src, font=fs, fill=GREY)
    b = c['badge']
    if big:
        fbg = SANS_B(10); bw = tw(b, fbg) + 12
        if not x + pad + tw(src, fs) + 6 < x + w - pad - bw: print('SRC', c['n'])
        d.rounded_rectangle([x + w - pad - bw, y + h - 22, x + w - pad, y + h - 6], 2, fill=BADGE[b])
        d.text((x + w - pad - bw + 6, y + h - 20), b, font=fbg, fill='white')
    else:
        if not tw(src, fs) < w - 2 * pad: print('SRC', c['n'])
        pass

HY, HH = 166, 302
for i, c in enumerate(LEADS): card(c, 12 + i * 336, HY, 328, HH, True)
CY, CH, CWD = HY + HH + 8, 158, 194
for i, c in enumerate(CARDS):
    r, k = divmod(i, 5)
    card(c, 12 + round(k * (CWD + 7.5)), CY + r * (CH + 8), CWD, CH, False)

# ---------------------------------------------------------------- map
BY = CY + 2 * (CH + 8)
MX, MY, MW, MH = 12, BY, 300, 968 - BY - 6
d.rounded_rectangle([MX, MY, MX + MW, MY + MH], 4, fill=(226, 236, 240), outline=LINE)
mx0, my0, mw, mh = MX + 6, MY + 24, MW - 12, MH - 30
def proj(lat, lon):
    return mx0 + (lon + 170) / 360 * mw, my0 + (75 - lat) / 132 * mh
geo = json.load(open(os.path.join(HERE, 'land.geojson')))
for ft in geo['features']:
    g = ft['geometry']; polys = [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
    for p in polys:
        ring = [proj(la, lo) for lo, la in p[0] if la > -57]
        if len(ring) > 2: d.polygon(ring, fill=(178, 200, 168), outline=(150, 172, 140))
placed = []
pins = []
for c in LEADS + CARDS:
    pins.append((c['n'], c['geo']))
    if 'geo2' in c: pins.append((c['n'], c['geo2']))
for n, (la, lo) in pins:
    bx, by = proj(la, lo)
    for ox, oy in [(0, 0), (15, 0), (-15, 0), (0, 15), (0, -15), (15, 15), (-15, 15), (15, -15), (-15, -15), (30, 0), (-30, 0)]:
        px, py = bx + ox, by + oy
        if all((px - a) ** 2 + (py - b) ** 2 >= 16 ** 2 for a, b in placed): break
    if (px, py) != (bx, by): d.line([bx, by, px, py], fill=RED, width=1); d.ellipse([bx - 2, by - 2, bx + 2, by + 2], fill=RED)
    placed.append((px, py))
    col = RED if n <= 3 else NAVYB
    d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=col, outline='white', width=1)
    t = str(n); f = SANS_B(9); d.text((px - tw(t, f) / 2, py - 6), t, font=f, fill='white')
d.rectangle([MX + 1, MY + 1, MX + MW - 1, MY + 21], fill=(226, 236, 240))
d.text((MX + 10, MY + 5), 'WHERE IT HAPPENED', font=SANS_B(12), fill=INK)
t = 'red = top stories'; f = SANS_C(10); d.text((MX + MW - 10 - tw(t, f), MY + 6), t, font=f, fill=RED)

# ---------------------------------------------------------------- also list
AX, AY, AW, AH = 320, BY, 692, MH
d.rounded_rectangle([AX, AY, AX + AW, AY + AH], 4, fill=NAVY)
d.text((AX + 12, AY + 7), 'ALSO ON FRIDAY 4 DECEMBER', font=SANS_B(13), fill='white')
t = '%d more dated stories · source on the right' % len(BRIEFS); f = SANS_C(11); d.text((AX + AW - 12 - tw(t, f), AY + 9), t, font=f, fill=GOLD)
half = (len(BRIEFS) + 1) // 2
rowh = (AH - 34) / half
for i, (place, txt, src) in enumerate(BRIEFS):
    col, row = divmod(i, half)
    x0 = AX + 12 + col * 340; y0 = AY + 30 + row * rowh
    if row: d.line([x0, y0 - 2, x0 + 328, y0 - 2], fill=(44, 58, 92))
    n = str(len(LEADS) + len(CARDS) + 1 + i)
    d.text((x0, y0), n, font=SANS_B(11), fill=GOLD)
    fp = SANS_CB(12); d.text((x0 + 22, y0), place, font=fp, fill=(255, 196, 120))
    xp = x0 + 22 + tw(place, fp) + 6
    fs = SANS_B(8); sx = x0 + 328 - tw(src, fs)
    ft = SANS_C(12)
    assert xp + tw(txt, ft) < sx - 6, (txt, xp + tw(txt, ft), sx)
    d.text((xp, y0), txt, font=ft, fill=(236, 238, 244))
    d.text((sx, y0 + 3), src, font=fs, fill=(150, 162, 190))

# ---------------------------------------------------------------- date check + legend
d.rectangle([0, 968, W, H], fill=NAVY)
fd = SANS_C(11)
dc1 = 'DATE CHECK — not 4 Dec (UTC), so left out: Kim Jong Un\'s train return · Sarov plant blast · González lands in Caracas · Art Basel opens (all 3 Dec)'
d.text((14, 973), dc1, font=fd, fill=(255, 214, 150)); assert tw(dc1, fd) < 996, tw(dc1, fd)
x = 14
for b, txt in [('OFFICIAL', "authority's own word"), ('CONFIRMED', '2+ outlets'), ('REPORTED', 'one outlet'), ('CLAIM', 'one side, unverified'), ('STUDY', 'peer-reviewed paper')]:
    fbg = SANS_B(9); bw = tw(b, fbg) + 10
    d.rounded_rectangle([x, 994, x + bw, 1008], 2, fill=BADGE[b]); d.text((x + 5, 996), b, font=fbg, fill='white')
    x += bw + 5; d.text((x, 994), txt, font=SANS_C(11), fill=(220, 226, 238)); x += tw(txt, SANS_C(11)) + 16
t = 'drawings made in code, not photos'; d.text((1010 - tw(t, SANS_C(11)), 994), t, font=SER_I(11) if False else SANS_C(11), fill=(170, 180, 200))
assert x < 1010 - tw(t, SANS_C(11)), x

out = os.path.join(HERE, '..', 'entry.png')
im.save(out, optimize=True)
print(out, os.path.getsize(out))
