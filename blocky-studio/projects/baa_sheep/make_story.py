"""Writes story.json for 'Baa Sheep'. usage: python3 projects/baa_sheep/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
def SHEEP(x, z, f, s=1.3, y=0.0, d=1, k2=None):
    """a small fluffy sheep seen from the side, black face toward +x (d=1) or -x (d=-1)"""
    k = dict(appear=f, **(k2 or {}))
    wool = [dict(shape="ball", pos=[x + dx * s, y + (0.75 + dy) * s, z + dz * s], size=[0.55 * s] * 3, color="#fbfbf6", **k)
            for dx, dy, dz in ((-0.3, 0, 0.15), (0.05, 0.08, -0.15), (0.3, 0, 0.1), (-0.1, 0.18, 0.05), (0.2, 0.15, -0.05), (-0.35, 0.05, -0.15))]
    return wool + [dict(shape="box", pos=[x + d * 0.62 * s, y + 0.85 * s, z], size=[0.35 * s, 0.42 * s, 0.34 * s], color="#2a2a2e", **k),
            *[dict(shape="box", pos=[x + d * 0.6 * s, y + 1.0 * s, z + dz * s], size=[0.1 * s, 0.08 * s, 0.22 * s], color="#2a2a2e", **k) for dz in (-0.25, 0.25)],
            *[dict(shape="ball", pos=[x + d * 0.8 * s, y + 0.92 * s, z + dz * s], size=[0.07 * s] * 3, color="#ffffff", **k) for dz in (-0.1, 0.1)],
            *[dict(shape="box", pos=[x + lx * s, y + 0.25 * s, z + lz * s], size=[0.12 * s, 0.5 * s, 0.12 * s], color="#2a2a2e", **k) for lx in (-0.3, 0.3) for lz in (-0.15, 0.15)]]
def FLOCK(seed, f0, f1, n, x=(-12, 12), z=(-40, -2), avoid=None):
    r = random.Random(seed); out = []
    while n > 0:
        px, pz = r.uniform(*x), r.uniform(*z)
        if avoid and abs(px - avoid[0]) < 1.8 and abs(pz - avoid[1]) < 1.6: continue
        out += SHEEP(px, pz, r.randint(f0, f1), r.uniform(1.0, 1.6), d=r.choice((1, -1))); n -= 1
    return out
KNIT = [dict(shape="cyl", pos=[x, 3.6, -4.6], size=[0.04, 1.0, 0.04], color="#d8b070", rotZ=rz) for x, rz in ((-0.2, 35), (0.2, -35))] + \
       [dict(shape="box", pos=[0, 3.0, -4.55], size=[0.55, 0.7, 0.12], color="#e84a6a"), dict(shape="ball", pos=[0.55, 2.55, -4.5], size=[0.45] * 3, color="#e84a6a")]
RIVER = [dict(shape="box", pos=[0, 0.04, -14], size=[60, 0.08, 7], color="#4aa8e0", glow=0.2), dict(shape="box", pos=[0, 0.03, -9], size=[60, 0.06, 3], color="#6cbf4a")]
FENCE = [dict(shape="box", pos=[0, 0.5, -5], size=[0.18, 1.0, 0.18], color="#c89a62"), dict(shape="box", pos=[0, 1.0, -5], size=[0.14, 1.0, 0.14], color="#c89a62"),
         dict(shape="box", pos=[0, 0.75, -5], size=[0.1, 0.12, 2.6], color="#c89a62"), dict(shape="box", pos=[0, 0.35, -5], size=[0.1, 0.12, 2.6], color="#c89a62")]
def JUMPERS(f0):
    """sheep leaping over the fence one after another: each flies in a ballistic arc from left to right"""
    out = []
    for i in range(4):
        st = f0 + 14 * i
        out += SHEEP(-3.0, -5.0, st, 1.1, 0.0, 1, dict(start=st, vel=[4.5, 2.6, 0], floor=0.0))
    return out
MANUAL_SFX.update({0: [SND(fd(0, 11), "pop_c", -3)], 15: [SND(fd(15, 19), "pop_c", -3)],
                   22: [SND(fd(22, 27) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   33: [SND(fd(33, 35), "pop_c", -4)], 40: [SND(fd(40, 42) + 4 * i, "pop_soft", -6 - i * 0.2) for i in range(10)],
                   46: [SND(fd(46, 48) + 14 * i, "pop_soft", -7) for i in range(4)]})
MCAM = lambda push=0.05: cam([0.6, 3.0, -5.5], [1.4, 3.8, 9.5], push=push)

# 0 HOOK: a tiny sheep bounces up next to Ash
S("hook", at(0), "street", [A("ash", -1.0, -6, 10, "hollowShock")], MCAM(0.06), vfx=[props(*SHEEP(2.0, -4.6, fd(0, 11), 1.3, d=-1))], crowds=TOWN(2, walk=0.2))
# 15 My brother said it once. One sheep.
S("bro", at(15), "street", [A("bro", -1.0, -6, 10, "bigHappy")], MCAM(), vfx=[props(*SHEEP(2.0, -4.6, fd(15, 19), 1.3, d=-1))])
# 22 Mom knitted a scarf and said it nine times. Nine sheep.
S("mom", at(22), "kitchen", [A("mom", 0, -6, 0, "laugh", clips=[HELD("presentPlate")])], cam([0, 3.4, -6], [1.2, 4.8, 10.5], push=0.04),
  vfx=[props(*KNIT, *[p for i in range(9) for p in SHEEP(-4.0 + 1.0 * i, -3.6 + 0.8 * (i % 2), fd(22, 27) + 4 * i, 0.8, d=1 if i < 5 else -1)])])
# 33 Then Grandpa sang it by the river,
S("river", at(33), "river", [A("grandpa", 0, -6, 0, "laugh", clips=[HELD("armsUp")])], cam([0, 3.4, -6], [1.0, 4.6, 9.5], push=0.06),
  vfx=[props(*RIVER, *SHEEP(-2.5, -4.6, fd(33, 36), 1.2, d=1), *SHEEP(2.6, -4.8, fd(33, 37), 1.2, d=-1))])
# 40 and sheep filled the whole town.
S("fill", at(40), "plaza", [A("grandpa", 0, -6, 0, "hollowShock", clips=[HELD("armsUp")], talk=False)], cam([0, 3.0, -12], [1.5, 6.5, 9.0], push=0.06, fov=58),
  vfx=[props(*FLOCK(4, fd(40, 41), fd(40, 45), 110, avoid=(0, -6)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 46 Now Grandpa counts his sheep every single night.
S("count", at(46), "night", [A("grandpa", 2.7, -6.5, -25, "bigHappy", clips=[("pointUp", fd(46, 48))])], cam([0.3, 2.4, -6], [0.3, 3.6, 11.0], push=0.04),
  vfx=[props(*FENCE, *JUMPERS(fd(46, 47)))])
# 54 Did you say baa today?
S("you", at(54), "street", [A("ash", -1.0, -6, 8, "smug", clips=[("handUpQuick", 55)])], MCAM(0.05), vfx=[props(*SHEEP(2.0, -4.6, -10, 1.3, d=-1))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/baa_sheep.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
