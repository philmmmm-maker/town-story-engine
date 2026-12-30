"""Writes story.json for 'Yummy Pies'. usage: python3 projects/yummy_pies/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
FILL = ["#d23a4a", "#6a3ad6", "#f2a23a", "#3aa860"]
TOP = 2.5
def TABLE(x=0, z=-4.0, w=4.4):
    wood = "#8a5a32"
    out = [dict(shape="box", pos=[x, TOP - 0.1, z], size=[w, 0.2, 1.8], color=wood), dict(shape="box", pos=[x, TOP - 0.02, z], size=[w - 0.2, 0.04, 1.6], color="#f4f0e8")]
    out += [dict(shape="box", pos=[x + dx, (TOP - 0.2) / 2, z + dz], size=[0.2, TOP - 0.2, 0.2], color=wood) for dx in (-w / 2 + 0.2, w / 2 - 0.2) for dz in (-0.7, 0.7)]
    return out
def PIE(x, y, z, f, s=1.0, fill="#d23a4a", rot=0):
    k = dict(appear=f, start=f)
    out = [dict(shape="cyl", pos=[x, y + 0.12 * s, z], size=[1.0 * s, 0.24 * s, 1.0 * s], color="#e0a858", rotZ=rot, **k),
           dict(shape="cyl", pos=[x, y + 0.25 * s, z], size=[0.82 * s, 0.04 * s, 0.82 * s], color=fill, rotZ=rot, **k)]
    out += [dict(shape="box", pos=[x, y + 0.28 * s, z + dz * s], size=[0.8 * s, 0.03 * s, 0.08 * s], color="#f0c070", rotZ=rot, **k) for dz in (-0.2, 0.2)]
    return out
def HEAP(seed, f0, f1, n, cx=0, cz=-4.0, w=6.0, h=9.0):
    r = random.Random(seed); out = []
    for i in range(n):
        t = i / n; y = TOP + t * h; rad = w * (1 - t * 0.5)
        out += PIE(cx + r.uniform(-rad, rad), y, cz + r.uniform(-2.5, 2.5), int(f0 + (f1 - f0) * t), r.uniform(1.0, 1.4), r.choice(FILL), r.uniform(-25, 25))
    return out
MANUAL_SFX.update({0: [SND(fd(0, 10), "pop_c", -3)], 16: [SND(fd(16, 21), "pop_c", -3)],
                   23: [SND(fd(23, 29) + 4 * i, "pop_c", -5 - i * 0.5) for i in range(6)],
                   31: [SND(fd(31, 34) + 8 * i, "pop_soft", -6) for i in range(5)], 40: [SND(fd(40, 41), "riser", -2), SND(fd(40, 49), "whoosh_air", -2)],
                   50: [SND(fd(50, 56), "pop_soft", -5)]})
TCAM = lambda push=0.05: cam([0, 3.4, -5], [1.0, 4.4, 5.5], push=push)

# 0 HOOK: a tiny pie pops up on the table in front of Ash
S("hook", at(0), "kitchen", [A("ash", 0, -6, 0, "bigHappy", clips=[("pointUp", 8)])], TCAM(0.06),
  vfx=[props(*TABLE(), *PIE(0.4, TOP, -3.8, fd(0, 10), 0.8))])
# 16 My brother said it once. One pie.
S("bro", at(16), "kitchen", [A("bro", 0, -6, 0, "dotSmile")], TCAM(), vfx=[props(*TABLE(), *PIE(0.4, TOP, -3.8, fd(16, 21), 0.8, FILL[2]))])
# 23 Mom said it about Grandma's soup. Six pies.
S("mom", at(23), "kitchen", [A("mom", 0, -6, 0, "laugh")], TCAM(),
  vfx=[props(*TABLE(), dict(shape="cyl", pos=[0, TOP + 0.2, -4.4], size=[0.8, 0.4, 0.8], color="#f4f4f4"), dict(shape="cyl", pos=[0, TOP + 0.38, -4.4], size=[0.66, 0.04, 0.66], color="#e8a23a"),
             *[p for i in range(6) for p in PIE([-1.6, -0.8, 0.8, 1.6, -1.2, 1.2][i], TOP + (0.3 if i > 3 else 0), [-3.5, -3.6, -3.6, -3.5, -3.9, -3.9][i], fd(23, 29) + 4 * i, 0.6, FILL[i % 4])])])
# 31 Then Grandpa said yummy at dinner all night long,
S("grandpa", at(31), "kitchen", [A("grandpa", 0, -6, 0, "bigHappy", clips=[("armsUp", 33)])], cam([0, 3.6, -5], [1.4, 4.8, 6.5], push=0.06),
  vfx=[props(*TABLE(), *HEAP(1, fd(31, 34), fd(31, 39), 12, w=1.8, h=1.2))])
# 40 and pies filled the whole kitchen up to the ceiling.
S("ceiling", at(40), "kitchen", [A("grandpa", 0, -6.5, 0, "hollowShock", clips=[HELD("armsUp")], talk=False)], cam([0, 5.0, -5], [2.5, 6.0, 9.0], push=0.08),
  vfx=[props(*TABLE(), *HEAP(2, -10, fd(40, 49), 90, w=6.0, h=8.0))])
# 50 Now he only says it in his head.
S("head", at(50), "kitchen", [A("grandpa", 0, -6, 0, "dotSmile", talk=False)], cam([0, 4.4, -6], [1.2, 4.6, 7.5], push=0.04),
  vfx=[props(*TABLE(), *PIE(0.5, TOP, -3.8, -10, 0.8, FILL[1]), dict(shape="ball", pos=[1.5, 6.4, -6], size=[1.4, 1.0, 0.3], color="#ffffff", appear=fd(50, 53)),
             dict(shape="ball", pos=[0.9, 5.6, -6], size=[0.3, 0.3, 0.2], color="#ffffff", appear=fd(50, 53)), *PIE(1.5, 6.25, -5.8, fd(50, 56), 0.5, FILL[0]))])
# 58 Did you say yummy today?
S("you", at(58), "street", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 59)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/yummy_pies.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
