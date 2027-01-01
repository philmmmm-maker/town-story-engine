"""Writes story.json for 'Neigh Ponies'. usage: python3 projects/neigh_ponies/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
COATS = [("#a0643a", "#3a2418"), ("#f4f0e8", "#e8c060"), ("#2a2628", "#f4f0e8"), ("#e0b070", "#fff6e0"), ("#8a8a92", "#2a2a30")]
def PONY(x, z, f, s=1.0, d=1, c=0):
    """a small pony seen from the side, head toward +x (d=1) or -x (d=-1); c = coat index"""
    k = dict(appear=f); C, M = COATS[c % len(COATS)]
    return [dict(shape="box", pos=[x, 0.95 * s, z], size=[1.3 * s, 0.7 * s, 0.6 * s], color=C, **k),
            *[dict(shape="cyl", pos=[x + lx * s, 0.35 * s, z + lz * s], size=[0.1 * s, 0.7 * s, 0.1 * s], color=C, **k) for lx in (-0.48, 0.48) for lz in (-0.2, 0.2)],
            *[dict(shape="box", pos=[x + lx * s, 0.04 * s, z + lz * s], size=[0.2 * s, 0.1 * s, 0.2 * s], color="#2a2020", **k) for lx in (-0.48, 0.48) for lz in (-0.2, 0.2)],
            dict(shape="box", pos=[x + d * 0.62 * s, 1.45 * s, z], size=[0.35 * s, 0.8 * s, 0.34 * s], color=C, rotZ=-d * 25, **k),
            dict(shape="box", pos=[x + d * 0.95 * s, 1.8 * s, z], size=[0.7 * s, 0.38 * s, 0.36 * s], color=C, **k),
            dict(shape="box", pos=[x + d * 1.28 * s, 1.74 * s, z], size=[0.08 * s, 0.24 * s, 0.3 * s], color="#4a3030", **k),
            *[dict(shape="ball", pos=[x + d * 0.92 * s, 1.9 * s, z + dz * s], size=[0.09 * s] * 3, color="#151315", **k) for dz in (-0.19, 0.19)],
            *[dict(shape="box", pos=[x + d * 0.72 * s, 2.08 * s, z + dz * s], size=[0.1 * s, 0.22 * s, 0.08 * s], color=C, **k) for dz in (-0.12, 0.12)],
            dict(shape="box", pos=[x + d * 0.5 * s, 1.6 * s, z], size=[0.2 * s, 0.9 * s, 0.38 * s], color=M, rotZ=-d * 25, **k),
            dict(shape="box", pos=[x - d * 0.72 * s, 0.8 * s, z], size=[0.16 * s, 0.75 * s, 0.16 * s], color=M, rotZ=d * 20, **k)]
def HERD(seed, f0, f1, n, x=(-12, 12), z=(-40, -2), avoid=None):
    r = random.Random(seed); out = []
    while n > 0:
        px, pz = r.uniform(*x), r.uniform(*z)
        if avoid and abs(px - avoid[0]) < 2.6 and abs(pz - avoid[1]) < 1.8: continue
        out += PONY(px, pz, r.randint(f0, f1), r.uniform(0.9, 1.3), r.choice((1, -1)), r.randint(0, 4)); n -= 1
    return out
MEGA = [dict(shape="cyl", pos=[0.75, 4.35, -6.1], size=[0.6, 1.3, 0.2], color="#e84a2a", rotZ=-90), dict(shape="cyl", pos=[1.42, 4.35, -6.1], size=[0.56, 0.05, 0.56], color="#f6f2ea", rotZ=-90)]
BRUSH = [dict(shape="box", pos=[1.0, 2.95, -3.9], size=[1.1, 0.3, 0.45], color="#8a5a3a"), dict(shape="box", pos=[1.0, 2.7, -3.9], size=[1.0, 0.24, 0.38], color="#f2e6c8")]
MANUAL_SFX.update({0: [SND(fd(0, 7), "pop_c", -3)], 8: [SND(fd(8, 10), "pop_c", -3)], 16: [SND(fd(16, 22), "pop_c", -3)],
                   23: [SND(fd(23, 31) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   35: [SND(fd(35, 37), "riser", -3)], 42: [SND(fd(42, 43) + 4 * i, "pop_soft", -6 - i * 0.2) for i in range(10)],
                   48: [SND(fd(48, 50), "pop_soft", -6)]})
MCAM = lambda push=0.05: cam([0.8, 3.0, -5.5], [1.4, 3.8, 10.0], push=push)

# 0 HOOK: a tiny pony pops up next to Ash
S("hook", at(0), "street", [A("ash", -1.2, -6, 10, "hollowShock")], MCAM(0.06), vfx=[props(*PONY(2.2, -3.8, fd(0, 7), 1.3, -1))], crowds=TOWN(2, walk=0.2))
# 8 a tiny pony trots up next to you (closer)
S("pony", at(8), "street", [A("ash", -1.2, -6, 25, "bigHappy", talk=False)], cam([1.0, 2.6, -5.2], [2.6, 3.2, 3.5], push=0.04), vfx=[props(*PONY(2.0, -4.8, fd(8, 10), 1.1, -1))], crowds=TOWN(2, walk=0.2))
# 16 My brother said it once. One pony.
S("bro", at(16), "street", [A("bro", -1.2, -6, 10, "bigHappy")], MCAM(), vfx=[props(*PONY(2.2, -3.8, fd(16, 22), 1.3, -1, 1))])
# 23 Mom told a horse joke and said it nine times.
S("mom", at(23), "kitchen", [A("mom", 0, -7, 0, "laugh", clips=[("handUpQuick", 25)])], cam([0, 3.4, -6], [1.2, 5.0, 11.5], push=0.04),
  vfx=[props(*[p for i in range(9) for p in PONY(-4.6 + 1.15 * i, -4.0 + 1.0 * (i % 2), fd(23, 31) + 4 * i, 0.62, 1 if i < 4 else -1, i)])])
# 33 Nine ponies. (wide)
S("nine", at(33), "kitchen", [A("mom", 0, -7, 0, "bigHappy", talk=False)], cam([0, 2.4, -5], [-2.0, 6.0, 14.0], push=0.04),
  vfx=[props(*[p for i in range(9) for p in PONY(-4.6 + 1.15 * i, -4.0 + 1.0 * (i % 2), -10, 0.62, 1 if i < 4 else -1, i)])])
# 35 Then Grandpa shouted it through a megaphone,
S("mega", at(35), "street", [A("grandpa", -0.6, -6.5, 10, "smug", faces=[(37, "scream")], clips=[HELD("reachForward")])],
  cam([0.4, 4.0, -6], [1.2, 4.4, 8.5], push=0.05, shake=IMPACT(fd(35, 37))), vfx=[props(*MEGA)])
# 42 and ponies filled the whole town.
S("fill", at(42), "plaza", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("armsUp")], talk=False)], cam([0, 3.0, -12], [1.5, 6.5, 9.0], push=0.06, fov=58),
  vfx=[props(*HERD(4, fd(42, 43), fd(42, 47), 70, avoid=(0, -6)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 48 Now Grandpa brushes every pony's hair every morning.
S("brush", at(48), "street", [A("grandpa", -1.0, -6, 50, "bigHappy", clips=[HELD("reachForward")])], cam([0.4, 3.2, -5.5], [1.2, 4.0, 10.0], push=0.04),
  vfx=[props(*BRUSH, *PONY(1.7, -5.1, -10, 1.8, -1, 3), *PONY(4.2, -7.0, -10, 1.2, -1, 2))], crowds=TOWN(6, walk=0.2))
# 56 Did you say neigh today?
S("you", at(56), "street", [A("ash", -1.2, -6, 8, "smug", clips=[("handUpQuick", 57)])], MCAM(0.05), vfx=[props(*PONY(2.2, -3.8, -10, 1.3, -1))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/neigh_ponies.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
