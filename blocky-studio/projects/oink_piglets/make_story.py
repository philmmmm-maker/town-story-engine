"""Writes story.json for 'Oink Piglets'. usage: python3 projects/oink_piglets/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
PINKS = ["#f6a8b8", "#f4b8c4", "#eea0b0", "#f8c0cc"]
def PIG(x, z, f, s=1.0, d=1, c=0, y=0.0):
    """a small pink piglet seen from the side, snout toward +x (d=1) or -x (d=-1)"""
    k = dict(appear=f); C = PINKS[c % len(PINKS)]
    return [dict(shape="box", pos=[x, y + 0.6 * s, z], size=[1.0 * s, 0.65 * s, 0.65 * s], color=C, **k),
            *[dict(shape="box", pos=[x + lx * s, y + 0.15 * s, z + lz * s], size=[0.16 * s, 0.3 * s, 0.16 * s], color=C, **k) for lx in (-0.32, 0.32) for lz in (-0.2, 0.2)],
            dict(shape="box", pos=[x + d * 0.6 * s, y + 0.8 * s, z], size=[0.5 * s, 0.5 * s, 0.55 * s], color=C, **k),
            dict(shape="box", pos=[x + d * 0.9 * s, y + 0.72 * s, z], size=[0.14 * s, 0.24 * s, 0.32 * s], color="#e07890", **k),
            *[dict(shape="ball", pos=[x + d * 0.98 * s, y + 0.72 * s, z + dz * s], size=[0.05 * s] * 3, color="#8a3a4a", **k) for dz in (-0.07, 0.07)],
            *[dict(shape="ball", pos=[x + d * 0.75 * s, y + 0.92 * s, z + dz * s], size=[0.08 * s] * 3, color="#151315", **k) for dz in (-0.2, 0.2)],
            *[dict(shape="box", pos=[x + d * 0.5 * s, y + 1.1 * s, z + dz * s], size=[0.16 * s, 0.16 * s, 0.06 * s], color="#e07890", rotZ=45, **k) for dz in (-0.18, 0.18)],
            dict(shape="cyl", pos=[x - d * 0.55 * s, y + 0.75 * s, z], size=[0.04 * s, 0.25 * s, 0.04 * s], color="#e07890", rotZ=d * 50, **k)]
def DROVE(seed, f0, f1, n, x=(-12, 12), z=(-40, -2), avoid=None):
    r = random.Random(seed); out = []
    while n > 0:
        px, pz = r.uniform(*x), r.uniform(*z)
        if avoid and abs(px - avoid[0]) < 3.0 and pz > avoid[1] - 2.5: continue
        out += PIG(px, pz, r.randint(f0, f1), r.uniform(1.0, 1.6), r.choice((1, -1)), r.randint(0, 3)); n -= 1
    return out
PUDDLE = [dict(shape="cyl", pos=[0, 0.03, -6.4], size=[2.6, 0.04, 2.6], color="#5a8ad0", opacity=0.85), dict(shape="cyl", pos=[0.3, 0.05, -6.2], size=[1.6, 0.03, 1.6], color="#8ab8f0", opacity=0.7)]
SPLASH = lambda f: [dict(shape="ball", pos=[r * math.cos(a), 0.3, -6.4 + r * math.sin(a)], size=[0.22] * 3, color="#8ab8f0", opacity=0.8, appear=f, start=f, vel=[2 * math.cos(a), 4, 2 * math.sin(a)], floor=0.1)
                    for a, r in [(i * 0.9, 1.6) for i in range(7)]]
TUB = [dict(shape="box", pos=[2.4, 0.8, -5.2], size=[3.6, 1.4, 1.8], color="#f6f4ee"), dict(shape="box", pos=[2.4, 1.52, -5.2], size=[3.4, 0.05, 1.6], color="#9fd0ff"),
       *[dict(shape="cyl", pos=[2.4 + dx, 0.08, -5.2 + dz], size=[0.15, 0.2, 0.15], color="#c8a030") for dx in (-1.5, 1.5) for dz in (-0.7, 0.7)],
       *[dict(shape="ball", pos=[2.4 + bx, 1.7, -5.2 + bz], size=[0.45] * 3, color="#ffffff", opacity=0.9) for bx, bz in ((-1.2, 0.3), (-0.6, -0.4), (0.3, 0.5), (1.0, -0.3), (1.4, 0.4), (-0.2, 0.0))]]
MANUAL_SFX.update({0: [SND(fd(0, 7), "pop_c", -3)], 8: [SND(fd(8, 11), "pop_c", -3)], 17: [SND(fd(17, 22), "pop_c", -3)],
                   24: [SND(fd(24, 25), "splash", -4)] + [SND(fd(24, 32) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   36: [SND(fd(36, 38), "riser", -3)], 42: [SND(fd(42, 43) + 4 * i, "pop_soft", -6 - i * 0.2) for i in range(10)],
                   48: [SND(fd(48, 50), "pop_soft", -6)]})
MCAM = lambda push=0.05: cam([0.8, 3.0, -5.5], [1.4, 3.8, 10.0], push=push)

# 0 HOOK: a tiny piglet pops up next to Ash
S("hook", at(0), "street", [A("ash", -1.3, -6, 10, "hollowShock")], MCAM(0.06), vfx=[props(*PIG(1.8, -2.6, fd(0, 7), 1.5, -1))], crowds=TOWN(2, walk=0.2))
# 8 a tiny pink piglet pops up next to you (closer)
S("pig", at(8), "street", [A("ash", -1.3, -6.5, 25, "bigHappy", talk=False)], cam([1.0, 2.2, -5.2], [2.6, 3.0, 3.8], push=0.04), vfx=[props(*PIG(1.6, -4.8, fd(8, 11), 1.3, -1, 1))], crowds=TOWN(2, walk=0.2))
# 17 My brother said it once. One piglet.
S("bro", at(17), "street", [A("bro", -1.3, -6, 10, "bigHappy")], MCAM(), vfx=[props(*PIG(1.8, -2.6, fd(17, 23), 1.5, -1, 2))])
# 24 Mom jumped in a puddle and said it nine times.
S("mom", at(24), "street", [A("mom", 0, -6.4, 0, "laugh", clips=[("armsUp", 25)])], cam([0, 3.0, -6], [1.2, 4.6, 11.5], push=0.04),
  vfx=[props(*PUDDLE, *SPLASH(fd(24, 25)), *[p for i in range(9) for p in PIG(-4.8 + 1.2 * i, -3.6 + 0.9 * (i % 2), fd(24, 32) + 4 * i, 0.75, 1 if i < 4 else -1, i)])], crowds=TOWN(7, walk=0.2))
# 34 Nine piglets. (wide)
S("nine", at(34), "street", [A("mom", 0, -6.4, 0, "bigHappy", talk=False)], cam([0, 2.4, -5], [-2.0, 6.0, 14.0], push=0.04),
  vfx=[props(*PUDDLE, *[p for i in range(9) for p in PIG(-4.8 + 1.2 * i, -3.6 + 0.9 * (i % 2), -10, 0.75, 1 if i < 4 else -1, i)])], crowds=TOWN(7, walk=0.2))
# 36 Then Grandpa snorted it super loud,
S("snort", at(36), "street", [A("grandpa", 0, -6.5, 0, "eyesClosedTalk", faces=[(38, "scream")], clips=[("reachForward", 39)])],
  cam([0, 3.8, -6], [1.4, 4.4, 9.5], push=0.07, shake=IMPACT(fd(36, 38))))
# 42 and piglets filled the whole town.
S("fill", at(42), "plaza", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("armsUp")], talk=False)], cam([0, 3.0, -12], [1.5, 6.5, 9.0], push=0.06, fov=58),
  vfx=[props(*DROVE(4, fd(42, 43), fd(42, 47), 90, avoid=(0, -6)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 48 Now Grandpa gives every piglet a bubble bath on Saturday.
S("bath", at(48), "street", [A("grandpa", -1.6, -6.6, 25, "bigHappy", clips=[HELD("reachForward")])], cam([0.6, 2.8, -5.5], [1.4, 4.2, 10.5], push=0.04),
  vfx=[props(*TUB, *[p for i in range(3) for p in PIG(1.4 + 1.0 * i, -5.1 + 0.2 * (i % 2), -10, 0.7, 1 if i % 2 else -1, i, 1.2)])], crowds=TOWN(6, walk=0.2))
# 54 a bubble bath on Saturday. (closer on the tub)
S("tub", at(54), "street", [A("grandpa", -1.6, -6.6, 25, "laugh", clips=[HELD("reachForward")], talk=False)], cam([2.2, 1.8, -5.2], [3.2, 3.4, 1.8], push=0.03),
  vfx=[props(*TUB, *[p for i in range(3) for p in PIG(1.4 + 1.0 * i, -5.1 + 0.2 * (i % 2), -10, 0.7, 1 if i % 2 else -1, i, 1.2)])], crowds=TOWN(6, walk=0.2))
# 58 Did you say oink today?
S("you", at(58), "street", [A("ash", -1.3, -6, 8, "smug", clips=[("handUpQuick", 59)])], MCAM(0.05), vfx=[props(*PIG(1.8, -2.6, -10, 1.5, -1))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/oink_piglets.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
