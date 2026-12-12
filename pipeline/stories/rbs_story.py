
# ================= RBS story =================
_o = []
for _w in WORDS:
    _w = list(_w)
    if _w[0].lower().startswith("bard"): _w[0] = "barred."
    if _w[0] == "your": _w[0] = "you're"
    if _w[0] == "their" and _o and _o[-1][0] == "buying": _w[0] = "up"
    _w[0] = _w[0].replace("brivals", "rivals")
    if _w[0] == "AB": _w[0] = "ABN"
    if _w[0] == "and" and _o and _o[-1][0] == "ABN": continue
    if _w[0].startswith(".") and _o: _o[-1][0] += _w[0]; _o[-1][2] = _w[2]; continue
    if _w[0] == "tax" : _w[0] = "taxpayers"
    if _w[0] == "payers": _o[-1][2] = _w[2]; continue
    _o.append(_w)
WORDS[:] = _o
NAVY = (0.12, 0.20, 0.42)
def bankb(c, x, base, s=1.0, name="RBS", k=0.0, t=0):
    building(c, x, base, int(560 * s), int(560 * s), name, sign=NAVY, k=k, t=t)
def bigbn(c, x, y, txt, k, col=RED, size=120):
    if k > 0: text(c, txt, x, y, size * pop(k), col, stroke=INK, sw=12)
def topcard(c):
    rrect(c, 60, 150, W - 120, 210, 34, fill=WHITE, stroke=INK, lw=8)
    text(c, "TAXPAYERS PUT IN", W / 2, 215, 50, INK)
    sp_ = 22
    tot = tw(c, "£45.5BN", 76) + tw(c, "FOR ONE BANK", 76) + sp_
    x = W / 2 - tot / 2
    text(c, "£45.5BN", x, 298, 76, RED, align="left"); x += tw(c, "£45.5BN", 76) + sp_
    text(c, "FOR ONE BANK", x, 298, 76, INK, align="left")
HL0 = {"barred", "oi", "crash", "inadequate", "trouble", "loss", "lost", "rivals", "inside", "survived"}
GOLDW0 = {"forty-five", "half", "billion", "pounds", "two", "thousand", "seven", "eight", "forty", "ten", "twenty", "twenty-five", "year", "2007", "2008", "2025"}
HL = {h.strip(".") for h in HL0}; GOLDW = {g.strip(".") for g in GOLDW0}
CL = 13
SPIT_LI, SPIT_WORD, SPIT_BADGE = 9, "lost", "£10.5BN LOST?!"
MORAL_LI, MORAL_WORD, MORAL_BADGE = 11, "inside", "CHECK WHAT'S INSIDE"
LABELS = {"smug": "TOLD YOU", "facepalm": "OH NO", "wince": "OOF", "jaw": "HOW MUCH?!"}
PUNCHW = [(0, "billion"), (2, "crash"), (4, "trouble"), (6, "loss"), (6, "year")]
SPEC = [("hook", 0, None), ("grow", 1, None), ("abn", 2, None), ("checks", 3, None), ("crisis", 4, None),
        ("bailout", 5, None), ("loss", 6, None), ("owned", 7, None), ("private", 8, None), ("spit", 9, "lost"),
        ("fair", 10, None), ("moral", 11, None), ("bell", 12, None), ("cheeky", 13, None)]
def reactions():
    return [(W_(5, "pounds") + 0.05, W_(5, "pounds") + 1.1, "jaw", 895, 560),
            (W_(6, "year") + 0.05, W_(6, "year") + 1.1, "facepalm", 170, 560),
            (W_(3, "inadequate") + 0.1, W_(3, "inadequate") + 1.1, "wince", 895, 560)]
def story(c, name, t, d, li, s0, tm):
    if name == "hook":
        floor(c)
        bankb(c, 260, GROUND, 1.0)
        for j in range(14):
            tt = 0.05 + j * 0.06
            if t > tt:
                y = lerp(380, 700 + (j % 4) * 40, ease(clamp((t - tt) / 0.4)))
                note(c, 220 + (j * 97) % 640, y, 1.3, ang=math.sin(j) * 0.6)
        hitshake(tm, s0 + 0.4, 16)
        tb = W_(0, "billion") - s0
        bigbn(c, W / 2, 1450, "£45.5BN", ph(t, tb, 0.3))
    elif name == "grow":
        floor(c)
        k = clamp(t / max(0.5, d - 0.3))
        bankb(c, 300, GROUND, lerp(0.6, 1.05, ease(k)))
        tr = W_(1, "rivals") - s0
        for j in range(3):
            if t > tr + j * 0.15:
                kk = ease(clamp((t - tr - j * 0.15) / 0.35))
                building(c, int(lerp(820, 620, kk)), GROUND, 170, 220, "BANK", sign=GREY, k=kk)
        badge(c, W / 2, 1500, "GROWING... AND GROWING", ph(t, 0.4, 0.25), fill=GOLD, size=fit(c, "GROWING... AND GROWING", 62, 900))
    elif name == "abn":
        floor(c)
        badge(c, 250, 470, "2007", ph(t, 0.05, 0.25), size=64)
        bankb(c, 80, GROUND, 0.7, "RBS")
        ta = W_(2, "Dutch") - s0
        if t > ta:
            k = ease(clamp((t - ta) / 0.4))
            building(c, int(lerp(1100, 600, k)), GROUND, 400, 400, "ABN AMRO", sign=(0.1, 0.5, 0.45))
        tc = W_(2, "crash") - s0
        if t > tc:
            stamp(c, "RIGHT BEFORE THE CRASH", W / 2, 1460, clamp((t - tc) / 0.18), size=fit(c, "RIGHT BEFORE THE CRASH", 72, 900)); hitshake(tm, s0 + tc, 16)
    elif name == "checks":
        floor(c)
        c.save(); c.translate(W / 2, 780); c.rotate(-0.04)
        rrect(c, -280, -300, 560, 600, 18, fill=WHITE, stroke=INK, lw=9)
        text(c, "DEAL CHECKLIST", 0, -230, 46, INK)
        for j in range(4):
            rrect(c, -230, -150 + j * 110, 60, 60, 8, fill=WHITE, stroke=INK, lw=6)
            line(c, [(-140, -120 + j * 110), (220, -120 + j * 110)], 5, GREY)
            if j == 0 and t > 0.4: line(c, [(-222, -125), (-200, -100), (-165, -150)], 8, GREEN)
        c.restore()
        ti = W_(3, "inadequate") - s0
        if t > ti: stamp(c, "INADEQUATE", W / 2, 1460, clamp((t - ti) / 0.18), size=100)
    elif name == "crisis":
        floor(c)
        badge(c, 250, 470, "OCT 2008", ph(t, 0.05, 0.25), size=58)
        wob = math.sin(t * 16) * 0.05
        c.save(); c.translate(W / 2, GROUND); c.rotate(wob); c.translate(-W / 2, -GROUND)
        bankb(c, 260, GROUND, 1.0); c.restore()
        tt = W_(4, "trouble") - s0
        if t > tt: stamp(c, "DEEP TROUBLE", W / 2, 1460, clamp((t - tt) / 0.18), size=96); hitshake(tm, s0 + tt, 18)
    elif name == "bailout":
        floor(c)
        man(c, 220, hip(1.0), 1.0, P(ra=(-100, -40), la=(30, 20)), outfit="tycoon", mouth="flat")
        rrect(c, 120, 520, 200, 70, 10, fill=NAVY, stroke=INK, lw=6); text(c, "GOV", 220, 557, 44, WHITE)
        bankb(c, 520, GROUND, 0.85)
        for j in range(10):
            tt = 0.3 + j * 0.08
            if t > tt:
                k = clamp((t - tt) / 0.5)
                note(c, lerp(300, 750, k), lerp(800, 700, k) - 120 * math.sin(k * math.pi), 1.0, ang=k * 3)
        tb = W_(5, "billion") - s0
        bigbn(c, W / 2, 1460, "£45.5BN", ph(t, tb, 0.3))
    elif name == "loss":
        floor(c)
        tl = W_(6, "loss") - s0
        if t > tl:
            counter(c, W / 2, 820, "-£", 40, "BN+", clamp((t - tl) / 0.8), size=150)
        ty = W_(6, "year") - s0
        badge(c, W / 2, 1500, "IN ONE YEAR", ph(t, ty, 0.25), fill=RED, col=WHITE, size=80)
        if t > ty: hitshake(tm, s0 + ty, 20)
    elif name == "owned":
        floor(c)
        bankb(c, 260, GROUND, 1.0, "RBS")
        for j in range(5):
            man(c, 130 + j * 205, hip(0.5), 0.5, P(ra=(-150, -120)), outfit="worker", mouth="frown")
        badge(c, W / 2, 470, "OWNED BY YOU", ph(t, 0.3, 0.25), fill=GOLD, size=70)
    elif name == "private":
        floor(c)
        badge(c, 250, 470, "MAY 2025", ph(t, 0.05, 0.25), size=58)
        tn = W_(8, "NatWest") - s0
        bankb(c, 260, GROUND, 1.0, "NATWEST" if t > tn else "RBS")
        if t > tn: badge(c, W / 2, 1500, "NEW NAME", ph(t, tn, 0.25), fill=GREEN, col=WHITE, size=80)
    elif name == "fair":
        floor(c)
        badge(c, W / 2, 480, "IN FAIRNESS...", ph(t, 0.05, 0.25), fill=WHITE, size=80)
        bankb(c, 260, GROUND, 1.0, "STILL HERE")
        badge(c, W / 2, 1500, "NO ACTIONABLE RULE BREACHES", ph(t, d * 0.25, 0.25), fill=GOLD, size=fit(c, "NO ACTIONABLE RULE BREACHES", 58, 900))
