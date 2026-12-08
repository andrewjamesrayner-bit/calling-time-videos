# word fixups
_m = {"bard.": "barred.", "TB": "TV", "predators": "Creditors", "your": "you're"}
_o = []
for _w in WORDS:
    _w = list(_w); _w[0] = _m.get(_w[0], _w[0]).replace("\"", "")
    if _w[0] == 'Ah,': continue
    if _o and re.match(r'^[.,]\d', _w[0]): _o[-1][0] += _w[0]; _o[-1][2] = _w[2]; continue
    _o.append(_w)
WORDS[:] = _o

# ================= JAMIE'S ITALIAN story =================
OLIVE = (0.45, 0.55, 0.20)
WOOD = (0.72, 0.52, 0.30)

def topcard(c):
    rrect(c, 60, 150, W - 120, 210, 34, fill=WHITE, stroke=INK, lw=8)
    text(c, "TV CHEF'S RESTAURANTS LEFT", W / 2, 215, 48, INK)
    sp_ = 22
    tot = tw(c, "£83M", 76) + tw(c, "OWED", 76) + sp_
    x = W / 2 - tot / 2
    text(c, "£83M", x, 298, 76, RED, align="left"); x += tw(c, "£83M", 76) + sp_
    text(c, "OWED", x, 298, 76, INK, align="left")

HL0 = {"barred", "oi", "gone", "crowded", "administrators", "airport", "saddened", "arrives", "money"}
GOLDW0 = {"eighty-three", "million", "pounds", "twenty-two", "two", "thousand", "eight", "twenty", "nineteen", "three", "thirty-nine", "twenty-five",
          "£83", "22", "2008", "2019", "1,000", "£39", "£25"}
HL = {h.strip(".") for h in HL0}; GOLDW = {g.strip(".") for g in GOLDW0}
CL = 13
SPIT_LI, SPIT_WORD, SPIT_BADGE = 6, "Gatwick", "AN AIRPORT?!"
MORAL_LI, MORAL_WORD, MORAL_BADGE = 11, "bill", "WATCH THE BILL"
LABELS = {"smug": "MAMMA MIA", "facepalm": "OH NO", "wince": "OOF", "jaw": "BLIMEY"}
PUNCHW = [(0, "Gone"), (3, "next"), (4, "administrators"), (5, "gone"), (8, "alone"), (9, "own")]

SPEC = [
    ("hook", 0, None), ("launch", 1, None), ("boom", 2, None), ("crowd", 3, None), ("admin", 4, None),
    ("closed", 5, None), ("spit", 6, "Gatwick"), ("owed", 7, None), ("bank", 8, None), ("jamie", 9, None),
    ("fair", 10, None), ("moral", 11, None), ("bell", 12, None), ("cheeky", 13, None),
]

def reactions():
    return [
        (W_(3, "next") + 0.1, W_(3, "next") + 1.1, "facepalm", 895, 560),
        (W_(5, "gone") + 0.05, W_(5, "gone") + 1.1, "wince", 170, 560),
        (W_(9, "own") + 0.05, W_(9, "own") + 1.1, "jaw", 895, 560),
    ]

def chef(c, x, s=1.0, mouth="grin", brow="raised", pose=None, eyes="open"):
    hd = man(c, x, hip(s), s, pose or P(ra=(-150, -110), la=(30, 20)), mouth=mouth, brow=brow, eyes=eyes)
    hx, hy = hd["head"]
    rrect(c, hx - 55 * s, hy - 130 * s, 110 * s, 70 * s, 20 * s, fill=WHITE, stroke=INK, lw=6)
    circle(c, hx - 30 * s, hy - 135 * s, 36 * s, fill=WHITE, stroke=INK, w=6); circle(c, hx + 30 * s, hy - 135 * s, 36 * s, fill=WHITE, stroke=INK, w=6)
    return hd

def plate(c, x, y, s=1.0, food="pasta"):
    c.save(); c.translate(x, y); c.scale(s, s)
    if food == "board":
        rrect(c, -150, -30, 300, 60, 14, fill=WOOD, stroke=INK, lw=6)
        for j in range(4): circle(c, -90 + j * 60, -40, 20, fill=[RED, OLIVE, GOLD, RED][j], stroke=INK, w=4)
    else:
        circle(c, 0, 0, 110, fill=WHITE, stroke=INK, w=7)
        for j in range(7):
            c.save(); setc(c, GOLD); c.set_line_width(8); c.arc(math.sin(j) * 20, math.cos(j * 2) * 15, 30 + j * 5, j, j + 3.5); c.stroke(); c.restore()
        circle(c, 10, -5, 18, fill=RED, stroke=INK, w=4)
    c.restore()

def bottle_oil(c, x, base, s=1.0):
    c.save(); c.translate(x, base); c.scale(s, s)
    rrect(c, -45, -220, 90, 220, 20, fill=OLIVE, stroke=INK, lw=6); rrect(c, -18, -290, 36, 80, 8, fill=OLIVE, stroke=INK, lw=6)
    c.restore()

def story(c, name, t, d, li, s0, tm):
    if name == "hook":
        floor(c)
        k = clamp(t / 0.25)
        counter(c, W / 2, lerp(200, 540, ease(k)), "£", int(83 * clamp(t / 1.2)), "M", 1.0, size=170, col=RED)
        if k >= 1: hitshake(tm, s0 + 0.25, 22)
        for j in range(5):
            x = 140 + j * 200; fall = ease(clamp((t - 0.6 - j * 0.15) / 0.4))
            building(c, x, GROUND, 170, 260, "", sign=RED, k=fall, t=t)
        tg = W_(0, "Gone") - s0
        if t > tg: stamp(c, "22 RESTAURANTS GONE", W / 2, 1450, clamp((t - tg) / 0.18), size=70)
    elif name == "launch":
        floor(c)
        chef(c, 340, 1.0)
        badge(c, 230, 470, "2008", ph(t, 0.05, 0.25), size=64)
        building(c, 780, GROUND, 380, 420, "ITALIAN", sign=OLIVE, k=0.0, t=t)
        badge(c, W / 2, 1500, "TV CHEF OPENS UP", ph(t, 0.4, 0.25), fill=GREEN, col=WHITE, size=60)
    elif name == "boom":
        floor(c)
        plate(c, 260, 700, 1.0 * pop(ph(t, W_(2, "Pasta") - s0, 0.3)))
        bottle_oil(c, 560, 850, pop(ph(t, W_(2, "olive") - s0, 0.3)))
        plate(c, 830, 780, 0.9 * pop(ph(t, W_(2, "wooden") - s0, 0.3)), food="board")
        tw_ = W_(2, "Every") - s0
        if t > tw_:
            for j in range(4):
                man(c, 160 + j * 250, hip(0.5), 0.5, P(ra=(-150, -120), la=(150, 120)), mouth="grin", brow="raised")
            badge(c, W / 2, 1500, "EVERY HIGH STREET", ph(t, tw_, 0.25), fill=GOLD, size=64)
    elif name == "crowd":
        floor(c)
        labs = [("BURGERS", W_(3, "Burgers")), ("PIZZA", W_(3, "Pizza")), ("ITALIAN", W_(3, "Another"))]
        building(c, 540, GROUND, 300, 380, "JAMIE'S", sign=OLIVE, k=0.0, t=t)
        for j, (lb, ts) in enumerate(labs):
            if t > ts - s0:
                x = [180, 900, 900][j]; h = [330, 330, 200][j]; base = GROUND if j < 2 else GROUND - 380
                if j == 2: x = 180; base = GROUND - 380
                k = ease(clamp((t - (ts - s0)) / 0.25))
                building(c, x, base if j < 2 else GROUND, 240, h if j < 2 else 250, lb, sign=[RED, GOLD, BLUE][j], k=0.0, t=t)
        tc = W_(3, "crowded") - s0
        badge(c, W / 2, 1500, "CROWDED MARKET", ph(t, tc, 0.25), fill=RED, col=WHITE, size=64)
    elif name == "admin":
        floor(c)
        badge(c, 250, 470, "MAY 2019", ph(t, 0.05, 0.25), size=58)
        chef(c, 330, 0.95, mouth="frown", brow="worried")
        for j in range(2):
            man(c, 720 + j * 180, hip(0.85), 0.85, P(ra=(-60, -30), la=(60, 30)), outfit="tycoon", mouth="flat", brow="neutral")
            rrect(c, 690 + j * 180, 860, 80, 60, 6, fill=GREY, stroke=INK, lw=5)
        ta = W_(4, "administrators") - s0
        if t > ta: stamp(c, "ADMINISTRATION", W / 2, 1450, clamp((t - ta) / 0.18), size=76); hitshake(tm, s0 + ta + 0.1, 18)
    elif name == "closed":
        floor(c)
        counter(c, 640, 480, "", int(22 * clamp(t / 0.9)), " CLOSED", 1.0, size=110, col=RED)
        for j in range(4):
            building(c, 150 + j * 260, GROUND, 220, 280, "CLOSED", sign=GREY, k=0.0, t=t)
        tg = W_(5, "gone") - s0
        if t > tg: stamp(c, "~1,000 JOBS GONE", W / 2, 1450, clamp((t - tg) / 0.18), size=76)
    elif name == "owed":
        floor(c)
        counter(c, W / 2, 620, "£", int(83 * clamp(t / 1.0)), "M", 1.0, size=180, col=RED)
        for j in range(4):
            man(c, 150 + j * 260, hip(0.6), 0.6, P(ra=(-150, -60), la=(30, 20)), mouth="frown", brow="angry")
            rrect(c, 110 + j * 260, 760, 80, 100, 6, fill=WHITE, stroke=INK, lw=5); text(c, "IOU", 150 + j * 260, 820, 30, INK)
        badge(c, W / 2, 1500, "OWED TO CREDITORS", ph(t, 0.3, 0.25), fill=GOLD, size=60)
    elif name == "bank":
        floor(c)
        poly(c, [(300, 560), (540, 430), (780, 560)], fill=LGREY, stroke=INK, lw=8)
        rrect(c, 320, 560, 440, 380, 0, fill=WHITE, stroke=INK, lw=8)
        for j in range(4): rrect(c, 360 + j * 100, 600, 40, 320, 6, fill=LGREY, stroke=INK, lw=5)
        text(c, "BANK", 540, 540, 54, INK)
        counter(c, W / 2, 1040, "£", int(39 * clamp((t - 0.3) / 0.9)), "M", 1.0, size=130, col=RED)
        ta = W_(8, "alone") - s0
        if t > ta: badge(c, W / 2, 1500, "NEARLY HALF OF IT", ph(t, ta, 0.25), fill=RED, col=WHITE, size=60)
    elif name == "jamie":
        floor(c)
        to = W_(9, "own") - s0
        chef(c, 540, 1.0, mouth="scream" if t > to else "o", brow="worried", eyes="wide", pose=P(la=(155, 125), ra=(-155, -125)))
        for j in range(8):
            coin(c, 140 + j * 110, 400 + ((t * 700 + j * 150) % 700), 34, spin=t * 6 + j)
        counter(c, W / 2, 1380, "£", int(25 * clamp((t - 0.5) / 1.0)), "M", 1.0, size=120, col=RED)
        if t > to: badge(c, W / 2, 1530, "HIS OWN MONEY", ph(t, to, 0.25), fill=GOLD, size=60)
    elif name == "fair":
        floor(c)
        badge(c, W / 2, 480, "IN FAIRNESS...", ph(t, 0.05, 0.25), fill=WHITE, size=80)
        chef(c, 540, 0.9, mouth="frown", brow="worried", pose=P(ra=(-60, -40), la=(60, 40)))
        circle(c, 640, 640, 0, fill=None)
        badge(c, W / 2, 1500, "“DEEPLY SADDENED”", ph(t, d * 0.3, 0.25), fill=GOLD, size=60)
