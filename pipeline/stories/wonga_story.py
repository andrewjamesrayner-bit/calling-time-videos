
# ================= WONGA story =================
for _i, _w in enumerate(WORDS):
    if _i == 0 and _w[0] == "5": _w[0] = "5,853"
    elif _i == 1 and _w[0].startswith(",853"): _w[0] = "PERCENT."
    elif _w[0].lower().startswith("papex"): _w[0] = "puppets."
    elif _w[0] == "WONGA": _w[0] = "Wonga"
    elif _w[0] == "WONGA.": _w[0] = "Wonga."
def topcard(c):
    rrect(c, 60, 150, W - 120, 210, 34, fill=WHITE, stroke=INK, lw=8)
    text(c, "PAYDAY LOANS AT", W / 2, 215, 56, INK)
    sp_ = 22
    tot = tw(c, "5,853%", 76) + tw(c, "INTEREST", 76) + sp_
    x = W / 2 - tot / 2
    text(c, "5,853%", x, 298, 76, RED, align="left"); x += tw(c, "5,853%", 76) + sp_
    text(c, "INTEREST", x, 298, 76, INK, align="left")

HL = {"percent.", "barred", "barred.", "oi", "exist.", "up.", "business.", "losses.", "administration.", "refund.", "puppets."}
GOLDW = {"five", "thousand,", "thousand", "eight", "hundred", "fifty-three", "percent.", "percent", "2012,", "twenty", "twelve,",
         "eighty-four", "million", "two", "point", "six", "220", "three", "thirty", "eighteen.", "ninety-nine"}
CL = 15
SPIT_LI, SPIT_WORD, SPIT_BADGE = 6, "up", "FAKE LAWYERS?!"
MORAL_LI, MORAL_WORD, MORAL_BADGE = 13, "refund", "THEY COME BACK FOR A REFUND"
LABELS = {"smug": "KERCHING", "facepalm": "OH NO", "wince": "OOF"}
PUNCHW = [(0, "Wonga"), (3, "puppets"), (5, "exist"), (7, "business"), (9, "customers"), (11, "administration"), (13, "refund")]
WPUR = (0.45, 0.20, 0.60)

SPEC = [
    ("rate", 0, None),
    ("lender", 1, None),
    ("minutes", 2, None),
    ("puppets", 3, None),
    ("profit", 4, None),
    ("letters", 5, None),
    ("spit", 6, "up"),
    ("arch", 7, None),
    ("cap", 8, None),
    ("writeoff", 9, None),
    ("losses", 10, None),
    ("admin", 11, None),
    ("fair", 12, None),
    ("moral", 13, None),
    ("bell", 14, None),
    ("cheeky", 15, None),
]

def reactions():
    return [
        (W_(4, "profit") + 0.05, W_(4, "profit") + 1.2, "smug", 895, 560),
        (W_(5, "exist") + 0.05, W_(5, "exist") + 1.1, "facepalm", 170, 560),
        (W_(11, "administration") + 0.0, W_(11, "administration") + 1.1, "wince", 895, 560),
    ]

def phone(c, x, y, s=1.0, ang=0, scr=(0.75, 0.85, 0.95)):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    rrect(c, -60, -110, 120, 220, 18, fill=INK)
    rrect(c, -50, -95, 100, 180, 10, fill=scr)
    c.restore()

def letter(c, x, y, s=1.0, ang=0, head="LAW FIRM"):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    rrect(c, -150, -200, 300, 400, 8, fill=WHITE, stroke=INK, lw=7)
    text(c, head, 0, -140, 34, INK)
    for j in range(6): line(c, [(-110, -80 + j * 45), (110 - (j % 3) * 30, -80 + j * 45)], 6, GREY)
    c.restore()

def puppet(c, x, y, s=1.0, bob=0.0, col=(0.95, 0.7, 0.3)):
    # generic sock-style puppet of our own design
    c.save(); c.translate(x, y + bob); c.scale(s, s)
    rrect(c, -60, -40, 120, 200, 50, fill=col, stroke=INK, lw=7)
    circle(c, -22, -5, 14, fill=WHITE, stroke=INK, w=5); circle(c, 22, -5, 14, fill=WHITE, stroke=INK, w=5)
    circle(c, -20, -3, 6, fill=INK, stroke=None); circle(c, 24, -3, 6, fill=INK, stroke=None)
    rrect(c, -35, 30, 70, 22 + 10 * abs(math.sin(bob * 0.2)), 10, fill=RED, stroke=INK, lw=5)
    c.restore()

def story(c, name, t, d, li, s0, tm):
    if name == "rate":
        floor(c)
        # action hook: a giant percentage counter slams in and rockets up
        k = clamp(t / 0.25)
        counter(c, W / 2, lerp(200, 560, ease(k)), "", int(5853 * clamp(t / 1.6)), "%", 1.0, size=190, col=RED)
        if k >= 1: hitshake(tm, s0 + 0.25, 22)
        man(c, 540, hip(1.0), 1.0, P(ra=(-150, -120), la=(150, 120)), mouth="scream", brow="worried")
        tw_ = W_(0, "Wonga") - s0
        if t > tw_: badge(c, W / 2, 1500, "INTEREST RATE", ph(t, tw_, 0.25), fill=GOLD, size=72)
    elif name == "lender":
        floor(c)
        building(c, 300, GROUND, 480, 520, "WONGA", sign=WPUR)
        badge(c, 860, 520, "No.1 PAYDAY", ph(t, W_(1, "biggest") - s0, 0.25), fill=GOLD, size=52, rot=0.06)
        for j in range(4):
            coin(c, 860 + math.sin(t * 3 + j) * 40, 700 + j * 90, 40, spin=t * 4 + j)
    elif name == "minutes":
        floor(c)
        man(c, 380, hip(1.0), 1.0, P(ra=(-60, -40), la=(40, 20)), mouth="grin", brow="raised")
        phone(c, 500, 760, 1.0, 0.1)
        k = clamp((t - 0.3) / 0.6)
        for j in range(5):
            note(c, lerp(560, 850, k) + j * 25, lerp(760, 520 + j * 40, k), 0.8, 0.2 * j)
        badge(c, 820, 1000, "IN MINUTES", ph(t, W_(2, "minutes") - s0, 0.25), fill=GREEN, col=WHITE, size=56)
    elif name == "puppets":
        floor(c)
        rrect(c, 140, 420, 800, 560, 24, fill=INK)
        rrect(c, 170, 450, 740, 500, 14, fill=(0.6, 0.8, 0.95))
        tp = W_(3, "puppets") - s0
        if t > tp - 0.2:
            puppet(c, 400, 640, 1.0, math.sin(t * 9) * 12)
            puppet(c, 680, 640, 1.0, math.cos(t * 9) * 12, col=(0.6, 0.8, 0.5))
        rrect(c, 420, 980, 240, 30, 6, fill=INK)
        if t > tp: badge(c, W / 2, 1500, "TV ADS", ph(t, tp, 0.25), fill=GOLD, size=72)
    elif name == "profit":
        floor(c)
        badge(c, 200, 470, "2012", ph(t, 0.05, 0.25), size=70)
        counter(c, W / 2, 700, "£", int(84 * clamp(t / 1.0)), "M", 1.0, size=170, col=GREEN)
        badge(c, W / 2, 840, "PROFIT", ph(t, 0.4, 0.25), fill=WHITE, size=60)
        man(c, 540, hip(0.8), 0.8, P(ra=(-150, -120), la=(150, 120)), outfit="tycoon", mouth="grin", brow="raised")
        for j in range(8):
            coin(c, 120 + j * 120, 380 + ((t * 600 + j * 170) % 700), 34, spin=t * 5 + j)
    elif name == "letters":
        floor(c)
        te = W_(5, "exist") - s0
        letter(c, 360, 760, 1.0, -0.08, "SMITH & CO")
        letter(c, 720, 780, 1.0, 0.1, "LAW LTD")
        man(c, 540, hip(0.6), 0.6, P(ra=(-40, -20), la=(40, 20)), mouth="o", brow="worried")
        if t > te:
            stamp(c, "NOT REAL", W / 2, 760, clamp((t - te) / 0.18), size=110); hitshake(tm, s0 + te + 0.1, 16)
    elif name == "arch":
        floor(c)
        # a generic bishop figure: mitre shape, not a likeness
        man(c, 360, hip(1.0), 1.0, P(ra=(-140, -90), la=(30, 20)), mouth="frown", brow="worried")
        poly(c, [(300, 330), (420, 330), (390, 230), (360, 200), (330, 230)], fill=WHITE, stroke=INK, lw=7)
        line(c, [(360, 210), (360, 320)], 6, GOLD)
        building(c, 640, GROUND, 340, 360, "WONGA", sign=WPUR)
        to = W_(7, "business") - s0
        if t > to: stamp(c, "OUT OF BUSINESS?", W / 2, 1450, clamp((t - to) / 0.18), size=70, rot=-0.08)
        badge(c, 360, 1000, "THE ARCHBISHOP", ph(t, 0.2, 0.25), fill=WHITE, size=48)
    elif name == "cap":
        floor(c)
        tc = W_(8, "capped") - s0
        k = ease(clamp((t - tc) / 0.3))
        counter(c, W / 2, 660, "", 5853 if t < tc else int(lerp(5853, 1300, k)), "%", 1.0, size=150, col=RED)
        rrect(c, 160, lerp(200, 520, k), 760, 60, 10, fill=GREY, stroke=INK, lw=8)
        text(c, "PRICE CAP", W / 2, lerp(240, 560, k), 44, INK)
        if t > tc: hitshake(tm, s0 + tc + 0.3, 16)
        badge(c, W / 2, 1500, "THE REGULATOR", ph(t, 0.2, 0.25), fill=GOLD, size=64)
    elif name == "writeoff":
        floor(c)
        counter(c, W / 2, 560, "£", int(220 * clamp(t / 1.0)), "M", 1.0, size=150, col=RED)
        badge(c, W / 2, 690, "WRITTEN OFF", ph(t, 0.4, 0.25), fill=WHITE, size=60)
        tc = W_(9, "three") - s0
        for j in range(5):
            x_ = 140 + j * 200
            man(c, x_, hip(0.6), 0.6, P(ra=(-150, -120), la=(150, 120)) if t > tc else P(ra=(-30, -20), la=(30, 20)),
                mouth="grin" if t > tc else "flat", brow="raised")
        if t > tc: badge(c, W / 2, 1500, "330,000 CUSTOMERS", ph(t, tc, 0.25), fill=GOLD, size=64)
    elif name == "losses":
        floor(c)
        k = clamp(t / max(0.8, d * 0.6))
        line(c, [(160, 520), (160, 1060), (920, 1060)], 8, INK)
        pts = [(180 + j * 75, 560 + (j ** 1.7) * 14 * k) for j in range(10)]
        line(c, pts, 14, RED)
        tf = W_(10, "flood") - s0
        if t > tf:
            for j in range(10):
                letter(c, 200 + (j * 97) % 700, 300 + ((t - tf) * 900 + j * 80) % 800, 0.35, 0.3 * math.sin(j), "CLAIM")
            badge(c, W / 2, 1500, "COMPENSATION CLAIMS", ph(t, tf, 0.25), fill=RED, col=WHITE, size=56)
    elif name == "admin":
        floor(c)
        ta = W_(11, "administration") - s0
        building(c, 300, GROUND, 480, 520, "WONGA", sign=WPUR)
        badge(c, 220, 470, "AUG 2018", ph(t, 0.05, 0.25), size=60)
        if t > ta: stamp(c, "ADMINISTRATION", W / 2, 1450, clamp((t - ta) / 0.18), size=70, rot=-0.1); hitshake(tm, s0 + ta + 0.1, 18)
    elif name == "fair":
        floor(c)
        badge(c, W / 2, 480, "IN FAIRNESS...", ph(t, 0.05, 0.25), fill=WHITE, size=80)
        counter(c, W / 2, 760, "", int(99 * clamp((t - 0.4) / 0.8)), "%", 1.0, size=170, col=GREEN)
        badge(c, W / 2, 900, "SATISFIED (SAID WONGA)", ph(t, d * 0.4, 0.25), fill=GOLD, size=50)
