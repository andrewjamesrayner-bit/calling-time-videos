
# ================= ZAVVI story =================
_o = []
for _w in WORDS:
    _w = list(_w)
    if _w[0].lower().startswith("bard"): _w[0] = "barred."
    if _o and _w[0][:1] in ".,%": _o[-1][0] += _w[0]; _o[-1][2] = _w[2]; continue
    if _o and _w[0] == "Stores'" and _o[-1][0] == "Mega": _o[-1][0] = "Megastores'"; _o[-1][2] = _w[2]; continue
    _w[0] = {"buses": "bosses"}.get(_w[0], _w[0])
    _k = re.sub(r'[^a-z]', '', _w[0].lower())
    if _k[:2] in ("za", "xa") and len(_k) <= 6:
        _w[0] = "Zavvi" + re.sub(r'^[A-Za-z]+', '', _w[0])
    _o.append(_w)
WORDS[:] = _o
ZPURP = (0.42, 0.20, 0.55); WRED = (0.78, 0.12, 0.12)
def tree(c, x, base, s=1.0):
    c.save(); c.translate(x, base); c.scale(s, s)
    rrect(c, -20, -60, 40, 60, 4, fill=(0.45, 0.28, 0.12), stroke=INK, lw=6)
    for w_, y_ in [(220, -60), (170, -170), (110, -270)]:
        poly(c, [(-w_ / 2, y_), (w_ / 2, y_), (0, y_ - 150)], fill=(0.15, 0.55, 0.25), stroke=INK, lw=7)
    star(c, 0, -420, 34, GOLD)
    c.restore()
def disc(c, x, y, r=60, ang=0):
    c.save(); c.translate(x, y); c.rotate(ang)
    circle(c, 0, 0, r, fill=(0.85, 0.87, 0.92), stroke=INK, w=7)
    circle(c, 0, 0, r * 0.25, fill=WHITE, stroke=INK, w=5)
    line(c, [(r * 0.4, -r * 0.5), (r * 0.7, -r * 0.2)], 5, WHITE)
    c.restore()
def lorry(c, x, base, s=1.0, label="EUK"):
    c.save(); c.translate(x, base); c.scale(s, s)
    rrect(c, -220, -230, 300, 190, 10, fill=WHITE, stroke=INK, lw=8)
    text(c, label, -70, -135, 54, ZPURP)
    rrect(c, 80, -170, 120, 130, 14, fill=(0.95, 0.75, 0.2), stroke=INK, lw=8)
    rrect(c, 120, -150, 60, 50, 6, fill=(0.78, 0.88, 0.96), stroke=INK, lw=5)
    circle(c, -150, -30, 34, fill=INK, stroke=None); circle(c, 130, -30, 34, fill=INK, stroke=None)
    c.restore()
def bigbn(c, x, y, txt, k, col=RED, size=120):
    if k > 0: text(c, txt, x, y, size * pop(k), col, stroke=INK, sw=12)
def topcard(c):
    rrect(c, 60, 150, W - 120, 210, 34, fill=WHITE, stroke=INK, lw=8)
    text(c, "THE CHRISTMAS EVE COLLAPSE", W / 2, 215, 46, INK)
    sp_ = 22
    a_, b_ = "3,000+", "JOBS AT RISK"
    tot = tw(c, a_, 70) + tw(c, b_, 70) + sp_
    x = W / 2 - tot / 2
    text(c, a_, x, 298, 70, RED, align="left"); x += tw(c, a_, 70) + sp_
    text(c, b_, x, 298, 70, INK, align="left")
HL0 = {"barred", "oi", "christmas", "administrators", "bust", "woolworths", "music", "shut", "crash", "fairness", "say"}
GOLDW0 = {"two", "thousand", "eight", "seven", "twenty", "oh", "hundred", "three", "fifteen", "february", "jobs", "2008", "2007", "3,000", "1,500"}
HL = {h.strip(".") for h in HL0}; GOLDW = {g.strip(".") for g in GOLDW0}
CL = 13
SPIT_LI, SPIT_WORD, SPIT_BADGE = 7, "Christmas", "NO MUSIC?!"
MORAL_LI, MORAL_WORD, MORAL_BADGE = 11, "crash", "SPREAD YOUR SUPPLIERS"
LABELS = {"smug": "SAW IT COMING", "facepalm": "OH NO", "wince": "OOF", "jaw": "WOOLIES?!"}
PUNCHW = [(0, "Merry"), (2, "either"), (5, "Woolworths"), (6, "dried"), (8, "risk"), (9, "Street")]
SPEC = [("hook", 0, None), ("buyout", 1, None), ("sayit", 2, None), ("stores", 3, None), ("wholesale", 4, None),
        ("owner", 5, None), ("bust", 6, None), ("spit", 7, None), ("admin", 8, None), ("feb", 9, None),
        ("fair", 10, None), ("moral", 11, None), ("bell", 12, None), ("cheeky", 13, None)]
def reactions():
    return [(W_(5, "Woolworths") + 0.05, W_(5, "Woolworths") + 1.1, "jaw", 895, 560),
            (W_(6, "dried") + 0.05, W_(6, "dried") + 1.1, "facepalm", 170, 560),
            (W_(9, "Street") + 0.1, W_(9, "Street") + 1.1, "wince", 895, 560)]
def story(c, name, t, d, li, s0, tm):
    if name == "hook":
        floor(c)
        tree(c, 170, GROUND, 1.0)
        store(c, 330, GROUND, w=460, h=520, k=0, t=t, name="ZAVVI")
        k = ease(clamp(t / 0.45))
        man(c, lerp(1010, 880, k), hip(1.0), 1.0, walkpose(t) if k < 1 else P(ra=(-150, -60), la=(30, 20)), outfit="tycoon", mouth="o", brow="worried")
        ta = W_(0, "administrators") - s0
        if t > ta: stamp(c, "ADMINISTRATION", W / 2, 760, clamp((t - ta) / 0.18), size=fit(c, "ADMINISTRATION", 110, 900)); hitshake(tm, s0 + ta, 18)
        badge(c, W / 2, 470, "24 DEC 2008", ph(t, 0.05, 0.25), fill=WHITE, size=70)
        tm_ = W_(0, "Merry") - s0
        if t > tm_: badge(c, W / 2, 1500, "MERRY CHRISTMAS!", ph(t, tm_, 0.25), fill=RED, col=WHITE, size=80)
    elif name == "buyout":
        floor(c)
        badge(c, 250, 470, "2007", ph(t, 0.05, 0.25), size=64)
        tz = W_(1, "Zavvi") - s0
        nm = "MEGASTORES" if t < tz else "ZAVVI"
        store(c, 520, GROUND, w=440, h=500, k=0, t=t, name=nm)
        man(c, 200, hip(1.0), 1.0, P(ra=(-150, -120), la=(150, 120)), outfit="tycoon", mouth="grin", brow="raised")
        man(c, 380, hip(0.9), 0.9, P(ra=(-150, -120), la=(150, 120)), outfit="tycoon", mouth="grin")
        if t > tz: burst(c, 740, GROUND - 440, 160, clamp((t - tz) / 0.4)); hitshake(tm, s0 + tz, 12)
        badge(c, W / 2, 1500, "MANAGEMENT BUYOUT", ph(t, d * 0.3, 0.25), fill=GOLD, size=fit(c, "MANAGEMENT BUYOUT", 70, 900))
    elif name == "sayit":
        floor(c)
        man(c, W / 2, hip(1.1), 1.1, P(ra=(-160, -150), la=(30, 20)), outfit="tycoon", mouth="o", brow="worried")
        for j, s_ in enumerate(["ZAV-EE?", "ZAH-VEE?", "ZAVV-EYE?"]):
            badge(c, 250 + j * 290, 520 + (j % 2) * 140, s_, ph(t, 0.3 + j * 0.45, 0.25), fill=WHITE, size=52, rot=-0.1 + j * 0.1)
        if t > d * 0.6: text(c, "?", 860, 900, 200 * pop(ph(t, d * 0.6, 0.3)), RED, stroke=INK, sw=10)
    elif name == "stores":
        floor(c)
        for j in range(3):
            store(c, 60 + j * 330, GROUND, w=300, h=380, k=0, t=t, name="ZAVVI")
        counter(c, W / 2, 520, "", 100, "+ STORES", clamp(t / 1.0), size=110, col=ZPURP)
        for j in range(6):
            kk = ease(clamp((t - 0.6 - j * 0.12) / 0.5))
            if kk > 0: disc(c, 140 + j * 160, lerp(1250, 1450, kk), 60, ang=t * 4 + j)
    elif name == "wholesale":
        floor(c)
        store(c, 600, GROUND, w=420, h=480, k=0, t=t, name="ZAVVI")
        k = ease(clamp((t % 1.6) / 1.2))
        lorry(c, lerp(80, 420, k), GROUND, 0.9)
        te = W_(4, "Entertainment") - s0
        badge(c, W / 2, 480, "WHOLESALER: ENTERTAINMENT UK", ph(t, te, 0.25), fill=WHITE, size=fit(c, "WHOLESALER: ENTERTAINMENT UK", 56, 900))
        badge(c, W / 2, 1500, "MUCH OF THE STOCK", ph(t, 0.2, 0.25), fill=GOLD, size=66)
    elif name == "owner":
        floor(c)
        lorry(c, 330, GROUND, 1.0)
        man(c, 820, hip(1.0), 1.0, P(ra=(-150, -60), la=(30, 20)), outfit="tycoon", mouth="o", brow="raised")
        tw_ = W_(5, "Woolworths") - s0
        text(c, "OWNER?", W / 2, 560, 90, INK)
        if t > tw_:
            bigbn(c, W / 2, 1460, "WOOLWORTHS", ph(t, tw_, 0.3), col=WRED, size=fit(c, "WOOLWORTHS", 140, 950)); hitshake(tm, s0 + tw_, 18)
    elif name == "bust":
        floor(c)
        tb = W_(6, "bust") - s0
        store(c, 80, GROUND, w=420, h=480, k=clamp((t - tb) / 0.9) if t > tb else 0, t=t, name="WOOLWORTHS")
        store(c, 580, GROUND, w=420, h=480, k=0, t=t, name="ZAVVI")
        if t > tb: stamp(c, "BUST", 290, 500, clamp((t - tb) / 0.18), size=120); hitshake(tm, s0 + tb, 16)
        td = W_(6, "dried") - s0
        if t > td: badge(c, W / 2, 1500, "STOCK: DRIED UP", ph(t, td, 0.25), fill=RED, col=WHITE, size=72)
    elif name == "admin":
        floor(c)
        store(c, 330, GROUND, w=420, h=480, k=0, t=t, name="ZAVVI")
        man(c, 180, hip(1.0), 1.0, P(ra=(-60, -30), la=(30, 20)), outfit="tycoon", mouth="flat", brow="worried")
        badge(c, W / 2, 470, "ERNST & YOUNG CALLED IN", ph(t, 0.1, 0.25), fill=WHITE, size=fit(c, "ERNST & YOUNG CALLED IN", 60, 900))
        tr = W_(8, "3,000") - s0
        if t > tr: bigbn(c, W / 2, 1440, "3,000+ JOBS", ph(t, tr, 0.3), size=fit(c, "3,000+ JOBS", 120, 950))
        if t > tr + 0.6: badge(c, W / 2, 1600, "AT RISK", ph(t, tr + 0.6, 0.25), fill=RED, col=WHITE, size=64)
    elif name == "feb":
        floor(c)
        ts = W_(9, "shut") - s0
        store(c, 330, GROUND, w=420, h=480, k=clamp((t - ts) / 0.9) if t > ts else 0, t=t, name="OXFORD ST")
        calendar(c, 180, 560, "FEB", ph(t, 0.05, 0.3))
        tj = W_(9, "1,500") - s0
        if t > tj: bigbn(c, W / 2, 1460, "1,500+ JOBS GONE", ph(t, tj, 0.3), size=fit(c, "1,500+ JOBS GONE", 110, 950))
        if t > ts: hitshake(tm, s0 + ts, 16)
    elif name == "fair":
        floor(c)
        badge(c, W / 2, 480, "IN FAIRNESS...", ph(t, 0.05, 0.25), fill=WHITE, size=80)
        man(c, 300, hip(1.0), 1.0, P(ra=(-140, -110), la=(30, 20)), outfit="tycoon", mouth="flat", brow="worried")
        lorry(c, 760, GROUND, 0.8, label="STOCK")
        badge(c, W / 2, 1500, "NOT ITS OWN CRASH", ph(t, W_(10, "crash") - s0, 0.25), fill=GOLD, size=fit(c, "NOT ITS OWN CRASH", 70, 900))
