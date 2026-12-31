"""Writes story.json for 'Oops Bananas'. usage: python3 projects/oops_bananas/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
def PEEL(x, z, f, s=1.4, drop=3.0):
    """a banana peel lying on the ground, flaps spread; it drops from a little above at frame f"""
    k = dict(appear=f, start=f, vel=[0, -9, 0], floor=0.0) if drop else dict(appear=f)
    y = drop
    out = [dict(shape="ball", pos=[x, y + 0.16 * s, z], size=[0.36 * s, 0.3 * s, 0.36 * s], color="#ffd83a", **k),
           dict(shape="box", pos=[x, y + 0.36 * s, z], size=[0.08 * s, 0.14 * s, 0.08 * s], color="#6a4a1a", **k)]
    for dx, dz, rz in ((-0.32, 0.05, 20), (0.32, 0.05, -20), (0, 0.34, 0), (0, -0.3, 0)):
        out.append(dict(shape="box", pos=[x + dx * s, y + 0.06 * s, z + dz * s], size=[(0.5 if dz == 0 else 0.2) * s, 0.06 * s, (0.2 if dz == 0 else 0.5) * s], color="#f6c82a", rotZ=rz, **k))
    return out
def CARPET(seed, f0, f1, n, xr=(-8, 8), zr=(-28, -1)):
    r = random.Random(seed); out = []
    for i in range(n):
        out += PEEL(r.uniform(*xr), r.uniform(*zr), r.randint(f0, f1), r.uniform(1.4, 2.0), drop=r.uniform(2, 6))
    return out
MANUAL_SFX.update({0: [SND(fd(0, 11), "pop_c", -3)], 15: [SND(fd(15, 20), "pop_c", -3)],
                   23: [SND(fd(23, 24), "thud", -4)] + [SND(fd(23, 30) + 5 * i, "pop_c", -5 - i * 0.5) for i in range(4)],
                   35: [SND(fd(35, 38) + 8 * i, "pop_soft", -6) for i in range(5)], 45: [SND(fd(45, 46), "riser", -2), SND(fd(45, 49), "whoosh_air", -2)],
                   51: [SND(fd(51, 56), "pop_soft", -8)]})
GCAM = lambda push=0.05: cam([0, 2.2, -5.5], [1.0, 4.4, 5.0], push=push)

# 0 HOOK: a banana peel lands at Ash's feet
S("hook", at(0), "street", [A("ash", -0.6, -6.5, 8, "hollowShock", clips=[("pointUp", 8)])], GCAM(0.06),
  vfx=[props(*PEEL(0.9, -4.6, fd(0, 11)))], crowds=TOWN(2, walk=0.2))
# 15 My brother said it once. One banana peel.
S("bro", at(15), "street", [A("bro", -0.6, -6.5, 8, "nervous")], GCAM(), vfx=[props(*PEEL(0.9, -4.6, fd(15, 20)))])
# 23 Mom dropped the groceries and said it four times. Four banana peels.
S("mom", at(23), "street", [A("mom", 0, -6.8, 0, "worried")], GCAM(),
  vfx=[props(dict(shape="box", pos=[-0.9, 0.5, -5.6], size=[0.9, 1.0, 0.6], color="#c8a070"),
             *[dict(shape="ball", pos=[x, 0.2, z], size=[0.36] * 3, color=c) for x, z, c in ((-0.1, -5.0, "#d22a2a"), (0.5, -5.4, "#ff8a1a"), (-1.7, -5.0, "#d22a2a"))],
             *[p for i in range(4) for p in PEEL([-1.6, -0.4, 0.8, 1.9][i], [-4.2, -3.8, -4.1, -4.6][i], fd(23, 30) + 5 * i, 1.2)])], crowds=TOWN(3, walk=0.2))
# 35 Then Grandpa said oops all the way down the street,
S("grandpa", at(35), "street", [A("grandpa", 0, -6, 0, "nervous", clips=[("wave", 37)])], cam([0, 3.0, -6], [1.6, 4.6, 9.0], push=0.06),
  vfx=[props(*CARPET(1, fd(35, 38), fd(35, 44), 12, xr=(-3.5, 3.5), zr=(-9, -3)))], crowds=TOWN(4, walk=0.4))
# 45 and the whole street turned yellow.
S("yellow", at(45), "street", [A("grandpa", 0, -6, 0, "hollowShock", clips=[HELD("armsUp")], talk=False)], cam([0, 1.5, -10], [2.5, 8.0, 10.0], push=0.08),
  vfx=[props(*CARPET(2, -10, fd(45, 50), 220))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 51 Now he says whoopsie, and nothing happens.
S("whoopsie", at(51), "street", [A("grandpa", 0, -6.5, 0, "smug", clips=[("handUpQuick", 53)])], GCAM(0.04), crowds=TOWN(6, walk=0.2))
# 58 Did you say oops today?
S("you", at(58), "street", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 59)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/oops_bananas.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
