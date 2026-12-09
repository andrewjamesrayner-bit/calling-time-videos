# word fixups
_m = {"bard.": "barred.", "Bob.": "Bulb.", "Bulb's": "Bulb's", "your": "you're"}
_o = []
for _w in WORDS:
    _w = list(_w); _w[0] = _m.get(_w[0], _w[0]).replace("\"", "")
    for _a, _b in (("$", "£"), ("Sheep", "cheap"), ("Tariffs", "tariffs"), ("BULLED", "Bulb"), ("bulb", "Bulb"), ("bard", "barred"), ("octopus", "Octopus")): _w[0] = _w[0].replace(_a, _b)
    _o.append(_w)
WORDS[:] = _o

# ================= BULB story =================
PINK = (0.93, 0.35, 0.60)
FLAME = (0.25, 0.55, 0.95)

def topcard(c):
    rrect(c, 60, 150, W - 120, 210, 34, fill=WHITE, stroke=INK, lw=8)
    text(c, "ONE ENERGY FIRM'S FORECAST BILL", W / 2, 215, 44, INK)
    sp_ = 22
    tot = tw(c, "£6.5BN", 76) + tw(c, "?!", 76) + sp_
    x = W / 2 - tot / 2
    text(c, "£6.5BN", x, 298, 76, RED, align="left"); x += tw(c, "£6.5BN", 76) + sp_
    text(c, "?!", x, 298, 76, INK, align="left")

HL0 = {"barred", "oi", "roof", "bust", "big", "taxpayer", "really", "running", "back", "nothing", "forecast"}
GOLDW0 = {"six", "half", "billion", "pounds", "one", "million", "twenty", "twenty-one", "twenty-three", "hundred", "thirteen", "three",
          "£6.5", "1.5", "2021", "2023", "£113", "£3"}
HL = {h.strip(".") for h in HL0}; GOLDW = {g.strip(".") for g in GOLDW0}
CL = 13
SPIT_LI, SPIT_WORD, SPIT_BADGE = 6, "Six", "HOW MUCH?!"
MORAL_LI, MORAL_WORD, MORAL_BADGE = 11, "forecast", "CHECK THE FORECAST"
LABELS = {"smug": "PHEW", "facepalm": "OH NO", "wince": "OOF", "jaw": "BLIMEY"}
PUNCHW = [(0, "company"), (2, "roof"), (3, "big"), (4, "taxpayer"), (5, "running"), (7, "thirteen"), (8, "three"), (9, "back")]

SPEC = [
    ("hook", 0, None), ("bulb", 1, None), ("gas", 2, None), ("bust", 3, None), ("sar", 4, None),
    ("govrun", 5, None), ("spit", 6, "Six"), ("octopus", 7, None), ("cost", 8, None), ("payback", 9, None),
    ("fair", 10, None), ("moral", 11, None), ("bell", 12, None), ("cheeky", 13, None),
]

def reactions():
    return [
        (W_(3, "big") + 0.05, W_(3, "big") + 1.1, "wince", 895, 560),
        (W_(5, "running") + 0.05, W_(5, "running") + 1.1, "facepalm", 170, 560),
        (W_(10, "nothing") + 0.05, W_(10, "nothing") + 1.1, "smug", 895, 560),
    ]

def lightbulb(c, x, y, s=1.0, on=1.0, col=PINK):
    c.save(); c.translate(x, y); c.scale(s, s)
    if on > 0:
        for j in range(8):
            a = j * math.pi / 4
            line(c, [(math.cos(a) * 130, math.sin(a) * 130 - 20), (math.cos(a) * 170, math.sin(a) * 170 - 20)], 8, GOLD, a=on)
    circle(c, 0, -20, 100, fill=col if on > 0.3 else LGREY, stroke=INK, w=8)
    rrect(c, -45, 70, 90, 70, 10, fill=GREY, stroke=INK, lw=7)
    c.restore()

def flame(c, x, base, s=1.0, t=0):
    c.save(); c.translate(x, base); c.scale(s, s * (1 + 0.06 * math.sin(t * 20)))
    poly(c, [(0, -260), (80, -110), (60, 0), (-60, 0), (-80, -110)], fill=FLAME, stroke=INK, lw=7)
    poly(c, [(0, -150), (35, -60), (25, 0), (-25, 0), (-35, -60)], fill=WHITE, stroke=None)
    c.restore()

def octo(c, x, y, s=1.0, t=0):
    c.save(); c.translate(x, y); c.scale(s, s)
    for j in range(6):
        a = math.pi * (0.15 + j * 0.14)
        line(c, [(math.cos(a) * 60, 40), (math.cos(a) * 140, 160 + 20 * math.sin(t * 6 + j))], 18, INK)
    circle(c, 0, 0, 110, fill=PINK, stroke=INK, w=8)
    circle(c, -38, -10, 16, fill=WHITE, stroke=INK, w=5); circle(c, 38, -10, 16, fill=WHITE, stroke=INK, w=5)
    c.restore()

def story(c, name, t, d, li, s0, tm):
    if name == "hook":
        floor(c)
        k = ease(clamp(t / 0.25))
        text(c, f"£{6.5 * clamp(t / 1.2):.1f}BN", W / 2, lerp(200, 560, k), 170, RED, stroke=INK, sw=12)
        if k >= 1: hitshake(tm, s0 + 0.25, 22)
        lightbulb(c, W / 2, 900, 0.9, on=1.0 if int(t * 6) % 2 else 0.0)
        tf = W_(0, "forecast") - s0
        if t > tf: stamp(c, "FORECAST BILL", W / 2, 1450, clamp((t - tf) / 0.18), size=86)
    elif name == "bulb":
        floor(c)
        lightbulb(c, 330, 720, 1.0, on=pop(ph(t, 0.1, 0.3)))
        tg = W_(1, "Green") - s0
        if t > tg: badge(c, 780, 560, "GREEN", ph(t, tg, 0.25), fill=GREEN, col=WHITE, size=60)
        tc = W_(1, "cheap") - s0
        if t > tc: badge(c, 780, 700, "CHEAP", ph(t, tc, 0.25), fill=GOLD, size=60)
        tm_ = W_(1, "million") - s0
        if t > tm_:
            for j in range(6): man(c, 140 + j * 160, hip(0.42), 0.42, P(ra=(-150, -120), la=(150, 120)), mouth="grin", brow="raised")
        text(c, "1.5M CUSTOMERS", W / 2, 1500, 80, PINK, stroke=INK, sw=10, alpha=1.0 if t > tm_ else 0.0)
    elif name == "gas":
        floor(c)
        badge(c, 250, 470, "2021", ph(t, 0.05, 0.25), size=60)
        tr = W_(2, "roof") - s0
        grow = 0.6 + 1.2 * ease(clamp((t - 0.3) / max(0.3, tr - 0.3)))
        flame(c, W / 2, GROUND, grow, t)
        if t > tr:
            hitshake(tm, s0 + tr, 20)
            stamp(c, "THROUGH THE ROOF", W / 2, 1450, clamp((t - tr) / 0.18), size=fit(c, "THROUGH THE ROOF", 84, 900))
    elif name == "bust":
        floor(c)
        tb = W_(3, "big") - s0
        for j in range(5):
            fall = ease(clamp((t - 0.1 - j * 0.15) / 0.3))
            building(c, 130 + j * 205, GROUND, 160, 220, "", sign=GREY, k=fall, t=t)
        if t > tb:
            lightbulb(c, W / 2, lerp(300, 650, ease(clamp((t - tb) / 0.3))), 1.3, on=0)
            hitshake(tm, s0 + tb + 0.3, 24)
            badge(c, W / 2, 1500, "THE BIG ONE", ph(t, tb, 0.25), fill=RED, col=WHITE, size=72)
    elif name == "sar":
        floor(c)
        badge(c, 250, 470, "NOV 2021", ph(t, 0.05, 0.25), size=58)
        lightbulb(c, 330, 760, 0.8, on=0)
        tt = W_(4, "taxpayer") - s0
        if t > tt:
            k = ease(clamp((t - tt) / 0.4))
            man(c, lerp(1200, 780, k), hip(1.0), 1.0, walkpose(t) if k < 1 else P(ra=(-60, -30), la=(60, 30)), outfit="tycoon", mouth="flat", brow="worried")
        ts = W_(4, "special") - s0
        if t > ts: stamp(c, "SPECIAL ADMINISTRATION", W / 2, 1450, clamp((t - ts) / 0.18), size=fit(c, "SPECIAL ADMINISTRATION", 70, 920))
    elif name == "govrun":
        floor(c)
        poly(c, [(300, 560), (540, 430), (780, 560)], fill=LGREY, stroke=INK, lw=8)
        rrect(c, 320, 560, 440, 380, 0, fill=WHITE, stroke=INK, lw=8)
        for j in range(4): rrect(c, 360 + j * 100, 600, 40, 320, 6, fill=LGREY, stroke=INK, lw=5)
        text(c, "GOVT", 540, 540, 54, INK)
        lightbulb(c, 540, 380, 0.45, on=1.0)
        tr = W_(5, "running") - s0
        badge(c, W / 2, 1500, "NOW AN ENERGY FIRM", ph(t, tr, 0.25), fill=GOLD, size=fit(c, "NOW AN ENERGY FIRM", 64, 900))
    elif name == "octopus":
        floor(c)
        octo(c, 330, 720, 1.0, t)
        tt = W_(7, "thirteen") - s0
        counter(c, 760, 700, "£", int(113 * clamp((t - 0.6) / 1.0)), "M", 1.0, size=110, col=RED)
        for j in range(4): man(c, 640 + j * 110, hip(0.4), 0.4, walkpose(t + j), mouth="grin")
        badge(c, W / 2, 1500, "BUYS THE CUSTOMERS", ph(t, max(0.3, tt), 0.25), fill=GREEN, col=WHITE, size=fit(c, "BUYS THE CUSTOMERS", 64, 900))
    elif name == "cost":
        floor(c)
        badge(c, 250, 470, "JAN 2023", ph(t, 0.05, 0.25), size=58)
        text(c, f"£{3.0 * clamp((t - 0.3) / 1.0):.1f}BN", W / 2, 700, 180, RED, stroke=INK, sw=12)
        for j in range(8):
            note(c, 140 + j * 115, 900 + ((t * 500 + j * 90) % 250), 0.7, ang=t * 2 + j)
        tth = W_(8, "three") - s0
        badge(c, W / 2, 1500, "SPENT SO FAR", ph(t, tth, 0.25), fill=GOLD, size=64)
    elif name == "payback":
        floor(c)
        octo(c, 300, 740, 0.85, t)
        tb = W_(9, "back") - s0
        for j in range(5):
            k = ease(clamp((t - tb - j * 0.1) / 0.5)) if t > tb else 0
            coin(c, lerp(420, 820, k), 760 - 180 * math.sin(k * math.pi), 34, spin=t * 6 + j)
        man(c, 860, hip(0.9), 0.9, P(ra=(-60, -30), la=(60, 30)), outfit="tycoon", mouth="smile", brow="raised")
        badge(c, W / 2, 1500, "TO BE REPAID", ph(t, tb, 0.25), fill=GREEN, col=WHITE, size=66)
    elif name == "fair":
        floor(c)
        badge(c, W / 2, 480, "IN FAIRNESS...", ph(t, 0.05, 0.25), fill=WHITE, size=80)
        flame(c, 330, GROUND - 60, lerp(1.4, 0.5, ease(clamp(t / 1.2))), t)
        tn = W_(10, "nothing") - s0
        counter(c, 760, 760, "£", 0 if t > tn else 3, "?" if t > tn else "BN", 1.0, size=110, col=GREEN if t > tn else RED)
        badge(c, W / 2, 1500, "NET COST: POSSIBLY NIL", ph(t, d * 0.3, 0.25), fill=GOLD, size=fit(c, "NET COST: POSSIBLY NIL", 60, 900))
