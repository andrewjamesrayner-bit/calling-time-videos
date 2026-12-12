
# ================= MG ROVER story =================
_o = []
for _w in WORDS:
    _w = list(_w)
    if _w[0].lower().startswith("bard"): _w[0] = "barred."
    if _w[0][:1] in ",." and len(_w[0]) > 1 and _o: _o[-1][0] += _w[0]; _o[-1][2] = _w[2]; continue
    _o.append(_w)
WORDS[:] = _o
ROVERG = (0.15, 0.35, 0.25)
def tenner(c, x, y, s=1.0, ang=0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    rrect(c, -150, -75, 300, 150, 14, fill=(0.85, 0.55, 0.30), stroke=INK, lw=8)
    circle(c, -80, 0, 42, fill=(0.95, 0.75, 0.5), stroke=INK, w=5)
    text(c, "£10", 50, 10, 70, INK); c.restore()
def topcard(c):
    rrect(c, 60, 150, W - 120, 210, 34, fill=WHITE, stroke=INK, lw=8)
    text(c, "A CAR COMPANY SOLD FOR", W / 2, 215, 50, INK)
    text(c, "£10", W / 2, 298, 80, RED)
HL0 = {"barred", "oi", "bust", "gone", "shut", "through", "petrol", "why", "out", "hope", "sliding"}
GOLDW0 = {"ten", "pounds", "two", "thousand", "five", "six", "four", "years", "week", "tenner", "£10", "2000", "2005", "6,000"}
HL = {h.strip(".") for h in HL0}; GOLDW = {g.strip(".") for g in GOLDW0}
CL = 13
SPIT_LI, SPIT_WORD, SPIT_BADGE = 8, "Gone", "6,000 JOBS?!"
MORAL_LI, MORAL_WORD, MORAL_BADGE = 11, "why", "ASK WHY IT'S A TENNER"
LABELS = {"smug": "BARGAIN", "facepalm": "OH NO", "wince": "OOF", "jaw": "A TENNER?!"}
PUNCHW = [(0, "pounds"), (3, "petrol"), (6, "through"), (7, "bust"), (9, "paid")]
SPEC = [("hook", 0, None), ("factory", 1, None), ("buyers", 2, None), ("price", 3, None), ("rename", 4, None),
        ("slide", 5, None), ("dealfail", 6, None), ("bust", 7, None), ("spit", 8, "Gone"), ("sum", 9, None),
        ("fair", 10, None), ("moral", 11, None), ("bell", 12, None), ("cheeky", 13, None)]
def reactions():
    return [(W_(3, "petrol") + 0.05, W_(3, "petrol") + 1.1, "jaw", 895, 560),
            (W_(6, "through") + 0.05, W_(6, "through") + 1.1, "facepalm", 170, 560),
            (W_(9, "paid") + 0.1, W_(9, "paid") + 1.1, "wince", 895, 560)]
def story(c, name, t, d, li, s0, tm):
    if name == "hook":
        floor(c)
        car(c, lerp(1400, W / 2, ease(clamp(t / 0.35))), GROUND - 60, 1.4)
        k = ease(clamp((t - 0.3) / 0.25))
        if t > 0.3: tenner(c, W / 2, lerp(300, 720, k), 1.3, ang=lerp(1.0, -0.1, k))
        if k >= 1: hitshake(tm, s0 + 0.55, 22)
        tb = W_(0, "BMW") - s0
        if t > tb: stamp(c, "SOLD!", W / 2, 1450, clamp((t - tb) / 0.18), size=110)
    elif name == "factory":
        floor(c)
        building(c, 200, GROUND, 680, 560, "ROVER|LONGBRIDGE", sign=ROVERG)
        for j in range(4):
            man(c, 150 + j * 260, hip(0.6), 0.6, walkpose(t + j * 0.3), outfit="worker", mouth="smile")
        tb = W_(1, "Birmingham") - s0
        badge(c, W / 2, 470, "BIRMINGHAM", ph(t, tb, 0.25), size=60)
        tt = W_(1, "Thousands") - s0
        badge(c, W / 2, 1500, "THOUSANDS OF WORKERS", ph(t, tt, 0.25), fill=GOLD, size=60)
    elif name == "buyers":
        floor(c)
        badge(c, 250, 470, "2000", ph(t, 0.05, 0.25), size=64)
        to = W_(2, "out") - s0
        man(c, 260, hip(1.0), 1.0, P(ra=(-150, -110), la=(150, 110)) if t > to else P(), outfit="tycoon", mouth="grin" if t > to else "flat")
        if t > to: badge(c, 260, 600, "I'M OUT", ph(t, to, 0.25), fill=WHITE, size=50)
        tf = W_(2, "four") - s0
        for j in range(4):
            if t > tf + j * 0.12:
                k = ease(clamp((t - tf - j * 0.12) / 0.4))
                man(c, lerp(1250, 560 + j * 130, k), hip(0.75), 0.75, walkpose(t) if k < 1 else P(ra=(-140, -100)), outfit="tycoon", mouth="grin")
        badge(c, W / 2, 1500, "4 LOCAL BUSINESSMEN", ph(t, tf + 0.4, 0.25), fill=GREEN, col=WHITE, size=58)
    elif name == "price":
        floor(c)
        tp = W_(3, "Ten") - s0
        if t > tp: tenner(c, 330, lerp(500, 780, ease(clamp((t - tp) / 0.3))), 1.0, ang=-0.1)
        tq = W_(3, "Less") - s0
        if t > tq:
            k = pop(ph(t, tq, 0.3))
            c.save(); c.translate(800, GROUND); c.scale(k, k)
            rrect(c, -90, -300, 180, 300, 16, fill=RED, stroke=INK, lw=8); text(c, "FUEL", 0, -180, 44, WHITE)
            line(c, [(90, -240), (150, -200), (150, -60)], 10, INK); c.restore()
            stamp(c, "LESS THAN A TANK", W / 2, 1460, clamp((t - tq) / 0.18), size=fit(c, "LESS THAN A TANK", 80, 900))
    elif name == "rename":
        floor(c)
        building(c, 220, GROUND, 640, 520, "MG ROVER", sign=ROVERG)
        tp = W_(4, "promised") - s0
        man(c, 900, hip(0.8), 0.8, P(ra=(-160, -150)), outfit="tycoon", mouth="grin")
        badge(c, W / 2, 1500, "WE'LL SAVE IT!", ph(t, tp, 0.25), fill=GOLD, size=70)
    elif name == "slide":
        floor(c)
        badge(c, 250, 470, "2005", ph(t, 0.05, 0.25), size=64)
        pts = [(160, 600), (400, 700), (640, 850), (900, 1050)]
        k = clamp(t / 1.2); n = max(2, int(2 + k * 2))
        line(c, pts[:n], 16, RED)
        th = W_(5, "hope") - s0
        badge(c, W / 2, 1500, "LAST HOPE: A CHINA DEAL", ph(t, th - 0.6, 0.25), fill=GOLD, size=fit(c, "LAST HOPE: A CHINA DEAL", 60, 900))
    elif name == "dealfail":
        floor(c)
        tt = W_(6, "through") - s0
        k = ease(clamp((t - tt) / 0.3)) if t > tt else 0
        c.save(); c.translate(W / 2, 800)
        rrect(c, -220 - 80 * k, -280, 220, 560, 6, fill=WHITE, stroke=INK, lw=8)
        rrect(c, 0 + 80 * k, -280, 220, 560, 6, fill=WHITE, stroke=INK, lw=8)
        text(c, "DE", -110 - 80 * k, 0, 80, INK); text(c, "AL", 110 + 80 * k, 0, 80, INK); c.restore()
        badge(c, 250, 470, "APRIL 2005", ph(t, 0.05, 0.25), size=58)
        if t > tt: stamp(c, "DEAL OFF", W / 2, 1450, clamp((t - tt) / 0.18), size=100); hitshake(tm, s0 + tt, 18)
    elif name == "bust":
        floor(c)
        tb = W_(7, "bust") - s0
        building(c, 220, GROUND, 640, 520, "MG ROVER", sign=ROVERG, k=clamp((t - tb) / 0.9) if t > tb else 0, t=t)
        ts = W_(7, "shut") - s0
        if t > ts:
            k = ease(clamp((t - ts) / 0.3))
            for sgn in (-1, 1):
                x0 = W / 2 + sgn * lerp(520, 10, k)
                for j in range(5): line(c, [(x0 + sgn * j * 50, 850), (x0 + sgn * j * 50, GROUND)], 12, INK)
            hitshake(tm, s0 + ts + 0.3, 20)
            stamp(c, "GATES SHUT", W / 2, 1460, clamp((t - ts - 0.2) / 0.18), size=96)
    elif name == "sum":
        floor(c)
        tenner(c, 280, 750, 0.9)
        text(c, "vs", W / 2, 770, 80, INK)
        tj = W_(9, "Six") - s0
        if t > tj: counter(c, 790, 790, "", 6000, "", clamp((t - tj) / 0.8), size=110)
        if t > tj: text(c, "JOBS", 790, 900, 56, INK)
        tp = W_(9, "paid") - s0
        badge(c, W / 2, 1500, "WHO PAID?", ph(t, tp, 0.25), fill=RED, col=WHITE, size=80)
    elif name == "fair":
        floor(c)
        badge(c, W / 2, 480, "IN FAIRNESS...", ph(t, 0.05, 0.25), fill=WHITE, size=80)
        man(c, 330, hip(1.0), 1.0, P(ra=(-30, -150), la=(30, 20)), outfit="tycoon", mouth="frown", brow="worried")
        car(c, 780, GROUND - 60, 0.8)
        badge(c, W / 2, 1500, "BMW COULDN'T FIX IT EITHER", ph(t, d * 0.3, 0.25), fill=GOLD, size=fit(c, "BMW COULDN'T FIX IT EITHER", 60, 900))
