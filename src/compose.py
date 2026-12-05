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

# ---------------------------------------------------------------- data
LEADS = [
 dict(n=1, tag='UKRAINE · WAR', head='Kyiv mourns 13, then missiles return',
      body='Flags at half-mast Friday for 13 killed in 2–3 Dec strikes; ballistic missiles hit the capital again Friday evening.',
      src='Reuters / Kyiv City', badge='CONFIRMED', scene='kyiv', geo=(50.45, 30.52)),
 dict(n=2, tag='INDONESIA · UNREST', head='Papua riot toll rises to 62',
      body='Police said Friday 62 dead, 69 injured and 11,111 displaced after days of unrest.',
      src='CNA / Polri', badge='OFFICIAL', scene='papua', geo=(-4.27, 138.08)),
 dict(n=3, tag='IRAN · HORMUZ · ENERGY', head='Iran claims 3 tankers hit mines',
      body='IRGC said Friday three tankers exploded since Thursday night; no ship named, not independently verified.',
      src='Reuters / IRGC', badge='CLAIM', scene='tanker', geo=(26.6, 56.3)),
]
CARDS = [
 dict(n=4, tag='INDIA · ECONOMY', head='India hikes repo to 6.00%', body='RBI +50bp surprise; inflation 6.1%, growth forecast 7.5%.', src='RBI / Reuters', badge='OFFICIAL', scene='bank', geo=(19.07, 72.88)),
 dict(n=5, tag='USA · JOBS', head='US payrolls shrink by 6,000', body='November jobs −6,000 vs +90,000 expected; jobless rate 4.0%.', src='BLS / CNBC', badge='OFFICIAL', scene='jobs', geo=(38.9, -77.0)),
 dict(n=6, tag='USA · MARKETS', head='Nvidia −7.8%, Nasdaq −2.37%', body='AI sell-off on report OpenAI revenue ~20% below target.', src='WSJ / Reuters', badge='CONFIRMED', scene='chip', geo=(40.7, -74.0)),
 dict(n=7, tag='N.KOREA · DIPLOMACY', head='Kim back home by train', body='Arrived at dawn Friday after first state visit to China.', src='KCNA / Reuters', badge='OFFICIAL', scene='train', geo=(39.03, 125.75)),
 dict(n=8, tag='ECUADOR · CLIMATE', head='El Niño floods hit 13 provinces', body='1,343 people affected in 24 h; 14 floods, 10 landslides.', src='Primicias / SNGR', badge='OFFICIAL', scene='flood', geo=(-1.8, -78.2)),
 dict(n=9, tag='KENYA · SECURITY', head='Police helicopter crash-lands', body='All GSU officers aboard survive in Lamu; cause not yet known.', src='Kenyans.co.ke / NPS', badge='CONFIRMED', scene='heli', geo=(-2.27, 40.9)),
 dict(n=10, tag='AUSTRALIA · WEATHER', head='Sydney bakes at 41.7°C', body='First big heatwave of summer; total fire bans in force.', src='BoM / Weatherzone', badge='CONFIRMED', scene='heat', geo=(-33.87, 151.2)),
 dict(n=11, tag='ITALY · LABOUR', head='24-hour general strike', body='Grassroots unions halt trains, flights and schools Friday.', src='Unions / Transport', badge='CONFIRMED', scene='strike', geo=(41.9, 12.5)),
 dict(n=12, tag='UAE · SPORT · F1', head='Norris tops finale practice', body='Abu Dhabi FP2 1:25.178, 0.141s ahead of Verstappen.', src='BBC Sport / F1', badge='CONFIRMED', scene='f1', geo=(24.47, 54.6)),
 dict(n=13, tag='USA · SCIENCE · HEALTH', head='Ultrasound spots brain tumours', body='Caltech agent shows glioblastoma in mice, even through skull.', src='Nature Biomed. Eng.', badge='CONFIRMED', scene='brain', geo=(34.14, -118.13)),
 dict(n=14, tag='USA/CANADA · SPACE', head='Falcon 9 lofts radar sats', body='5 satellites incl. Canada\'s MDA Chorus; booster\'s 15th flight.', src='Spaceflight Now', badge='CONFIRMED', scene='rocket', geo=(28.5, -80.6)),
 dict(n=15, tag='USA · CULTURE · FILM', head='"The Odyssey" gets 19 nods', body='Record Critics Choice tally for Nolan\'s film, announced Friday.', src='Critics Choice / RTÉ', badge='CONFIRMED', scene='film', geo=(34.05, -118.4)),
]
BRIEFS = [
 ('FRANCE', 'Ten-man PSG win 10th straight, 2-0 at Toulouse', 'Reuters', 'sport', 'eu'),
 ('S.AFRICA', 'Beat Bangladesh by 123 runs, lead ODIs 2-0', 'ESPNcricinfo', 'sport', 'af'),
 ('SWITZERLAND', 'Chess: Sindarov leads Gukesh 5½–3½', 'FIDE', 'sport', 'eu'),
 ('UK/FRANCE', 'Reject Russian "call transcript" as fake', 'GOV.UK', 'politics', 'eu'),
 ('UK', 'IMO agrees shipping-emissions framework', 'EU Commission', 'climate', 'eu'),
 ('CHINA', 'MiniMax shares up to +42% on M4 model', 'SCMP', 'tech', 'as'),
 ('MEXICO', 'Judge jails Valle de Bravo mayor', 'Maya Com.', 'justice', 'am'),
 ('S.KOREA', 'Yoon drone term cut to 23 years', 'Yonhap', 'justice', 'as'),
 ('USA', 'Bolton gets 6 months over classified info', 'Politico', 'justice', 'am'),
 ('PHILIPPINES', 'VP Sara Duterte testifies at trial', 'Philstar', 'politics', 'as'),
 ('RUSSIA', 'Sarov blast kills 5 (Thu night, told Fri)', 'AP', 'disaster', 'eu'),
 ('URUGUAY', 'Mercosur chair passes to Milei', 'Rio Times', 'politics', 'am'),
 ('JAPAN/FIJI', 'Pacific Islands summit set for Yokohama', 'Jiji', 'diplomacy', 'oc'),
 ('S.AFRICA', 'Smart ID opened to permanent residents', 'Polity', 'society', 'af'),
 ('SPAIN', 'Madrid wins EU Access City Award 2027', 'EU Commission', 'society', 'eu'),
 ('CANADA', 'Jobs +24,000; jobless 6.4%', 'StatCan', 'economy', 'am'),
 ('TUNISIA', 'Migrant boat sinks, 23 dead', 'Reuters', 'disaster', 'af'),
 ('SOMALIA', 'Cholera cases hit yearly high', 'WHO / Reuters', 'health', 'af'),
 ('PAKISTAN', 'Militants seize hostages at Reko Diq', 'Reuters', 'conflict', 'as'),
 ('PAKISTAN', 'Offers to host Iran–US talks', 'The Hindu', 'diplomacy', 'as'),
 ('SAUDI', 'Houthi cruise missile intercepted 01:04 UTC', 'SPA', 'conflict', 'me'),
 ('LEBANON', 'Hezbollah supporters block Beirut roads', 'AP', 'politics', 'me'),
 ('GAZA', 'Board of Peace demands supplies flow', 'Al Jazeera', 'aid', 'me'),
 ('PARIS', '40 nations target Russia shadow fleet', 'gCaptain', 'security', 'eu'),
 ('S.KOREA', 'Kospi slides more than 5%', 'Yonhap', 'markets', 'as'),
 ('MARKETS', 'Gold −2.5%, silver −5.7%; Bitcoin tests $50k', 'ET / AP', 'markets', 'wo'),
 ('AUSTRALIA', 'Woolworths hack: 14m records exposed', 'ABC', 'tech', 'oc'),
 ('KAZAKHSTAN', 'Central bank holds at 15.75%', 'NBK', 'economy', 'as'),
 ('MOZAMBIQUE', 'Debt-relief talks advance', 'Reuters', 'economy', 'af'),
 ('DR CONGO', 'Rebel violence rages in the east', 'Reuters', 'conflict', 'af'),
 ('CUBA', 'Pilot drops leaflets over Havana', 'AP', 'politics', 'am'),
 ('SWITZERLAND', 'OSCE ministers end Lugano meeting', 'OSCE', 'diplomacy', 'eu'),
 ('TECH', 'Big Tech urges post-quantum encryption', 'Politico EU', 'tech', 'wo'),
]
NUMBERS = [('62', 'Papua toll', 'police, Fri'), ('6.00%', 'India repo', 'rate'), ('−6,000', 'US jobs', 'November'),
           ('−2.37%', 'Nasdaq', 'close'), ('41.7°C', 'Sydney', 'Airport'), ('19', 'Odyssey', 'nominations')]
TIMELINE = [('01:04', 'Saudi intercept'), ('04:44', 'RBI hike'), ('12:55', 'Falcon 9'), ('13:00', 'F1 FP2'), ('13:30', 'US payrolls'), ('14:00', 'Chess G9')]
N_TOTAL = 15 + len(BRIEFS)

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
            d.text((px + 8, py - 22), '?', font=SER_B(14), fill=(150, 20, 20))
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

# ---------------------------------------------------------------- header
d.rectangle([0, 0, W, 97], fill=NAVY)
spaced(20, 10, 'THE WORLD IN ONE DAY', SANS_B(12), GOLD, 3)
d.text((18, 26), 'Friday 4 December 2026', font=SER_B(40), fill=(250, 246, 236))
d.text((20, 74), 'Kyiv mourns, then missiles return  ·  Papua toll rises  ·  Hormuz claim unverified', font=SER_I(13), fill=(200, 206, 220))
for t, f, c, yy in [(f'{N_TOTAL} STORIES', SANS_B(20), (250, 246, 236), 14), ('6 CONTINENTS · 16 FIELDS', SANS_B(12), GOLD, 41), ('TIMES UTC', SANS_B(12), GOLD, 58), ('15 drawn · %d more inside' % len(BRIEFS), SER_I(11), (200, 206, 220), 77)]:
    d.text((1004 - tw(t, f), yy), t, font=f, fill=c)
d.rectangle([0, 97, W, 100], fill=RED)

# numbers band
d.rectangle([0, 100, W, 147], fill=PAPER)
d.text((20, 105), 'FRIDAY IN NUMBERS', font=SANS_B(11), fill=RED)
cw = (W - 40) / len(NUMBERS)
for i, (big, a, b) in enumerate(NUMBERS):
    x0 = 20 + i * cw
    if i: d.line([x0 - 6, 120, x0 - 6, 143], fill=LINE)
    fb = SER_B(18); d.text((x0, 120), big, font=fb, fill=INK)
    xx = x0 + tw(big, fb) + 6
    d.text((xx, 121), a, font=SANS(10), fill=GREY); d.text((xx, 132), b, font=SANS(10), fill=GREY)

# timeline
d.rectangle([0, 147, W, 168], fill=TEAL)
d.text((20, 151), 'TIMELINE UTC', font=SANS_B(11), fill=(250, 220, 140))
x = 120
segs = []
for t, lab in TIMELINE: segs.append((t, lab))
total = sum(tw(t + ' ', SANS_B(12)) + tw(l, SANS(12)) for t, l in segs)
gap = (1004 - 120 - total) / (len(segs) - 1 + 0.0001)
for t, lab in segs:
    d.text((x, 151), t, font=SANS_B(12), fill='white')
    x2 = x + tw(t + ' ', SANS_B(12)); d.text((x2, 151), lab, font=SANS(12), fill=(230, 240, 240))
    xe = x2 + tw(lab, SANS(12)); x = xe + gap
    if x < 1000: d.text((xe + gap / 2 - 3, 150), '·', font=SANS_B(12), fill=(180, 220, 220))

# ---------------------------------------------------------------- cards
def card(c, x, y, w, h, big):
    global d
    d.rounded_rectangle([x, y, x + w, y + h], 4, fill=PAPER, outline=LINE)
    ih = 60 if big else 37
    tmp = Image.new('RGB', (w - 12, ih), PAPER); keep = d; d = ImageDraw.Draw(tmp)
    scene(c['scene'], 0, 0, w - 12, ih); d = keep; im.paste(tmp, (x + 6, y + 6))
    r = 12 if big else 10
    d.ellipse([x + 10, y + 10, x + 10 + 2 * r, y + 10 + 2 * r], fill=RED, outline='white', width=2)
    t = str(c['n']); f = SANS_B(13 if big else 11); d.text((x + 10 + r - tw(t, f) / 2, y + 10 + r - (8 if big else 7)), t, font=f, fill='white')
    yy = y + ih + (11 if big else 7)
    d.text((x + 8, yy), c['tag'], font=SANS_B(10 if big else 9), fill=TEAL); yy += 13 if big else 11
    sz = 18 if big else 14
    while tw(c['head'], SER_B(sz)) > w - 16: sz -= 1
    fh = SER_B(sz); d.text((x + 8, yy), c['head'], font=fh, fill=INK); yy += sz + (5 if big else 3)
    fb = SER(11 if big else 10); lh = 13 if big else 12
    lines = wrap(c['body'], fb, w - 16)
    room = int((y + h - 16 - yy) // lh)
    assert len(lines) <= room, (c['n'], lines, room)
    for ln in lines:
        d.text((x + 8, yy), ln, font=fb, fill=(60, 58, 56)); yy += lh
    fs = SER_I(9); d.text((x + 8, y + h - 15), c['src'], font=fs, fill=GREY)
    b = c['badge']; fbg = SANS_B(8); bw = tw(b, fbg) + 10
    d.rounded_rectangle([x + w - 8 - bw, y + h - 16, x + w - 8, y + h - 5], 2, fill=BADGE[b])
    d.text((x + w - 8 - bw + 5, y + h - 15), b, font=fbg, fill='white')

for i, c in enumerate(LEADS): card(c, 16 + i * 333, 176, 324, 168, True)
for i, c in enumerate(CARDS):
    r, k = divmod(i, 4)
    card(c, 16 + k * 250, 352 + r * 122, 242, 114, False)

# ---------------------------------------------------------------- map
MX, MY, MW, MH = 16, 720, 330, 228
d.rounded_rectangle([MX, MY, MX + MW, MY + MH], 4, fill=(226, 236, 240), outline=LINE)
d.text((MX + 10, MY + 8), 'WHERE IT HAPPENED', font=SANS_B(11), fill=INK)
fi = SER_I(9); t = 'pins 1–15'; d.text((MX + MW - 10 - tw(t, fi), MY + 9), t, font=fi, fill=GREY)
mx0, my0, mw, mh = MX + 8, MY + 26, MW - 16, MH - 46
def proj(lat, lon):
    return mx0 + (lon + 170) / 360 * mw, my0 + (75 - lat) / 132 * mh
geo = json.load(open(os.path.join(HERE, 'land.geojson')))
for ft in geo['features']:
    g = ft['geometry']; polys = [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates']
    for p in polys:
        ring = [proj(la, lo) for lo, la in p[0] if la > -57]
        if len(ring) > 2: d.polygon(ring, fill=(170, 196, 160), outline=(140, 168, 132))
placed = []
for c in LEADS + CARDS:
    bx, by = proj(*c['geo'])
    for ox, oy in [(0, 0), (14, 0), (-14, 0), (0, 14), (0, -14), (14, 14), (-14, 14), (14, -14), (-14, -14), (28, 0), (-28, 0), (0, 28)]:
        px, py = bx + ox, by + oy
        if all((px - a) ** 2 + (py - b) ** 2 >= 15 ** 2 for a, b in placed): break
    if (px, py) != (bx, by): d.line([bx, by, px, py], fill=RED, width=1); d.ellipse([bx - 2, by - 2, bx + 2, by + 2], fill=RED)
    placed.append((px, py))
    d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline='white', width=1)
    t = str(c['n']); f = SANS_B(8); d.text((px - tw(t, f) / 2, py - 5), t, font=f, fill='white')
d.rectangle([MX + 4, MY + 4, MX + 150, MY + 22], fill=(226, 236, 240)); d.text((MX + 10, MY + 8), 'WHERE IT HAPPENED', font=SANS_B(11), fill=INK)
d.text((MX + 10, MY + MH - 16), 'Pins shifted where close; ticks mark exact spots', font=SER_I(9), fill=GREY)

# ---------------------------------------------------------------- also list
AX, AY, AW, AH = 356, 720, 650, 228
d.rounded_rectangle([AX, AY, AX + AW, AY + AH], 4, fill=PAPER, outline=LINE)
d.text((AX + 10, AY + 8), 'ALSO ON FRIDAY 4 DECEMBER', font=SANS_B(12), fill=INK)
t = '16–%d' % N_TOTAL; f = SER_B(12); d.text((AX + AW - 10 - tw(t, f), AY + 8), t, font=f, fill=RED)
half = (len(BRIEFS) + 1) // 2
for i, (place, txt, src, fld, reg) in enumerate(BRIEFS):
    col, row = divmod(i, half)
    x0 = AX + 10 + col * 322; y0 = AY + 28 + row * 11.6
    n = str(16 + i)
    d.text((x0, y0), n, font=SANS_B(9), fill=RED)
    xp = x0 + 18; d.text((xp, y0), place, font=SANS_CB(9), fill=INK)
    xp += tw(place, SANS_CB(9)) + 5
    rest = txt + ' — ' + src
    f = SER(9)
    while tw(rest, f) > x0 + 312 - xp and ' — ' in rest: rest = txt
    d.text((xp, y0), rest, font=f, fill=(55, 55, 55))

# ---------------------------------------------------------------- coverage + date check
REG = {'eu': 0, 'as': 0, 'me': 0, 'af': 0, 'am': 0, 'oc': 0}
regmap = {1: 'eu', 2: 'as', 3: 'me', 4: 'as', 5: 'am', 6: 'am', 7: 'as', 8: 'am', 9: 'af', 10: 'oc', 11: 'eu', 12: 'me', 13: 'am', 14: 'am', 15: 'am'}
for v in regmap.values(): REG[v] += 1
for b in BRIEFS:
    if b[4] in REG: REG[b[4]] += 1
d.rectangle([0, 954, W, 956], fill=NAVY)
cov = 'COVERAGE   Europe %d · Asia %d · Middle East %d · Africa %d · Americas %d · Oceania %d  ·  16 FIELDS  war, conflict, energy, economy, markets, justice, politics, labour, climate, weather, disaster, health, science, space, sport, culture' % (REG['eu'], REG['as'], REG['me'], REG['af'], REG['am'], REG['oc'])
assert tw(cov, SANS_C(9)) < 992, tw(cov, SANS_C(9)); d.text((16, 959), cov, font=SANS_C(9), fill=NAVY)
fd = SERS = SER(9)
dc = 'DATE CHECK — not 4 Dec, left out: Gonzalez lands in Caracas · Ethiopia constitution vote · Art Basel opens (all 3 Dec). MiniMax model out 3 Dec: only Friday\'s share jump shown. Kyiv toll, Sarov blast: earlier events, labelled.'
yy = 973
L = wrap(dc, fd, 670); assert len(L) <= 2, L
for ln in L: d.text((16, yy), ln, font=fd, fill=INK); yy += 12
for i, (t, c) in enumerate([('CONFIRMED 2+ outlets · OFFICIAL govt/court/agency', GREY), ('CLAIM one side, unverified · REPORTED single source', GREY), ('Drawings are illustrations, not photos.', GREY)]):
    d.text((700, 973 + i * 12), t, font=SANS(9), fill=c)
d.text((16, 1010), 'THE WORLD IN ONE DAY — Friday 4 December 2026 · %d stories · sources as labelled' % N_TOTAL, font=SANS_B(9), fill=NAVY)

out = os.path.join(HERE, '..', 'entry.png')
im.save(out, optimize=True)
print(out, os.path.getsize(out))
