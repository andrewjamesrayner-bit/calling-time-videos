# word fixups
_m = {"Haudens.": "Howdens.", "shocks": "shops", "I'm": "Time,", "called": "culled", "shat": "chef", "bard.": "barred.", "your": "you're"}
_o = []
for _w in WORDS:
    _w = list(_w)
    if _o and (_w[0].startswith(",") or _w[0].startswith(".")) and len(_w[0]) > 1 and _w[0][1].isdigit():
        _o[-1] = [_o[-1][0] + _w[0], _o[-1][1], _w[2]]; continue
    _w[0] = _m.get(_w[0], _w[0])
    _o.append(_w)
WORDS[:] = _o

# ================= BERNARD MATTHEWS story =================
def topcard(c):
    rrect(c, 60, 150, W - 120, 210, 34, fill=WHITE, stroke=INK, lw=8)
    text(c, "TURKEY FIRM'S PENSION", W / 2, 215, 52, INK)
    sp_ = 22
    tot = tw(c, "GOT", 76) + tw(c, "£0", 76) + sp_
    x = W / 2 - tot / 2
    text(c, "GOT", x, 298, 76, INK, align="left"); x += tw(c, "GOT", 76) + sp_
    text(c, "£0", x, 298, 76, RED, align="left")

HL = {"barred", "barred.", "oi", "outbreak.", "bins.", "twizzlers.", "year.", "nothing.", "administration.", "christmas.", "unreasonably."}
GOLDW = {"one", "hundred", "fifty-nine", "thousand", "159,000", "fifty", "seven", "million", "2007.", "twenty", "seven.", "2013,", "thirteen,",
         "twenty-five", "pounds.", "pounds", "percent", "2016.", "sixteen.", "eighty-seven", "half", "two", "seventy-five", "thirteen", "point", "nine", "£25", "£87.5", "£75", "£13.9", "20%", "2,000"}
CL = 15
SPIT_LI, SPIT_WORD, SPIT_BADGE = 7, "year", "20% A YEAR?!"
MORAL_LI, MORAL_WORD, MORAL_BADGE = 13, "christmas", "NEVER TRUST 'HERE FOR CHRISTMAS'"
LABELS = {"smug": "KERCHING", "facepalm": "OH NO", "wince": "OOF"}
PUNCHW = [(0, "outbreak"), (3, "flu"), (4, "bins"), (5, "Twizzlers"), (8, "administration"), (10, "nothing"), (11, "profit"), (13, "Christmas")]
TBROWN = (0.55, 0.35, 0.20)

SPEC = [
    ("hook", 0, None), ("king", 1, None), ("farms", 2, None), ("flu", 3, None), ("sheds", 4, None),
    ("chef", 5, None), ("loan", 6, None), ("spit", 7, "year"), ("prepack", 8, None), ("buyer", 9, None),
    ("pension", 10, None), ("profit", 11, None), ("fair", 12, None), ("moral", 13, None), ("bell", 14, None), ("cheeky", 15, None),
]

def reactions():
    return [
        (W_(4, "bins") + 0.05, W_(4, "bins") + 1.1, "facepalm", 895, 560),
        (W_(10, "nothing") + 0.05, W_(10, "nothing") + 1.2, "wince", 170, 560),
        (W_(11, "profit") + 0.05, W_(11, "profit") + 1.2, "smug", 895, 560),
    ]

def turkey(c, x, base, s=1.0, bob=0.0, scared=False):
    c.save(); c.translate(x, base + bob); c.scale(s, s)
    # tail fan
    for j in range(5):
        a = -2.4 + j * 0.35
        poly(c, [(0, -120), (math.cos(a) * 150, -120 + math.sin(a) * 150), (math.cos(a + 0.3) * 150, -120 + math.sin(a + 0.3) * 150)],
             fill=[(0.8, 0.45, 0.2), (0.6, 0.35, 0.15)][j % 2], stroke=INK, lw=5)
    circle(c, 20, -100, 70, fill=TBROWN, stroke=INK, w=7)
    line(c, [(0, -30), (0, 0)], 7, INK); line(c, [(40, -30), (40, 0)], 7, INK)
    line(c, [(70, -130), (90, -210)], 22, TBROWN)
    circle(c, 95, -220, 30, fill=TBROWN, stroke=INK, w=6)
    poly(c, [(120, -225), (150, -215), (120, -205)], fill=GOLD, stroke=INK, lw=4)
    circle(c, 110, -200, 9, fill=RED, stroke=None)
    circle(c, 100, -230, 9 if scared else 6, fill=WHITE if scared else INK, stroke=INK, w=3)
    c.restore()

def shed(c, x, base, w=520, h=300, holes=False, t=0):
    poly(c, [(x - w / 2, base), (x - w / 2, base - h), (x, base - h - 120), (x + w / 2, base - h), (x + w / 2, base)], fill=LGREY, stroke=INK, lw=8)
    if holes:
        for j, (hx, hy) in enumerate([(-150, -200), (60, -120), (170, -250), (-40, -330)]):
            circle(c, x + hx, base + hy, 26, fill=INK, stroke=None)
        for j in range(4):
            circle(c, x - 20 + j * 12, base - h - 60 + ((t * 400 + j * 50) % 300), 7, fill=BLUE, stroke=None)

def gull(c, x, y, s=1.0, flap=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    line(c, [(-60, -10 * math.sin(flap)), (-20, 0), (0, 10), (20, 0), (60, -10 * math.sin(flap))], 8, INK)
    c.restore()

def jar2(c, x, base, fill, label="PENSION", col=GREEN):
    rrect(c, x - 130, base - 340, 260, 340, 30, fill=WHITE, stroke=INK, lw=8)
    if fill > 0: rrect(c, x - 118, base - 12 - 316 * fill, 236, 316 * fill, 20, fill=col)
    text(c, label, x, base - 360, 44, INK)

def story(c, name, t, d, li, s0, tm):
    if name == "hook":
        floor(c)
        # action hook: a stampede of turkeys and a counter slamming up
        k = clamp(t / 0.25)
        counter(c, W / 2, lerp(200, 520, ease(k)), "", int(159000 * clamp(t / 1.4)), "", 1.0, size=150, col=RED)
        if k >= 1: hitshake(tm, s0 + 0.25, 22)
        for j in range(6):
            turkey(c, (1200 - (t * 500 + j * 220) % 1500), GROUND - (j % 2) * 40, 0.75, math.sin(t * 14 + j) * 10, scared=True)
        badge(c, W / 2, 1500, "TURKEYS CULLED", ph(t, W_(0, "Culled") - s0, 0.25), fill=GOLD, size=70)
    elif name == "king":
        floor(c)
        man(c, 540, hip(1.0), 1.0, P(ra=(-150, -120), la=(30, 20)), outfit="tycoon", mouth="grin", brow="raised")
        poly(c, [(460, 300), (480, 230), (510, 280), (540, 220), (570, 280), (600, 230), (620, 300)], fill=GOLD, stroke=INK, lw=6)
        turkey(c, 220, GROUND, 0.7, math.sin(t * 6) * 6); turkey(c, 820, GROUND, 0.7, math.cos(t * 6) * 6)
        badge(c, W / 2, 1500, "UK's No.1 TURKEY", ph(t, W_(1, "biggest") - s0, 0.25), fill=GOLD, size=64)
    elif name == "farms":
        floor(c)
        badge(c, 260, 470, "50 FARMS", ph(t, 0.05, 0.25), size=58)
        counter(c, 760, 500, "", int(7 * clamp((t - 0.6) / 0.6)), "M BIRDS", 1.0, size=90, col=TBROWN)
        for j in range(8):
            turkey(c, 100 + j * 125, GROUND - (j % 2) * 30, 0.45, math.sin(t * 8 + j) * 5)
        tc = W_(2, "Christmas") - s0
        if t > tc: badge(c, W / 2, 1500, "CHRISTMAS, SORTED", ph(t, tc, 0.25), fill=GREEN, col=WHITE, size=64)
    elif name == "flu":
        floor(c)
        shed(c, 540, GROUND)
        badge(c, 230, 470, "FEB 2007", ph(t, 0.05, 0.25), size=58)
        tf = W_(3, "flu") - s0
        if t > tf:
            stamp(c, "BIRD FLU", W / 2, 1450, clamp((t - tf) / 0.18), size=100); hitshake(tm, s0 + tf + 0.1, 18)
            rrect(c, 260, 640, 560, 70, 10, fill=GOLD, stroke=INK, lw=6)
            text(c, "KEEP OUT", 540, 695, 50, INK)
    elif name == "sheds":
        floor(c)
        shed(c, 380, GROUND, 520, 320, holes=t > W_(4, "holes") - s0 - 0.1, t=t)
        tb = W_(4, "bins") - s0
        rrect(c, 760, GROUND - 160, 140, 160, 8, fill=GREY, stroke=INK, lw=7)
        if t > tb:
            for j in range(3):
                gull(c, 830 + math.sin(t * 2 + j) * 120, 520 + j * 70 - (t - tb) * 60, 1.0, t * 12 + j)
            badge(c, W / 2, 1500, "SEAGULLS IN THE BINS", ph(t, tb, 0.25), fill=RED, col=WHITE, size=56)
    elif name == "chef":
        floor(c)
        man(c, 360, hip(1.0), 1.0, P(ra=(-150, -60), la=(30, 20)), mouth="frown", brow="worried")
        rrect(c, 300, 230, 120, 90, 30, fill=WHITE, stroke=INK, lw=6)   # generic chef hat
        circle(c, 330, 230, 40, fill=WHITE, stroke=INK, w=6); circle(c, 390, 230, 40, fill=WHITE, stroke=INK, w=6)
        tt = W_(5, "Twizzlers") - s0
        for j in range(4):
            c.save(); c.translate(720 + j * 50, 760); c.rotate(0.6 + j * 0.2)
            line(c, [(0, -90), (20, -50), (-20, -10), (20, 30), (-20, 70)], 18, (0.75, 0.45, 0.25)); c.restore()
        if t > tt: stamp(c, "NOT FOR SCHOOL DINNERS", W / 2, 1450, clamp((t - tt) / 0.18), size=56, rot=-0.08)
    elif name == "loan":
        floor(c)
        badge(c, 230, 470, "2013", ph(t, 0.05, 0.25), size=60)
        tl = W_(6, "lent") - s0
        counter(c, W / 2, 640, "£", int(25 * clamp((t - tl) / 0.8)) if t > tl else 0, "M", 1.0, size=160, col=GREEN)
        man(c, 300, hip(0.8), 0.8, P(ra=(-60, -30), la=(150, 60)), outfit="tycoon", mouth="smirk", brow="sly")
        turkey(c, 780, GROUND, 0.8, 0, scared=True)
        if t > tl: badge(c, W / 2, 1500, "PRIVATE EQUITY RESCUE", ph(t, tl, 0.25), fill=GOLD, size=56)
    elif name == "prepack":
        floor(c)
        badge(c, 230, 470, "2016", ph(t, 0.05, 0.25), size=60)
        k = ease(clamp((t - 0.3) / 0.6))
        rrect(c, 340, 560, 400, 300, 10, fill=(0.80, 0.66, 0.45), stroke=INK, lw=8)
        poly(c, [(340, 560), (540, lerp(560, 420, 1 - k)), (740, 560)], fill=(0.75, 0.6, 0.4), stroke=INK, lw=8)
        text(c, "PRE-PACK", 540, 730, 54, INK)
        ta = W_(8, "administration") - s0
        if t > ta: stamp(c, "ADMINISTRATION", W / 2, 1450, clamp((t - ta) / 0.18), size=70, rot=-0.1); hitshake(tm, s0 + ta + 0.1, 18)
    elif name == "buyer":
        floor(c)
        counter(c, W / 2, 560, "£", int(87 * clamp(t / 0.9)), ".5M", 1.0, size=140, col=GREEN)
        tj = W_(9, "jobs") - s0
        for j in range(5):
            man(c, 140 + j * 200, hip(0.55), 0.55, P(ra=(-150, -120), la=(150, 120)) if t > tj else P(ra=(-30, -20), la=(30, 20)),
                mouth="grin" if t > tj else "flat", brow="raised")
        if t > tj: badge(c, W / 2, 1500, "2,000 JOBS SAVED", ph(t, tj, 0.25), fill=GREEN, col=WHITE, size=64)
    elif name == "pension":
        floor(c)
        tn = W_(10, "nothing") - s0
        jar2(c, 540, GROUND - 60, 0.0 if t > tn else 0.6 * (1 - clamp(t / max(0.3, tn))) , "PENSION")
        if t > tn:
            stamp(c, "£0", W / 2, 760, clamp((t - tn) / 0.18), size=160); hitshake(tm, s0 + tn + 0.1, 18)
        td = W_(10, "deficit") - s0
        if t > td: badge(c, W / 2, 1500, "DEFICIT: UP TO £75M", ph(t, td, 0.25), fill=RED, col=WHITE, size=60)
    elif name == "profit":
        floor(c)
        text(c, f"£{13.9 * ease(clamp(t / 1.0)):.1f}M", W / 2, 640, 160, GREEN, stroke=INK, sw=12)
        badge(c, W / 2, 790, "PROFIT", ph(t, 0.4, 0.25), fill=WHITE, size=60)
        man(c, 540, hip(0.8), 0.8, P(ra=(-150, -120), la=(150, 120)), outfit="tycoon", mouth="grin", brow="raised")
        for j in range(8):
            coin(c, 120 + j * 120, 380 + ((t * 600 + j * 170) % 700), 34, spin=t * 5 + j)
    elif name == "fair":
        floor(c)
        badge(c, W / 2, 480, "IN FAIRNESS...", ph(t, 0.05, 0.25), fill=WHITE, size=80)
        man(c, 540, hip(0.9), 0.9, P(ra=(-60, -40), la=(60, 40)), mouth="flat", brow="neutral")
        rrect(c, 640, 640, 200, 260, 8, fill=WHITE, stroke=INK, lw=6)
        text(c, "REPORT", 740, 700, 34, INK)
        badge(c, W / 2, 1500, "NO EVIDENCE OF WRONGDOING", ph(t, d * 0.4, 0.25), fill=GOLD, size=50)
