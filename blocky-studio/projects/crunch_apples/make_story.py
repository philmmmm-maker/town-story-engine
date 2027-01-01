"""Writes story.json for 'Crunch Apples'. usage: python3 projects/crunch_apples/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
REDS = ["#d8281e", "#e8402a", "#c01a1a", "#8ac83a", "#f0c030"]
def APPLE(x, y, z, f, s=1.0, c=0, **mv):
    """a shiny apple with a stem and a leaf; y = bottom"""
    k = dict(appear=f, **mv); C = REDS[c % len(REDS)]
    return [dict(shape="ball", pos=[x, y + 0.45 * s, z], size=[1.0 * s, 0.9 * s, 1.0 * s], color=C, **k),
            dict(shape="ball", pos=[x - 0.2 * s, y + 0.62 * s, z + 0.38 * s], size=[0.18 * s, 0.14 * s, 0.1 * s], color="#ffffff", glow=0.3, **k),
            dict(shape="cyl", pos=[x, y + 0.98 * s, z], size=[0.04 * s, 0.25 * s, 0.04 * s], color="#5a3a1e", **k),
            dict(shape="box", pos=[x + 0.14 * s, y + 1.0 * s, z], size=[0.24 * s, 0.05 * s, 0.13 * s], color="#3a9a2a", rotZ=25, **k)]
def ORCHARD(seed, f0, f1, n, x=(-12, 12), z=(-40, -2), avoid=None):
    r = random.Random(seed); out = []
    while n > 0:
        px, pz = r.uniform(*x), r.uniform(*z)
        if avoid and abs(px - avoid[0]) < 3.0 and pz > avoid[1] - 2.5: continue
        f = r.randint(f0, f1)
        for it in APPLE(px, 0, pz, f, r.uniform(0.9, 1.5), r.randint(0, 4)):   # each part drops from the sky and lands where it belongs
            y = it["pos"][1]; out.append(dict(it, pos=[it["pos"][0], y + 14, it["pos"][2]], vel=[0, -18, 0], start=f, floor=y))
        n -= 1
    return out
BOWL = [dict(shape="cyl", pos=[0, 3.25, -4.5], size=[0.6, 0.45, 0.35], color="#f6f2ea"), dict(shape="cyl", pos=[0, 3.46, -4.5], size=[0.55, 0.05, 0.55], color="#e8c070"),
        dict(shape="box", pos=[0.35, 3.7, -4.5], size=[0.08, 0.6, 0.08], color="#c8c8d0", rotZ=-25)]
def LEAVES(seed=2, n=160, f=None):
    r = random.Random(seed); c = ["#d8702a", "#e8a030", "#b8401e", "#8a5a2a", "#f0c040"]
    it = [dict(shape="box", pos=[x_ := r.uniform(-2.8, 2.8), r.uniform(0.05, 2.0) * (1 - abs(x_) / 3.0), -6.2 + r.uniform(-1.6, 1.8)], size=[0.6, 0.08, 0.42], color=r.choice(c), rotY=r.uniform(0, 180), rotZ=r.uniform(-30, 30)) for i in range(n)]
    if f is not None:   # some leaves fly up when he yells
        it += [dict(shape="box", pos=[r.uniform(-1.5, 1.5), 1.0, -6.5 + r.uniform(-1, 1)], size=[0.5, 0.06, 0.35], color=r.choice(c), appear=f, start=f, vel=[r.uniform(-3, 3), r.uniform(4, 8), r.uniform(0, 2)], spin=[200, 90, 0]) for i in range(24)]
    return it
PIE = [dict(shape="cyl", pos=[0, 3.3, -4.5], size=[0.75, 0.28, 0.65], color="#c88a3a"), dict(shape="cyl", pos=[0, 3.46, -4.5], size=[0.7, 0.06, 0.7], color="#e8b860"),
       *[dict(shape="box", pos=[dx, 3.5, -4.5], size=[0.1, 0.04, 1.2], color="#b87a2a") for dx in (-0.3, 0, 0.3)], *[dict(shape="box", pos=[0, 3.51, -4.5 + dz], size=[1.2, 0.04, 0.1], color="#b87a2a") for dz in (-0.3, 0, 0.3)]]
PIES = [p for i, (x, z) in enumerate(((-3.4, -7.5), (3.6, -7.8))) for p in [dict(shape="box", pos=[x, 1.1, z], size=[1.8, 2.2, 1.2], color="#8a5a3a"),
        dict(shape="cyl", pos=[x, 2.35, z], size=[0.6, 0.24, 0.55], color="#c88a3a"), dict(shape="cyl", pos=[x, 2.49, z], size=[0.56, 0.05, 0.56], color="#e8b860")]]
MANUAL_SFX.update({0: [SND(fd(0, 7), "pop_c", -3)], 8: [SND(fd(8, 11), "pop_c", -3)], 17: [SND(fd(17, 22), "pop_c", -3)],
                   24: [SND(fd(24, 31) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   35: [SND(fd(35, 37), "whoosh_air", -3)], 44: [SND(fd(44, 45) + 4 * i, "thud", -10 - i * 0.3) for i in range(10)],
                   50: [SND(fd(50, 52), "ding", -8)]})
MCAM = lambda push=0.05: cam([0.8, 3.0, -5.5], [1.4, 3.8, 10.0], push=push)

# 0 HOOK: an apple pops up next to Ash
S("hook", at(0), "street", [A("ash", -1.2, -6, 10, "hollowShock")], MCAM(0.06), vfx=[props(*APPLE(1.5, 0, -2.2, fd(0, 7), 1.5))], crowds=TOWN(2, walk=0.2))
# 8 a shiny red apple pops up next to you (closer)
S("apple", at(8), "street", [A("ash", -1.2, -6.5, 25, "bigHappy", talk=False)], cam([1.0, 2.2, -5.2], [2.6, 3.0, 3.8], push=0.04), vfx=[props(*APPLE(1.5, 0, -4.8, fd(8, 11), 1.2))], crowds=TOWN(2, walk=0.2))
# 17 My brother said it once. One apple.
S("bro", at(17), "street", [A("bro", -1.2, -6, 10, "bigHappy")], MCAM(), vfx=[props(*APPLE(1.5, 0, -2.2, fd(17, 23), 1.5, 1))])
# 24 Mom ate her cereal and said it nine times.
S("mom", at(24), "kitchen", [A("mom", 0, -7, 0, "laugh", clips=[HELD("presentPlate")])], cam([0, 3.2, -6], [1.2, 4.8, 11.5], push=0.04),
  vfx=[props(*[dict(it, pos=[it["pos"][0], it["pos"][1], it["pos"][2] - 1.0]) for it in BOWL], *[p for i in range(9) for p in APPLE(-4.4 + 1.1 * i, 0, -4.0 + 0.9 * (i % 2), fd(24, 31) + 4 * i, 0.7, i)])])
# 33 Nine apples. (wide)
S("nine", at(33), "kitchen", [A("mom", 0, -7, 0, "bigHappy", clips=[HELD("presentPlate")], talk=False)], cam([0, 2.4, -5], [-2.0, 6.0, 14.0], push=0.04),
  vfx=[props(*[dict(it, pos=[it["pos"][0], it["pos"][1], it["pos"][2] - 1.0]) for it in BOWL], *[p for i in range(9) for p in APPLE(-4.4 + 1.1 * i, 0, -4.0 + 0.9 * (i % 2), -10, 0.7, i)])])
# 35 Then Grandpa yelled it in a big leaf pile,
S("leaves", at(35), "street", [A("grandpa", 0, -6.5, 0, "smug", faces=[(37, "scream")], clips=[("armsUp", 37)])], cam([0, 3.2, -6], [1.6, 4.4, 10.0], push=0.06, shake=IMPACT(fd(35, 37))),
  vfx=[props(*LEAVES(f=fd(35, 37)))])
# 44 and apples filled the whole town.
S("fill", at(44), "plaza", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("armsUp")], talk=False)], cam([0, 3.0, -12], [1.5, 6.5, 9.0], push=0.06, fov=58),
  vfx=[props(*ORCHARD(4, fd(44, 45), fd(44, 49), 110, avoid=(0, -6)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 50 Now Grandpa bakes an apple pie for every house.
S("pie", at(50), "street", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("presentPlate")])], cam([0, 3.4, -5.5], [1.0, 4.2, 9.5], push=0.04),
  vfx=[props(*PIE, *PIES)], crowds=TOWN(6, walk=0.2))
# 59 Did you say crunch today?
S("you", at(59), "street", [A("ash", -1.2, -6, 8, "smug", clips=[("handUpQuick", 60)])], MCAM(0.05), vfx=[props(*APPLE(1.5, 0, -2.2, -10, 1.5))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/crunch_apples.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
