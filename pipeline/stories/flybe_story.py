# word fixups
_m = {"bard.": "barred.", "Flybee": "Flybe", "Flybee.": "Flybe.", "Fly": "Fly", "your": "you're"}
_o = []
for _w in WORDS:
    _w = list(_w); _w[0] = _m.get(_w[0], _w[0]).replace("\"", "")
    _w[0] = re.sub(r'(?i)^(flybee|flyby|flybe)', 'Flybe', _w[0]); _w[0] = _w[0].replace("Plains", "planes").replace("bard", "barred")
    _o.append(_w)
WORDS[:] = _o

# ================= FLYBE story =================
PURPLE = (0.45, 0.20, 0.55)
SKY = (0.62, 0.80, 0.95)

def topcard(c):
    rrect(c, 60, 150, W - 120, 210, 34, fill=WHITE, stroke=INK, lw=8)
    text(c, "AN AIRLINE SOLD FOR", W / 2, 215, 50, INK)
    sp_ = 22
    tot = tw(c, "1p", 76) + tw(c, "A SHARE", 76) + sp_
    x = W / 2 - tot / 2
    text(c, "1p", x, 298, 76, RED, align="left"); x += tw(c, "1p", 76) + sp_
    text(c, "A SHARE", x, 298, 76, INK, align="left")

HL0 = {"barred", "oi", "penny", "struggling", "again", "grounded", "overnight", "back", "collapsed", "crisps", "once"}
GOLDW0 = {"one", "seventy-five", "twenty", "nineteen", "two", "thousand", "nine", "twenty-three", "months", "years",
          "75", "2019", "2020", "2,000", "2023", "1p"}
HL = {h.strip(".") for h in HL0}; GOLDW = {g.strip(".") for g in GOLDW0}
CL = 13
SPIT_LI, SPIT_WORD, SPIT_BADGE = 6, "Overnight", "OVERNIGHT?!"
MORAL_LI, MORAL_WORD, MORAL_BADGE = 11, "once", "DON'T SPEND IT ALL AT ONCE"
LABELS = {"smug": "TOLD YOU", "facepalm": "AGAIN?!", "wince": "OOF", "jaw": "A PENNY?!"}
PUNCHW = [(0, "penny"), (3, "crisps"), (4, "Again"), (5, "grounded"), (7, "back"), (8, "Again"), (9, "nine")]

SPEC = [
    ("hook", 0, None), ("fleet", 1, None), ("struggle", 2, None), ("penny", 3, None), ("risk", 4, None),
    ("grounded", 5, None), ("spit", 6, "Overnight"), ("comeback", 7, None), ("crash2", 8, None), ("nine", 9, None),
    ("fair", 10, None), ("moral", 11, None), ("bell", 12, None), ("cheeky", 13, None),
]

def reactions():
    return [
        (W_(3, "penny") + 0.05, W_(3, "penny") + 1.1, "jaw", 895, 560),
        (W_(8, "Again") + 0.05, W_(8, "Again") + 1.1, "facepalm", 170, 560),
        (W_(9, "nine") + 0.1, W_(9, "nine") + 1.1, "wince", 895, 560),
    ]

def sky(c):
    rrect(c, 0, 380, W, GROUND - 380, 0, fill=SKY)
    for j, (cx, cy) in enumerate([(200, 520), (760, 470), (520, 640)]):
        for dx, r in ((-50, 45), (0, 62), (55, 45)): circle(c, cx + dx, cy, r, fill=WHITE, stroke=None)

def penny(c, x, y, r=90, spin=0.0):
    sx = abs(math.cos(spin)) * 0.85 + 0.15
    c.save(); c.translate(x, y); c.scale(sx, 1)
    circle(c, 0, 0, r, fill=(0.80, 0.48, 0.25), stroke=INK, w=8)
    if sx > 0.5: text(c, "1p", 0, 8, r * 0.75, INK)
    c.restore()

def crisps(c, x, base, s=1.0):
    c.save(); c.translate(x, base); c.scale(s, s)
    poly(c, [(-70, 0), (-80, -200), (80, -200), (70, 0)], fill=GOLD, stroke=INK, lw=7)
    text(c, "CRISPS", 0, -100, 34, INK)
    c.restore()

def story(c, name, t, d, li, s0, tm):
    if name == "hook":
        floor(c)
        k = ease(clamp(t / 0.3))
        penny(c, W / 2, lerp(250, 620, k), 150, spin=t * 9 if t < 1.0 else 0)
        if k >= 1: hitshake(tm, s0 + 0.3, 20)
        plane(c, lerp(-200, 1300, clamp(t / 2.5)), 900 + 120 * clamp(t / 2.5) ** 2, 0.9, ang=0.15 * clamp(t / 2.5))
        tg = W_(0, "airline") - s0
        if t > tg: stamp(c, "SOLD!", W / 2, 1450, clamp((t - tg) / 0.18), size=100)
    elif name == "fleet":
        sky(c); floor(c)
        for j in range(5):
            kk = pop(ph(t, 0.1 + j * 0.15, 0.3))
            if kk > 0: plane(c, 180 + (j % 3) * 360, 520 + (j // 3) * 230 + (j % 2) * 60, 0.55 * kk)
        counter(c, W / 2, 1000, "~", int(75 * clamp(t / 1.0)), " PLANES", 1.0, size=100, col=PURPLE)
        tu = W_(1, "More") - s0
        badge(c, W / 2, 1500, "MOST UK DOMESTIC FLIGHTS", ph(t, tu, 0.25), fill=GOLD, size=fit(c, "MOST UK DOMESTIC FLIGHTS", 60, 900))
    elif name == "struggle":
        floor(c)
        tv = W_(2, "Virgin") - s0
        man(c, 300, hip(1.0), 1.0, P(ra=(-60, -30), la=(60, 30), lean=10 * math.sin(t * 6)), mouth="frown", brow="worried",
            eyes="open")
        badge(c, 300, 470, "2019", ph(t, 0.05, 0.25), size=60)
        if t > tv:
            k = ease(clamp((t - tv) / 0.4))
            man(c, lerp(1200, 780, k), hip(1.0), 1.0, walkpose(t) if k < 1 else P(ra=(-150, -110), la=(30, 20)), outfit="tycoon",
                mouth="grin", brow="raised")
            badge(c, W / 2, 1500, "A CONSORTIUM STEPS IN", ph(t, tv + 0.3, 0.25), fill=GREEN, col=WHITE, size=58)
    elif name == "penny":
        floor(c)
        tp = W_(3, "penny") - s0
        man(c, 280, hip(1.0), 1.0, P(ra=(-100, -60), la=(30, 20)), outfit="tycoon", mouth="smirk", brow="sly")
        if t > tp:
            penny(c, 420, lerp(700, 820, ease(clamp((t - tp) / 0.3))), 70, spin=(t - tp) * 12 if t - tp < 0.6 else 0)
            hitshake(tm, s0 + tp + 0.3, 14)
        tc = W_(3, "crisps") - s0
        if t > tc:
            crisps(c, 800, GROUND, pop(ph(t, tc, 0.3)))
            stamp(c, "CHEAPER THAN CRISPS", W / 2, 1460, clamp((t - tc) / 0.18), size=fit(c, "CHEAPER THAN CRISPS", 70, 900))
    elif name == "risk":
        floor(c)
        badge(c, 250, 470, "JAN 2020", ph(t, 0.05, 0.25), size=58)
        wob = math.sin(t * 14) * 0.08
        plane(c, W / 2, 760, 1.4, ang=wob)
        ta = W_(4, "Again") - s0
        if t > ta: stamp(c, "AT RISK... AGAIN", W / 2, 1450, clamp((t - ta) / 0.18), size=fit(c, "AT RISK... AGAIN", 80, 900))
    elif name == "grounded":
        floor(c)
        badge(c, 250, 470, "MARCH 2020", ph(t, 0.05, 0.25), size=58)
        tg = W_(5, "grounded") - s0
        for j in range(3):
            fall = ease(clamp((t - tg) / 0.35)) if t > tg else 0
            plane(c, 200 + j * 340, lerp(620 + j * 60, GROUND - 40, fall), 0.6, ang=lerp(-0.1, 0, fall))
        if t > tg: stamp(c, "ALL GROUNDED", W / 2, 1450, clamp((t - tg) / 0.18), size=86); hitshake(tm, s0 + tg + 0.35, 20)
    elif name == "comeback":
        sky(c); floor(c)
        tb = W_(7, "back") - s0
        if t > tb:
            k = ease(clamp((t - tb) / 1.2))
            plane(c, lerp(-150, 640, k), lerp(1000, 600, k), 0.9, ang=-0.25 * (1 - k))
            badge(c, W / 2, 1000, "IT'S BACK!", ph(t, tb, 0.25), fill=GREEN, col=WHITE, size=80)
        tn = W_(7, "Nine") - s0
        if t > tn: counter(c, 260, 470, "", 9, " PLANES", 1.0, size=70, col=PURPLE)
        tbi = W_(7, "Birmingham") - s0
        badge(c, W / 2, 1500, "BIRMINGHAM BASE", ph(t, tbi, 0.25), fill=GOLD, size=60)
    elif name == "crash2":
        floor(c)
        badge(c, 250, 470, "JAN 2023", ph(t, 0.05, 0.25), size=58)
        tc = W_(8, "collapsed") - s0
        fall = ease(clamp((t - tc) / 0.4)) if t > tc else 0
        plane(c, W / 2, lerp(700, GROUND - 40, fall), 1.1, ang=lerp(0, 0.3, fall))
        if t > tc: hitshake(tm, s0 + tc + 0.4, 22)
        ta = W_(8, "Again") - s0
        if t > ta: stamp(c, "BUST AGAIN", W / 2, 1450, clamp((t - ta) / 0.18), size=96)
    elif name == "nine":
        floor(c)
        for j in range(9):
            on = t > 0.15 + j * 0.12
            calendar(c, 160 + (j % 5) * 190, 520 + (j // 5) * 260, ["APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"][j], 1.0 if on else 0.0)
        tn = W_(9, "nine") - s0
        badge(c, W / 2, 1500, "JUST 9 MONTHS", ph(t, tn, 0.25), fill=RED, col=WHITE, size=70)
    elif name == "fair":
        floor(c)
        badge(c, W / 2, 480, "IN FAIRNESS...", ph(t, 0.05, 0.25), fill=WHITE, size=80)
        plane(c, 330, 800, 0.7); plane(c, 800, 860, 0.35)
        text(c, "2020", 330, 960, 48, INK); text(c, "2022", 800, 960, 48, INK)
        badge(c, W / 2, 1500, "REGIONAL FLYING IS HARD", ph(t, d * 0.3, 0.25), fill=GOLD, size=fit(c, "REGIONAL FLYING IS HARD", 60, 900))
