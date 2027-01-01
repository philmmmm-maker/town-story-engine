"""Writes story.json for 'Whoa Planets'. usage: python3 projects/whoa_planets/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
PCOL = ["#ff8a3d", "#3fb6ff", "#b06aff", "#7be04a", "#ffd23f", "#ff5f7a"]
def PLANET(x, y, z, f, c, s=1.5, ring=True, **k):
    """a tiny planet (ball) with an optional tilted ring, turning slowly"""
    k = dict(appear=f, **k)
    out = [dict(shape="ball", pos=[x, y, z], size=[0.7 * s] * 3, color=c, glow=0.3, spin=[0, 60, 0], **k)]
    if ring: out.append(dict(shape="cyl", pos=[x, y, z], size=[0.62 * s, 0.03 * s, 0.62 * s], color="#f4ecd0", rotZ=22, rotX=12, **k))
    return out
def GALAXY(f0, f1, cx=0, cy=18, cz=-45, arms=3, n=40, seed=3):
    r = random.Random(seed); out = []
    for a in range(arms):
        for i in range(n):
            rr = 0.8 + 14 * i / n; ang = a * 2 * math.pi / arms + rr * 0.32
            f = f0 + int((f1 - f0) * i / n)
            out.append(dict(shape="ball", pos=[cx + rr * math.cos(ang) + r.uniform(-0.6, 0.6), cy + 0.6 * rr * math.sin(ang) + r.uniform(-0.5, 0.5), cz], size=[r.uniform(0.3, 0.7)] * 3,
                            color=r.choice(["#ffffff", "#cfe0ff", "#ffe6b0", "#e0c8ff"]), glow=2.0, appear=f))
    out.append(dict(shape="ball", pos=[cx, cy, cz], size=[2.4] * 3, color="#fff2d0", glow=3.0, appear=f0))
    return out
BAGS = [dict(shape="box", pos=[x, 1.0, z], size=[1.0, 1.4, 0.5], color=c) for x, z, c in ((-2.2, -5.0, "#ff5f7a"), (2.3, -5.2, "#3fb6ff"), (-2.9, -6.2, "#ffd23f"), (3.0, -6.4, "#7be04a"))]
CART = [dict(shape="box", pos=[0, 1.4, -6], size=[3.0, 2.0, 2.4], color="#d8342a"), dict(shape="box", pos=[0, 0.25, -6], size=[20, 0.3, 0.5], color="#8a8a96", rotZ=-8),
        dict(shape="box", pos=[0, 0.25, -7.2], size=[20, 0.3, 0.5], color="#8a8a96", rotZ=-8)] + [dict(shape="cyl", pos=[x, -2.0, -6.6], size=[0.25, 4.5, 0.25], color="#a0a0aa") for x in (-6, 0, 6)]
BOARD = [dict(shape="box", pos=[3.2, 4.0, -8.5], size=[4.0, 2.6, 0.2], color="#1f4a32"), dict(shape="ball", pos=[2.4, 4.2, -8.38], size=[0.5, 0.5, 0.05], color="#f4f4f4"),
         dict(shape="box", pos=[3.6, 4.2, -8.38], size=[1.2, 0.08, 0.05], color="#f4f4f4"), dict(shape="box", pos=[3.6, 3.7, -8.38], size=[1.6, 0.08, 0.05], color="#f4f4f4")]
MANUAL_SFX.update({0: [SND(fd(0, 10), "pop_c", -3)], 15: [SND(fd(15, 19), "pop_c", -3)],
                   22: [SND(fd(22, 27) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   34: [SND(fd(34, 36), "whoosh_air", -2)], 40: [SND(fd(40, 43), "riser", -2)],
                   47: [SND(fd(47, 50), "pop_soft", -6)]})
WCAM = lambda push=0.05: cam([0.3, 4.6, -6], [1.2, 4.8, 9.5], push=push)

# 0 HOOK: a tiny planet appears next to Ash's head
S("hook", at(0), "street", [A("ash", -0.4, -6, 8, "hollowShock")], WCAM(0.06), vfx=[props(*PLANET(1.6, 5.4, -5.6, fd(0, 10), PCOL[0]))], crowds=TOWN(2, walk=0.2))
# 15 My brother said it once. One planet.
S("bro", at(15), "street", [A("bro", -0.4, -6, 8, "dotSmile")], WCAM(), vfx=[props(*PLANET(1.6, 5.4, -5.6, fd(15, 19), PCOL[1]))])
# 22 Mom found a giant sale and said it nine times. Nine planets.
S("mom", at(22), "plaza", [A("mom", 0, -6, 0, "laugh", clips=[HELD("armsUp")])], cam([0, 5.0, -6], [1.2, 4.8, 11.5], push=0.04),
  vfx=[props(*BAGS, *[p for i in range(9) for p in PLANET(3.0 * math.cos(math.pi * i / 8), 5.0 + 2.2 * math.sin(math.pi * i / 8), -6.4, fd(22, 27) + 4 * i, PCOL[i % 6], 1.1, ring=i % 2 == 0)])],
  crowds=TOWN(4, walk=0.3))
# 34 Then Grandpa rode the roller coaster,
S("coaster", at(34), "plaza", [A("grandpa", 0, -6, 0, "scream", clips=[HELD("armsUp")])], cam([0, 3.6, -6], [2.0, 4.6, 9.0], push=0.08, shake=RUMBLE(0, 60)), vfx=[props(*CART)])
# 40 and a whole galaxy filled the sky.
S("galaxy", at(40), "night", [A("grandpa", 0, -6, 0, "hollowShock", clips=[HELD("armsUp")], talk=False)], cam([0, 11.0, -20], [1.5, 3.0, 9.0], push=0.05, fov=60),
  vfx=[props(*GALAXY(fd(40, 41), fd(40, 45)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 47 Now Grandpa teaches space class every night.
S("class", at(47), "night", [A("grandpa", -0.8, -6, 15, "bigHappy", clips=[("pointUp", fd(47, 49))]), A("bro", 3.4, -4.0, -55, "bigHappy", talk=False)],
  cam([0.8, 4.8, -6], [1.0, 5.0, 12.0], push=0.04), vfx=[props(*BOARD, *PLANET(-2.6, 6.2, -6.2, -10, PCOL[0]), *PLANET(1.2, 6.8, -6.6, -10, PCOL[2]), *PLANET(-1.0, 7.6, -7.0, -10, PCOL[1], 1.2, False))])
# 54 Did you say whoa today?
S("you", at(54), "street", [A("ash", -0.4, -6, 6, "smug", clips=[("handUpQuick", 55)])], WCAM(0.05), vfx=[props(*PLANET(1.6, 5.4, -5.6, -10, PCOL[4]))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/whoa_planets.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
