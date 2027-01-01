"""Writes story.json for 'Moo Cows'. usage: python3 projects/moo_cows/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
def COW(x, z, f, s=1.0, d=1):
    """a small black-and-white cow seen from the side, head toward +x (d=1) or -x (d=-1)"""
    k = dict(appear=f); W_, B_ = "#f6f4ee", "#1e1e22"
    out = [dict(shape="box", pos=[x, 1.0 * s, z], size=[1.6 * s, 0.9 * s, 0.8 * s], color=W_, **k),
           *[dict(shape="cyl", pos=[x + lx * s, 0.3 * s, z + lz * s], size=[0.13 * s, 0.6 * s, 0.13 * s], color=W_, **k) for lx in (-0.6, 0.6) for lz in (-0.28, 0.28)],
           *[dict(shape="box", pos=[x + sx * s, sy * s, z + 0.41 * s], size=[sw * s, sh * s, 0.02], color=B_, **k) for sx, sy, sw, sh in ((-0.35, 1.1, 0.45, 0.4), (0.3, 0.85, 0.35, 0.3))],
           dict(shape="box", pos=[x + d * 1.0 * s, 1.45 * s, z], size=[0.6 * s, 0.6 * s, 0.56 * s], color=W_, **k),
           dict(shape="box", pos=[x + d * 1.33 * s, 1.32 * s, z], size=[0.1 * s, 0.32 * s, 0.46 * s], color="#f4a0b0", **k),
           *[dict(shape="ball", pos=[x + d * 1.18 * s, 1.58 * s, z + dz * s], size=[0.1 * s] * 3, color=B_, **k) for dz in (-0.2, 0.2)],
           *[dict(shape="box", pos=[x + d * 0.9 * s, 1.85 * s, z + dz * s], size=[0.08 * s, 0.22 * s, 0.08 * s], color="#e8d8a0", **k) for dz in (-0.2, 0.2)],
           dict(shape="cyl", pos=[x - d * 0.88 * s, 0.85 * s, z], size=[0.04 * s, 0.6 * s, 0.04 * s], color=W_, rotZ=-d * 20, **k)]
    return out
def HERD(seed, f0, f1, n, x=(-12, 12), z=(-40, -2), avoid=None):
    r = random.Random(seed); out = []
    while n > 0:
        px, pz = r.uniform(*x), r.uniform(*z)
        if avoid and abs(px - avoid[0]) < 2.4 and abs(pz - avoid[1]) < 1.8: continue
        out += COW(px, pz, r.randint(f0, f1), r.uniform(0.9, 1.4), r.choice((1, -1))); n -= 1
    return out
BOOK = [dict(shape="box", pos=[0, 3.3, -4.5], size=[1.4, 1.0, 0.12], color="#3a8a3a"), dict(shape="box", pos=[0, 3.3, -4.43], size=[1.2, 0.85, 0.04], color="#fff6e0")]
ROOF = [dict(shape="box", pos=[0, 1.2, -4.2], size=[9, 0.5, 5], color="#a8402a", rotX=28), dict(shape="box", pos=[2.6, 2.6, -6.5], size=[1.0, 2.4, 1.0], color="#8a5a4a")]
MILK = [dict(shape="box", pos=[0, 3.75, -4.5], size=[0.6, 1.0, 0.6], color="#f6f6f6"), dict(shape="box", pos=[0, 3.8, -4.19], size=[0.5, 0.4, 0.02], color="#3fa0ff"),
        dict(shape="box", pos=[0, 4.35, -4.5], size=[0.42, 0.25, 0.42], color="#f6f6f6", rotX=45)]
MANUAL_SFX.update({0: [SND(fd(0, 11), "pop_c", -3)], 16: [SND(fd(16, 20), "pop_c", -3)],
                   23: [SND(fd(23, 28) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   35: [SND(fd(35, 37), "riser", -3)], 42: [SND(fd(42, 44) + 4 * i, "pop_soft", -6 - i * 0.2) for i in range(10)],
                   48: [SND(fd(48, 50), "pop_soft", -6)]})
MCAM = lambda push=0.05: cam([0.8, 3.0, -5.5], [1.4, 3.8, 10.0], push=push)

# 0 HOOK: a tiny cow pops up next to Ash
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
  vfx=[props(*HERD(4, fd(42, 43), fd(42, 47), 90, avoid=(0, -6)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 48 Now Grandpa brings everyone fresh milk every morning.
S("milk", at(48), "street", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("presentPlate")])], cam([0, 3.8, -5.5], [1.0, 4.2, 9.0], push=0.04),
  vfx=[props(*MILK, *COW(-3.0, -5.0, -10, 1.1, 1), *COW(3.2, -5.4, -10, 1.1, -1))], crowds=TOWN(6, walk=0.2))
# 56 Did you say moo today?
S("you", at(56), "street", [A("ash", -1.0, -6, 8, "smug", clips=[("handUpQuick", 57)])], MCAM(0.05), vfx=[props(*COW(2.0, -4.6, -10, 1.0, -1))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/moo_cows.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
