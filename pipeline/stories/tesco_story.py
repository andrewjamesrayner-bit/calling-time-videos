
# ================= TESCO FRESH & EASY story =================
_o = []
for _w in WORDS:
    _w = list(_w)
    if _w[0].lower().startswith("bard"): _w[0] = "barred."
    if _o and _w[0].startswith("."): _o[-1][0] += _w[0]; _o[-1][2] = _w[2]; continue
    _w[0] = {"Clark": "Clarke", "owned": "own-brand", "easy": "Easy"}.get(_w[0], _w[0])
    if _w[0] == "brand" and _o and _o[-1][0] == "own-brand": continue
    if _w[0] == "Not" and _o and _o[-1][0] == "stores.": _o.append(["Profit?", _w[1] - 0.7, _w[1] - 0.15])
    _o.append(_w)
WORDS[:] = _o
SBLUE = (0.12, 0.30, 0.62); FGREEN = (0.35, 0.65, 0.25)
def shop(c, x, base, s=1.0, sign="FRESH", col=FGREEN, shut=0.0):
    c.save(); c.translate(x, base); c.scale(s, s)
    rrect(c, -200, -320, 400, 320, 8, fill=WHITE, stroke=INK, lw=8)
    rrect(c, -215, -380, 430, 80, 10, fill=col, stroke=INK, lw=8)
    text(c, sign, 0, -325, 48, WHITE, stroke=INK, sw=6)
    rrect(c, -60, -170, 120, 170, 4, fill=(0.78, 0.88, 0.96), stroke=INK, lw=6)
    rrect(c, -170, -260, 90, 90, 4, fill=(0.78, 0.88, 0.96), stroke=INK, lw=6)
    rrect(c, 80, -260, 90, 90, 4, fill=(0.78, 0.88, 0.96), stroke=INK, lw=6)
    if shut > 0:
        for j in range(5): rrect(c, -200, -300 + j * 60, 400 * shut, 50, 2, fill=GREY, stroke=INK, lw=4)
    c.restore()
def trolley(c, x, y, s=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    poly(c, [(-90, -120), (110, -120), (90, 0), (-70, 0)], fill=WHITE, stroke=INK, lw=8)
    line(c, [(-90, -120), (-130, -170)], 8)
    circle(c, -50, 30, 18, fill=INK, stroke=None); circle(c, 70, 30, 18, fill=INK, stroke=None)
    c.restore()
def usmap(c, k):
    rrect(c, 120, 500, 840, 620, 20, fill=(0.86, 0.92, 0.97), stroke=INK, lw=8)
    for j, (nm, x, y) in enumerate([("CA", 330, 820), ("NV", 560, 700), ("AZ", 700, 930)]):
        kk = ease(clamp(k * 3 - j))
        if kk > 0:
            circle(c, x, y, 90 * pop(kk), fill=FGREEN, stroke=INK, w=7); text(c, nm, x, y + 20, 54, WHITE, stroke=INK, sw=6)
def bigbn(c, x, y, txt, k, col=RED, size=120):
    if k > 0: text(c, txt, x, y, size * pop(k), col, stroke=INK, sw=12)
def topcard(c):
    rrect(c, 60, 150, W - 120, 210, 34, fill=WHITE, stroke=INK, lw=8)
    text(c, "TESCO'S AMERICAN ADVENTURE", W / 2, 215, 48, INK)
    sp_ = 22
    tot = tw(c, "£1.2BN", 76) + tw(c, "WRITE-OFF", 76) + sp_
    x = W / 2 - tot / 2
    text(c, "£1.2BN", x, 298, 76, RED, align="left"); x += tw(c, "£1.2BN", 76) + sp_
    text(c, "WRITE-OFF", x, 298, 76, INK, align="left")
HL0 = {"barred", "oi", "lighter", "not", "once", "plug", "bust", "recession", "fell", "locals", "smartphone"}
GOLDW0 = {"one", "point", "two", "billion", "pounds", "thousand", "seven", "hundred", "six", "years", "three",
          "twenty", "thirteen", "first", "time"}
HL = {h.strip(".") for h in HL0}; GOLDW = {g.strip(".") for g in GOLDW0}
CL = 12
SPIT_LI, SPIT_WORD, SPIT_BADGE = 6, "billion", "£1.2 BILLION?!"
MORAL_LI, MORAL_WORD, MORAL_BADGE = 10, "locals", "ASK THE LOCALS"
LABELS = {"smug": "TOLD YOU", "facepalm": "OH NO", "wince": "OOF", "jaw": "NOT ONCE?!"}
PUNCHW = [(0, "lighter"), (3, "hundred"), (4, "once"), (5, "recession"), (7, "first"), (8, "bust")]
SPEC = [("hook", 0, None), ("open", 1, None), ("plan", 2, None), ("spread", 3, None), ("profit", 4, None),
        ("recession", 5, None), ("spit", 6, None), ("fall", 7, None), ("sold", 8, None),
        ("fair", 9, None), ("moral", 10, None), ("bell", 11, None), ("cheeky", 12, None)]
def reactions():
    return [(W_(4, "once") + 0.05, W_(4, "once") + 1.1, "jaw", 895, 560),
            (W_(7, "years") + 0.05, W_(7, "years") + 1.1, "facepalm", 170, 560),
            (W_(8, "bust") + 0.1, W_(8, "bust") + 1.1, "wince", 895, 560)]
def story(c, name, t, d, li, s0, tm):
    if name == "hook":
        floor(c)
        k = ease(clamp(t / 0.5))
        trolley(c, lerp(-150, 420, k), 1050, 1.3)
        man(c, lerp(-300, 270, k), hip(1.0), 1.0, walkpose(t) if k < 1 else P(ra=(-60, -20), la=(40, 20)), outfit="tycoon", mouth="grin")
        rrect(c, 640, 640, 330, 200, 12, fill=WHITE, stroke=INK, lw=8)
        text(c, "USA", 805, 770, 90, SBLUE)
        tl = W_(0, "lighter") - s0
        if t > tl:
            for j in range(10):
                kk = ease(clamp((t - tl - j * 0.03) / 0.5))
                note(c, lerp(420, 100 + (j * 101) % 880, kk), lerp(960, 420 + (j % 4) * 80, kk), 1.1, ang=kk * 3 + j)
            hitshake(tm, s0 + tl, 16)
        bigbn(c, W / 2, 1470, "-£1.2BN", ph(t, W_(0, "billion") - s0, 0.3))
    elif name == "open":
        floor(c)
        badge(c, 250, 470, "2007", ph(t, 0.05, 0.25), size=64)
        shop(c, 680, GROUND, pop(ph(t, 0.2, 0.35)) if t < 0.55 else 1.0, sign="FRESH & EASY")
        man(c, 250, hip(1.0), 1.0, P(ra=(-150, -120), la=(150, 120)), outfit="tycoon", mouth="grin", brow="raised")
        badge(c, W / 2, 1500, "CALIFORNIA", ph(t, W_(1, "California") - s0, 0.25), fill=GOLD, size=76)
    elif name == "plan":
        floor(c)
        man(c, 280, hip(1.0), 1.0, P(ra=(-110, -40), la=(30, 20)), outfit="tycoon", mouth="smirk", brow="sly")
        c.save(); c.translate(720, 780); c.rotate(0.05)
        rrect(c, -230, -260, 460, 520, 14, fill=WHITE, stroke=INK, lw=8)
        text(c, "THE PLAN", 0, -190, 50, INK)
        for j, it in enumerate(["SMALL SHOPS", "OWN-BRAND", "TAKE ON USA"]):
            if t > 0.3 + j * 0.45:
                text(c, "✓ " + it, -190, -90 + j * 110, 40, GREEN if j < 2 else RED, align="left")
        c.restore()
        badge(c, W / 2, 1500, "BOSS: TERRY LEAHY", ph(t, W_(2, "Leahy") - s0 - 0.2, 0.25), fill=WHITE, size=64)
    elif name == "spread":
        usmap(c, clamp(t / (d * 0.7)))
        th = W_(3, "hundred") - s0
        if t > th: bigbn(c, W / 2, 1470, "~200 STORES", ph(t, th, 0.3), col=GREEN, size=fit(c, "~200 STORES", 120, 950))
    elif name == "profit":
        floor(c)
        rrect(c, 140, 500, 800, 560, 16, fill=WHITE, stroke=INK, lw=8)
        line(c, [(200, 960), (900, 960)], 6, GREY)
        for j in range(6):
            kk = ease(clamp((t - 0.1 - j * 0.12) / 0.3))
            rrect(c, 210 + j * 115, 960, 80, 140 * kk, 4, fill=RED, stroke=INK, lw=5)
            text(c, f"Y{j+1}", 250 + j * 115, 940, 30, INK)
        to = W_(4, "once") - s0
        if t > to: stamp(c, "NO PROFIT", W / 2, 1460, clamp((t - to) / 0.18), size=110); hitshake(tm, s0 + to, 16)
    elif name == "recession":
        floor(c)
        tr = W_(5, "recession") - s0
        k = clamp((t - tr) / 0.6) if t > tr else 0
        shop(c, W / 2, GROUND, 1.0, sign="FRESH & EASY", shut=clamp((t - d * 0.55) / 0.5))
        if t > tr:
            stamp(c, "RECESSION", W / 2, 520, clamp((t - tr) / 0.18), size=100); hitshake(tm, s0 + tr, 14)
        badge(c, W / 2, 1500, "SOME SHUT BY 2010", ph(t, d * 0.55, 0.25), fill=GOLD, size=70)
    elif name == "fall":
        floor(c)
        rrect(c, 140, 500, 800, 560, 16, fill=WHITE, stroke=INK, lw=8)
        k = ease(clamp(t / 0.9))
        pts = [(200, 900), (360, 850), (520, 790), (680, 720), (lerp(680, 880, k), lerp(720, 1000, k))]
        line(c, pts, 14, RED)
        tf = W_(7, "first") - s0
        if t > tf: badge(c, W / 2, 1500, "FIRST FALL IN 20 YEARS", ph(t, tf, 0.25), fill=RED, col=WHITE, size=fit(c, "FIRST FALL IN 20 YEARS", 70, 900))
    elif name == "sold":
        floor(c)
        tb = W_(8, "bust") - s0
        shop(c, 680, GROUND, 0.9, sign="FRESH & EASY", shut=clamp((t - tb) / 0.4) if t > tb else 0)
        man(c, 250, hip(1.0), 1.0, P(ra=(-60, -30), la=(30, 20)), outfit="tycoon", mouth="smirk")
        badge(c, W / 2, 470, "SOLD 2013", ph(t, 0.1, 0.25), fill=WHITE, size=64)
        if t > tb: stamp(c, "BUST 2015", W / 2, 1460, clamp((t - tb) / 0.18), size=110); hitshake(tm, s0 + tb, 16)
    elif name == "fair":
        floor(c)
        badge(c, W / 2, 480, "IN FAIRNESS...", ph(t, 0.05, 0.25), fill=WHITE, size=80)
        man(c, 300, hip(1.0), 1.0, P(ra=(-140, -110), la=(30, 20)), outfit="tycoon", mouth="flat", brow="worried")
        ts = W_(9, "smartphone") - s0
        kp = pop(ph(t, max(0.3, ts - 0.2), 0.3))
        if kp > 0:
            c.save(); c.translate(720, 800); c.scale(kp, kp)
            rrect(c, -90, -170, 180, 340, 24, fill=INK); rrect(c, -75, -140, 150, 270, 10, fill=(0.78, 0.88, 0.96))
            c.restore()
        badge(c, W / 2, 1500, "WORLD HAD CHANGED", ph(t, d * 0.25, 0.25), fill=GOLD, size=fit(c, "WORLD HAD CHANGED", 70, 900))
