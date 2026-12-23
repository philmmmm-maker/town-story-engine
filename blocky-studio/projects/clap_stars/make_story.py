"""Writes story.json for 'Clap Stars'. usage: python3 projects/clap_stars/make_story.py (from the studio folder)"""
import os, math, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_c", g=0: {"type": t, "at": f, "gain": g}
COLS = ["#ffe84a", "#fff6c8", "#ffd27a", "#bfe8ff", "#ffc8f0"]
def STAR(x, y, z, f, col="#ffe84a", s=1.0, vy=3.0, vx=0.0, spin=90):
    """an 8-point glowing star: four thin crossed bars and a round middle, rising and slowly turning"""
    k = dict(color=col, glow=1.1, vel=[vx, vy, 0], start=f, appear=f)
    out = [dict(shape="ball", pos=[x, y, z], size=[0.55 * s] * 3, **k)]
    for i, r in enumerate((0, 45, 90, 135)):
        L = 1.5 if i % 2 == 0 else 1.0
        out.append(dict(shape="box", pos=[x, y, z], size=[0.22 * s, L * s, 0.12 * s], rotZ=r, spin=[0, 0, spin], **k))
    return out
def SKY(seed, n, f0, f1, x0=-22, x1=22, y0=12, y1=26, z=-45, s=0.8):
    r = random.Random(seed); out = []
    for i in range(n): out += STAR(r.uniform(x0, x1), r.uniform(y0, y1), z + r.uniform(-8, 8), r.randint(f0, f1), r.choice(COLS), s * r.uniform(0.7, 1.3), 0, spin=r.uniform(-40, 40))
    return out
CLAP = lambda x, z, f, col="#ffe84a", s=1.0, vy=3.0: STAR(x + 1.0, 3.8, z + 1.2, f, col, s, vy, 0.8)
DRAWING = lambda x, y, z: [dict(shape="box", pos=[x, y, z], size=[1.6, 1.2, 0.05], color="#fbfbf4"), dict(shape="ball", pos=[x - 0.3, y + 0.15, z + 0.04], size=[0.45, 0.45, 0.02], color="#ffb02e"),
                           dict(shape="box", pos=[x + 0.3, y - 0.25, z + 0.04], size=[0.6, 0.25, 0.02], color="#4ade80"), dict(shape="box", pos=[x + 0.35, y + 0.2, z + 0.04], size=[0.12, 0.5, 0.02], color="#4ac8ff")]
PLATE = lambda x, y, z: [dict(shape="cyl", pos=[x, y, z], size=[1.4, 0.08, 1.4], color="#f4f2ee"), dict(shape="ball", pos=[x, y + 0.2, z], size=[0.8, 0.35, 0.8], color="#c0602e")]
def CAKE(x, z, y=2.9):
    out = [dict(shape="cyl", pos=[x, y, z], size=[1.6, 0.8, 1.6], color="#ffc8e0"), dict(shape="cyl", pos=[x, y + 0.45, z], size=[1.62, 0.12, 1.62], color="#ffffff")]
    for dx in (-0.4, 0, 0.4): out += [dict(shape="box", pos=[x + dx, y + 0.75, z], size=[0.1, 0.45, 0.1], color="#4ac8ff"), dict(shape="ball", pos=[x + dx, y + 1.05, z], size=[0.14, 0.22, 0.14], color="#ffb02e", glow=2.0)]
    return out
POP = lambda f, g=0: [SND(f, "pop_b", g), SND(f + 2, "ding", g - 6)]
F21 = 8; F28 = (6, 6 + fd(28, 29)); F45 = fd(45, 46) + 6
MANUAL_SFX.update({0: POP(10), 7: POP(4, -2), 21: [SND(F21, "thud", -4)] + POP(F21), 28: POP(F28[0]) + POP(F28[1]), 30: [SND(fd(30, 34), "crowd_cheer", -2)] + [SND(fd(30, 34) + 4 + 5 * i, "pop_c", -4) for i in range(6)],
                   38: [SND(0, "riser", -4)] + [SND(4 + 6 * i, "pop_soft", -6) for i in range(6)], 45: [SND(F45, "thud", 2)] + POP(F45 + 1, 2), 53: POP(fd(53, 56), -2)})

# 0 In this town, every time you clap,  HOOK: a star pops out of Ash's clap
S("hook", at(0), "street", [A("ash", 0, -6, 6, "bigHappy", clips=[("reachForward", 2)], talk=False)], cam([0, 5.5, -6], [1.4, 4.0, 9], push=0.12, rise=2, shake=IMPACT(10)),
  vfx=[props(*CLAP(0, -6, 10, s=1.2))], crowds=TOWN(2, walk=0.3))
# 7 a star pops out of your hands.
S("rule", at(7), "street", [A("ash", 0, -6, 6, "dotSmile", clips=[HELD("reachForward")], talk=False)], cam([0, 4.6, -5], [1.0, 4.0, 6], push=0.04, rise=5), vfx=[props(*CLAP(0, -6, 4, "#bfe8ff", vy=2.4))], crowds=TOWN(3, walk=0.3))
# 14 My brother clapped for his own drawing.
S("drawing", at(14), "street", [A("bro", 0, -6, 6, "smug", clips=[HELD("presentPlate")])], med(0, -6, side=1.2, dist=12, ty=4.0, push=0.06), vfx=[props(*DRAWING(0, 3.6, -4.9))], crowds=TOWN(4, walk=0.3))
# 21 Pop!
S("pop1", at(21), "street", [A("bro", 0, -6, 6, "bigHappy", clips=[("reachForward", 22)], talk=False)], cam([0, 6, -6], [1.2, 4.0, 9], push=0.08, rise=3, shake=IMPACT(F21)), vfx=[props(*CLAP(0, -6, F21, "#ffc8f0", 1.3, 4.0))])
# 22 Mom clapped when dinner was ready.
S("dinner", at(22), "kitchen", [A("mom", -4, -2.5, 20, "bigHappy", clips=[HELD("presentPlate")])], cam([-3, 4.4, -2.5], [4, 5.0, 7], push=0.1), vfx=[props(*PLATE(-3.8, 3.5, -1.5))])
# 28 Pop, pop!
S("pop2", at(28), "kitchen", [A("mom", -4, -2.5, 20, "laugh", clips=[("reachForward", 28)], talk=False)], cam([-3, 5.2, -2.5], [4, 5.0, 9], push=0.05, rise=3, shake=IMPACT(F28[1])),
  vfx=[props(*STAR(-2.6, 3.8, -1.3, F28[0], "#ffe84a", 1.0, 3.0, 0.6), *STAR(-2.6, 3.8, -1.3, F28[1], "#bfe8ff", 1.0, 3.0, 1.6))])
# 30 Then the whole street clapped for Grandpa's birthday.
S("party", at(30), "dusk", [A("grandpa", 0, -6, 6, "bigHappy", clips=[HELD("presentPlate")], talk=False)], cam([0, 5.0, -6], [2, 4.6, 10], push=0.05, rise=2),
  vfx=[props(*CAKE(0, -4.8, 3.0), *[p for i in range(8) for p in STAR(random.Random(i).uniform(-10, 10), 4.0, random.Random(i + 50).uniform(-22, -10), fd(30, 34) + 4 + 5 * i, COLS[i % 5], 1.0, 4.0)])],
  crowds=TOWN(5, cheer=1.0, walk=0.0, z0=-34, z1=-16))
# 38 The night sky filled with new stars.
S("sky", at(38), "night", [], cam([0, 14, -40], [0, 3, 6], push=0.02, fov=62, rise=4), vfx=[props(*SKY(6, 30, -6, 30))], crowds=TOWN(6, walk=0.0, mood="stunned", z0=-30, z1=-10))
# 45 Grandpa clapped too, and made the biggest one.
S("biggest", at(45), "night", [A("grandpa", 0, -6, 6, "scream", clips=[("reachForward", 46)], talk=False)], cam([0, 7.5, -6], [2, 4.2, 14], push=0.05, rise=3, shake=IMPACT(F45)),
  vfx=[props(*STAR(1.8, 9.0, -7.5, F45, "#ffe84a", 2.6, 1.2, spin=60), *SKY(7, 10, -40, -20, y0=13, y1=24, z=-40))])
# 53 Who would you clap for?
S("you", at(53), "night", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 55)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), vfx=[props(*SKY(8, 10, -40, -20, y0=9, y1=16, z=-30, s=0.6), *CLAP(0, -6, fd(53, 56), vy=2.0))])

story = {"audio": "audio/clap_stars.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
