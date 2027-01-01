"""Writes story.json for 'Oink Piglets'. usage: python3 projects/oink_piglets/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
def COW(x, z, f, s=1.0, d=1):
    """a small pink piglet seen from the side, head toward +x (d=1) or -x (d=-1)"""
    k = dict(appear=f); P_, D_ = "#f6a8b8", "#e07890"
    return [dict(shape="box", pos=[x, 0.75 * s, z], size=[1.3 * s, 0.8 * s, 0.8 * s], color=P_, **k),
            *[dict(shape="box", pos=[x + lx * s, 0.2 * s, z + lz * s], size=[0.2 * s, 0.4 * s, 0.2 * s], color=D_, **k) for lx in (-0.4, 0.4) for lz in (-0.25, 0.25)],
            dict(shape="box", pos=[x + d * 0.85 * s, 0.95 * s, z], size=[0.6 * s, 0.6 * s, 0.6 * s], color=P_, **k),
            dict(shape="box", pos=[x + d * 1.2 * s, 0.88 * s, z], size=[0.14 * s, 0.3 * s, 0.36 * s], color=D_, **k),
            *[dict(shape="ball", pos=[x + d * 1.28 * s, 0.88 * s, z + dz * s], size=[0.05 * s] * 3, color="#7a3040", **k) for dz in (-0.08, 0.08)],
            *[dict(shape="ball", pos=[x + d * 1.02 * s, 1.08 * s, z + dz * s], size=[0.07 * s] * 3, color="#1e1e22", **k) for dz in (-0.31, 0.31)],
            *[dict(shape="box", pos=[x + d * 0.75 * s, 1.35 * s, z + dz * s], size=[0.2 * s, 0.22 * s, 0.08 * s], color=D_, rotX=dz * 60, **k) for dz in (-0.2, 0.2)],
            dict(shape="ball", pos=[x - d * 0.72 * s, 0.95 * s, z], size=[0.12 * s] * 3, color=D_, **k)]
def HERD(seed, f0, f1, n, x=(-12, 12), z=(-40, -2), avoid=None):
    r = random.Random(seed); out = []
    while n > 0:
        px, pz = r.uniform(*x), r.uniform(*z)
        if avoid and abs(px - avoid[0]) < 2.4 and abs(pz - avoid[1]) < 1.8: continue
        out += COW(px, pz, r.randint(f0, f1), r.uniform(0.9, 1.4), r.choice((1, -1))); n -= 1
    return out
BOOK = [dict(shape="box", pos=[0, 3.3, -4.5], size=[1.4, 1.0, 0.12], color="#3a8a3a"), dict(shape="box", pos=[0, 3.3, -4.43], size=[1.2, 0.85, 0.04], color="#fff6e0")]
ROOF = [dict(shape="box", pos=[0, 1.2, -4.2], size=[9, 0.5, 5], color="#a8402a", rotX=28), dict(shape="box", pos=[2.6, 2.6, -6.5], size=[1.0, 2.4, 1.0], color="#8a5a4a")]
MILK = [dict(shape="cyl", pos=[0, 1.0, -3.4], size=[2.2, 2.0, 1.9], color="#e8eef4"), dict(shape="cyl", pos=[0, 2.02, -3.4], size=[2.05, 0.06], color="#8ec8ee"),
        *[dict(shape="ball", pos=[math.cos(a) * 1.6, 2.1 + 0.2 * (j % 2), -3.4 + math.sin(a) * 1.3], size=[0.45 + 0.1 * (j % 3)] * 3, color="#ffffff") for j, a in enumerate([3.0 + k * 0.42 for k in range(9)])],
        *[dict(shape="ball", pos=[x, 2.9 + 0.35 * j, z], size=[0.25 - 0.05 * j] * 3, color="#ffffff") for x, z in ((-1.9, -2.6), (1.7, -2.4)) for j in range(3)]]
BATHPIGS = [p for x in (-0.8, 0.8) for p in COW(x, -3.2, -10, 0.85, -1 if x < 0 else 1) if p["pos"][1] > 0.55]
BATHPIGS = [dict(p, pos=[p["pos"][0], p["pos"][1] + 1.6, p["pos"][2]]) for p in BATHPIGS]
MANUAL_SFX.update({0: [SND(fd(0, 11), "pop_c", -3)], 16: [SND(fd(16, 20), "pop_c", -3)],
                   23: [SND(fd(23, 28) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   35: [SND(fd(35, 37), "riser", -3)], 42: [SND(fd(42, 44) + 4 * i, "pop_soft", -6 - i * 0.2) for i in range(10)],
                   48: [SND(fd(48, 50), "pop_soft", -6)]})
MCAM = lambda push=0.05: cam([0.8, 3.0, -5.5], [1.4, 3.8, 10.0], push=push)

# 0 HOOK: a tiny piglet pops up next to Ash
S("hook", at(0), "street", [A("ash", -1.0, -6, 10, "hollowShock")], MCAM(0.06), vfx=[props(*COW(2.0, -4.6, fd(0, 11), 1.0, -1))], crowds=TOWN(2, walk=0.2))
# 16 My brother said it once. One cow.
S("bro", at(16), "street", [A("bro", -1.0, -6, 10, "bigHappy")], MCAM(), vfx=[props(*COW(2.0, -4.6, fd(16, 20), 1.0, -1))])
# 23 Mom read a farm book and said it nine times. Nine cows.
S("mom", at(23), "kitchen", [A("mom", 0, -7, 0, "laugh", clips=[HELD("presentPlate")])], cam([0, 3.4, -6], [1.2, 5.0, 11.5], push=0.04),
  vfx=[props(*[dict(it, pos=[it["pos"][0], it["pos"][1], it["pos"][2] - 1.0]) for it in BOOK],
             *[p for i in range(9) for p in COW(-4.4 + 1.1 * i, -4.2 + 1.0 * (i % 2), fd(23, 28) + 4 * i, 0.6, 1 if i < 4 else -1)])])
# 35 Then Grandpa yelled it from the rooftop,
S("roof", at(35), "street", [A("grandpa", -0.6, -6.5, 10, "scream", clips=[HELD("armsUp")])], cam([0, 4.6, -6], [1.4, 1.6, 9.0], push=0.07, shake=RUMBLE(fd(35, 37), 30)), vfx=[props(*ROOF)])
# 42 and cows filled the whole town.
S("herd", at(42), "plaza", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("armsUp")], talk=False)], cam([0, 3.0, -12], [1.5, 6.5, 9.0], push=0.06, fov=58),
  vfx=[props(*HERD(4, fd(42, 43), fd(42, 47), 110, avoid=(0, -6)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 48 Now Grandpa gives every piglet a bubble bath.
S("milk", at(48), "street", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("armsUp")])], cam([0, 3.2, -5], [1.0, 4.4, 10.0], push=0.04),
  vfx=[props(*MILK, *BATHPIGS, *COW(-3.6, -1.6, -10, 1.0, 1), *COW(3.8, -1.8, -10, 1.0, -1))], crowds=TOWN(6, walk=0.2))
# 56 Did you say oink today?
S("you", at(56), "street", [A("ash", -1.0, -6, 8, "smug", clips=[("handUpQuick", 57)])], MCAM(0.05), vfx=[props(*COW(2.0, -4.6, -10, 1.0, -1))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/oink_piglets.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
