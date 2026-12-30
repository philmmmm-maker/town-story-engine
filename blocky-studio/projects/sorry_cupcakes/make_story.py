"""Writes story.json for 'Sorry Cupcakes'. usage: python3 projects/sorry_cupcakes/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
FROST = ["#ff9ec8", "#fff4e0", "#9fd8ff", "#c9a2ff", "#ffe27a"]
def CAKE(x, y, z, f, s=1.0, frost="#ff9ec8", vel=(0, 0, 0), floor=None):
    """a little cupcake: striped wrapper, frosting, cherry; appears at frame f"""
    k = dict(appear=f, start=f, vel=list(vel))
    if floor is not None: k["floor"] = floor
    return [dict(shape="cyl", pos=[x, y, z], size=[0.5 * s, 0.36 * s, 0.5 * s], color="#e8566a", **k),
            dict(shape="ball", pos=[x, y + 0.3 * s, z], size=[0.62 * s, 0.4 * s, 0.62 * s], color=frost, **k),
            dict(shape="ball", pos=[x, y + 0.56 * s, z], size=[0.16 * s] * 3, color="#d21a2a", glow=0.4, **k)]
def PILE(seed, cx, cz, f0, f1, n, w=4.0, h=6.0, s=1.1):
    r = random.Random(seed); out = []
    for i in range(n):
        t = i / n; y = 0.3 + t * h; rad = w * (1 - t * 0.8)
        a = r.uniform(0, 2 * math.pi); d = r.uniform(0, rad)
        out += CAKE(cx + math.cos(a) * d, y, cz + math.sin(a) * d * 0.6, int(f0 + (f1 - f0) * t), s, r.choice(FROST))
    return out
def RAIN(seed, f0, f1, n=24):
    r = random.Random(seed); out = []
    for i in range(n):
        out += CAKE(r.uniform(-6, 6), r.uniform(9, 13), r.uniform(-9, -3), r.randint(f0, f1), 0.9, r.choice(FROST), vel=(0, -4, 0), floor=0.2)
    return out
MANUAL_SFX.update({0: [SND(fd(0, 10), "pop_c", -3)], 15: [SND(fd(15, 20), "pop_c", -3)],
                   22: [SND(fd(22, 26), "thud", -4)] + [SND(fd(22, 30) + 5 * i, "pop_c", -5 - i) for i in range(3)],
                   34: [SND(fd(34, 37) + 9 * i, "pop_soft", -6) for i in range(5)], 44: [SND(fd(44, 47), "riser", -2), SND(fd(44, 50), "thud", -2)],
                   56: [SND(fd(56, 59), "pop_soft", -5)]})

# 0 HOOK: a cupcake pops into Ash's hands
S("hook", at(0), "street", [A("ash", 0, -6, 0, "bigHappy", clips=[HELD("presentPlate")])], cam([0, 3.7, -6], [1.0, 4.1, 8.6], push=0.05),
  vfx=[props(*CAKE(0, 3.3, -4.5, fd(0, 10), 1.3))], crowds=TOWN(2, walk=0.2))
# 15 My brother said it once. One cupcake.
S("bro", at(15), "street", [A("bro", 0, -6, 0, "dotSmile", clips=[HELD("presentPlate")])], cam([0, 3.7, -6], [1.0, 4.1, 8.6], push=0.04),
  vfx=[props(*CAKE(0, 3.3, -4.5, fd(15, 20), 1.3, "#9fd8ff"))])
# 22 Mom bumped into the door and said it three times. Three cupcakes.
S("mom", at(22), "kitchen", [A("mom", 0, -6, 0, "worried", clips=[HELD("presentPlate")])],
  cam([0, 3.7, -6], [1.0, 4.1, 8.6], push=0.04),
  vfx=[props(*[p for i in range(3) for p in CAKE(-0.7 + 0.7 * i, 3.3 + 0.5 * (i == 1), -4.5, fd(22, 30) + 5 * i, 1.0, FROST[i])])])
# 34 Then Grandpa said sorry to everyone he passed all afternoon,
S("grandpa", at(34), "street", [A("grandpa", 0, -6, 0, "nervous", clips=[("wave", 36)])], cam([0, 4.4, -6], [1.6, 4.6, 9.0], push=0.06),
  vfx=[props(*PILE(1, 0, -5.2, fd(34, 37), fd(34, 43), 10, w=1.4, h=2.2, s=0.8))], crowds=TOWN(4, walk=0.4))
# 44 and he got buried under a cupcake mountain taller than the house.
S("mountain", at(44), "street", [A("grandpa", 0, -6, 0, "hollowShock", clips=[HELD("armsUp")], talk=False)], cam([0, 6.0, -6], [2.0, 6.5, 16.0], push=0.08),
  vfx=[props(*PILE(2, 0, -5.0, -10, fd(44, 50), 110, w=5.5, h=11.0, s=1.5), *RAIN(3, 0, fd(44, 54), 20))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 56 Now he just hands everyone a cupcake instead.
S("share", at(56), "street", [A("grandpa", -1.6, -6, 25, "bigHappy", clips=[HELD("presentPlate")]), A("bro", 1.8, -6, -25, "laugh", talk=False)],
  cam([0, 3.8, -6], [0.8, 4.4, 11.0], push=0.05),
  vfx=[props(*CAKE(-0.9, 3.3, -5.0, -10, 0.9, "#ffe27a"))], crowds=TOWN(6, walk=0.3, cheer=0.3))
# 64 Did you say sorry today?
S("you", at(64), "street", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 65)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/sorry_cupcakes.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
