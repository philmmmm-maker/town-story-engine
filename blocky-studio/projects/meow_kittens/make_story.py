"""Writes story.json for 'Meow Kittens'. usage: python3 projects/meow_kittens/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
FUR = ["#f0a040", "#8a8a92", "#f6f2ea", "#2a2a30", "#c8884a"]
def KIT(x, z, f, s=1.0, d=1, c=None, y=0.0):
    """a small kitten seen from the side, head toward +x (d=1) or -x (d=-1); c = fur colour"""
    k = dict(appear=f); C = c or FUR[0]
    return [dict(shape="box", pos=[x, y + 0.55 * s, z], size=[0.9 * s, 0.5 * s, 0.5 * s], color=C, **k),
            *[dict(shape="cyl", pos=[x + lx * s, y + 0.17 * s, z + lz * s], size=[0.08 * s, 0.34 * s, 0.08 * s], color=C, **k) for lx in (-0.32, 0.32) for lz in (-0.16, 0.16)],
            dict(shape="box", pos=[x + d * 0.55 * s, y + 0.95 * s, z], size=[0.55 * s, 0.5 * s, 0.5 * s], color=C, **k),
            *[dict(shape="box", pos=[x + d * 0.55 * s, y + 1.25 * s, z + dz * s], size=[0.15 * s, 0.15 * s, 0.1 * s], color=C, rotZ=45, **k) for dz in (-0.15, 0.15)],
            *[dict(shape="ball", pos=[x + d * 0.83 * s, y + 1.0 * s, z + dz * s], size=[0.07 * s] * 3, color="#2a8a3a" if C != "#2a2a30" else "#e8d040", **k) for dz in (-0.12, 0.12)],
            dict(shape="ball", pos=[x + d * 0.84 * s, y + 0.88 * s, z], size=[0.06 * s] * 3, color="#f4a0b0", **k),
            dict(shape="cyl", pos=[x - d * 0.55 * s, y + 0.85 * s, z], size=[0.05 * s, 0.6 * s, 0.05 * s], color=C, rotZ=d * 25, **k)]
def CLOWDER(seed, f0, f1, n, x=(-12, 12), z=(-40, -2), avoid=None):
    r = random.Random(seed); out = []
    while n > 0:
        px, pz = r.uniform(*x), r.uniform(*z)
        if avoid and abs(px - avoid[0]) < 2.4 and abs(pz - avoid[1]) < 1.8: continue
        out += KIT(px, pz, r.randint(f0, f1), r.uniform(1.0, 1.6), r.choice((1, -1)), r.choice(FUR)); n -= 1
    return out
YARN = [dict(shape="ball", pos=[0, 3.4, -4.5], size=[0.5, 0.5, 0.5], color="#d83a5a"), dict(shape="cyl", pos=[0.2, 3.4, -4.2], size=[0.03, 1.2, 0.03], color="#d83a5a", rotZ=70),
        dict(shape="box", pos=[0, 3.4, -4.25], size=[0.55, 0.05, 0.05], color="#f07a90", rotZ=30), dict(shape="box", pos=[0, 3.4, -4.25], size=[0.55, 0.05, 0.05], color="#f07a90", rotZ=-30)]
PILE = [dict(it) for i, c in enumerate(FUR) for it in KIT(-1.1 + 0.75 * (i % 3), -4.2 + 0.1 * i, -10, 0.8, 1 if i % 2 else -1, c, 2.9 + 0.4 * (i // 3))]
ZZZ = [dict(shape="box", pos=[1.8 + 0.8 * i, 6.2 + 0.9 * i, -6], size=[0.7 - 0.1 * i] * 2 + [0.12], color="#9fc3ff") for i in range(3)]
MANUAL_SFX.update({0: [SND(fd(0, 7), "pop_c", -3)], 8: [SND(fd(8, 10), "pop_c", -3)], 16: [SND(fd(16, 21), "pop_c", -3)],
                   23: [SND(fd(23, 28) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   34: [SND(fd(34, 36), "riser", -3)], 40: [SND(fd(40, 41) + 4 * i, "pop_soft", -6 - i * 0.2) for i in range(10)],
                   46: [SND(fd(46, 48), "pop_soft", -6)]})
MCAM = lambda push=0.05: cam([0.8, 3.0, -5.5], [1.4, 3.8, 10.0], push=push)

# 0 HOOK: a tiny kitten pops up next to Ash
S("hook", at(0), "street", [A("ash", -1.0, -6, 10, "hollowShock")], MCAM(0.06), vfx=[props(*KIT(2.2, -3.2, fd(0, 7), 1.9, -1))], crowds=TOWN(2, walk=0.2))
# 8 a tiny kitten pops up next to you (closer)
S("kit", at(8), "street", [A("ash", -1.0, -6, 25, "bigHappy", talk=False)], cam([1.0, 2.6, -5.2], [2.6, 3.2, 3.5], push=0.04), vfx=[props(*KIT(2.0, -4.6, fd(8, 10), 1.4, -1))], crowds=TOWN(2, walk=0.2))
# 16 My brother said it once. One kitten.
S("bro", at(16), "street", [A("bro", -1.0, -6, 10, "bigHappy")], MCAM(), vfx=[props(*KIT(2.2, -3.2, fd(16, 21), 1.9, -1, FUR[1]))])
# 23 Mom played with yarn and said it nine times. Nine kittens.
S("mom", at(23), "kitchen", [A("mom", 0, -7, 0, "laugh", clips=[HELD("presentPlate")])], cam([0, 3.4, -6], [1.2, 5.0, 11.5], push=0.04),
  vfx=[props(*[dict(it, pos=[it["pos"][0], it["pos"][1], it["pos"][2] - 1.0]) for it in YARN],
             *[p for i in range(9) for p in KIT(-4.4 + 1.1 * i, -4.2 + 1.0 * (i % 2), fd(23, 28) + 4 * i, 0.9, 1 if i < 4 else -1, FUR[i % 5])])])
# 32 Nine kittens. (wide)
S("nine", at(32), "kitchen", [A("mom", 0, -7, 0, "bigHappy", clips=[HELD("presentPlate")], talk=False)], cam([0, 2.4, -5], [-2.0, 6.0, 14.0], push=0.04),
  vfx=[props(*[dict(it, pos=[it["pos"][0], it["pos"][1], it["pos"][2] - 1.0]) for it in YARN], *[p for i in range(9) for p in KIT(-4.4 + 1.1 * i, -4.2 + 1.0 * (i % 2), -10, 0.9, 1 if i < 4 else -1, FUR[i % 5])])])
# 34 Then Grandpa sneezed it super loud,
S("sneeze", at(34), "street", [A("grandpa", -0.6, -6.5, 10, "eyesClosedTalk", faces=[(37, "scream")], clips=[("reachForward", 37)])],
  cam([0, 3.6, -6], [1.4, 4.2, 9.0], push=0.07, shake=IMPACT(fd(34, 37))))
# 40 and kittens filled the whole town.
S("fill", at(40), "plaza", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("armsUp")], talk=False)], cam([0, 3.0, -12], [1.5, 6.5, 9.0], push=0.06, fov=58),
  vfx=[props(*CLOWDER(4, fd(40, 41), fd(40, 45), 90, avoid=(0, -6)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 46 Now Grandpa naps with a pile of kittens every afternoon.
S("nap", at(46), "street", [A("grandpa", 0, -6, 0, "eyesClosedTalk", clips=[HELD("presentPlate")])], cam([0, 3.8, -5.5], [1.0, 4.2, 9.0], push=0.04),
  vfx=[props(*PILE, *ZZZ, *KIT(-2.6, -5.0, -10, 1.3, 1, FUR[3]), *KIT(2.8, -5.4, -10, 1.3, -1, FUR[2]))], crowds=TOWN(6, walk=0.2))
# 56 Did you say meow today?
S("you", at(56), "street", [A("ash", -1.0, -6, 8, "smug", clips=[("handUpQuick", 57)])], MCAM(0.05), vfx=[props(*KIT(2.2, -3.2, -10, 1.9, -1))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/meow_kittens.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
