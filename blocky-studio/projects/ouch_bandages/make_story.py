"""Writes story.json for 'Ouch Bandages'. usage: python3 projects/ouch_bandages/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
FRONT = -5.38          # just in front of an actor standing at z -6 facing the camera
def BAND(x, y, f, rot=20, s=1.0, z=FRONT):
    """a beige sticky bandage with a pad in the middle"""
    k = dict(appear=f)
    return [dict(shape="box", pos=[x, y, z], size=[0.7 * s, 0.24 * s, 0.04], color="#f0c8a0", rotZ=rot, **k),
            dict(shape="box", pos=[x, y, z + 0.02], size=[0.24 * s, 0.18 * s, 0.04], color="#d89a70", rotZ=rot, **k)]
def MUMMY(x0, f0, f1, n=26):
    """white wraps covering a whole actor (front), appearing bottom to top"""
    r = random.Random(4); out = []
    for i in range(n):
        t = i / (n - 1); y = 0.3 + t * 4.7
        w = 1.3 if y > 4.1 else (2.6 if 2.4 < y < 4.1 else 1.5)
        out.append(dict(shape="box", pos=[x0 + r.uniform(-0.08, 0.08), y, FRONT - 0.02], size=[w, 0.3, 1.32], color="#f4f2ea" if i % 2 else "#e6e2d6",
                        rotZ=r.uniform(-9, 9), appear=int(f0 + (f1 - f0) * t)))
    return out
SLIPPER = lambda x, f=-10: [dict(shape="box", pos=[x, 0.12, -5.6], size=[0.62, 0.24, 1.0], color="#ff7aa8", appear=f), dict(shape="ball", pos=[x, 0.3, -5.15], size=[0.36] * 3, color="#ffffff", appear=f)]
MANUAL_SFX.update({0: [SND(fd(0, 9), "pop_c", -3)], 13: [SND(fd(13, 18), "pop_c", -3)],
                   20: [SND(fd(20, 22), "thud", -4)] + [SND(fd(20, 28) + 4 * i, "pop_c", -5 - i * 0.5) for i in range(5)],
                   32: [SND(fd(32, 36) + 9 * i, "thud", -8) for i in range(4)], 41: [SND(fd(41, 44), "whoosh_air", -2)] + [SND(fd(41, 44) + 3 * i, "pop_soft", -8) for i in range(8)],
                   49: [SND(fd(49, 52), "pop_soft", -5)]})
BCAM = lambda push=0.05: cam([0, 3.2, -6], [1.0, 3.8, 6.5], push=push)

# 0 HOOK: a bandage sticks to Ash's arm
S("hook", at(0), "street", [A("ash", 0, -6, 0, "hollowShock")], BCAM(0.06), vfx=[props(*BAND(-1.25, 3.4, fd(0, 9), 25))], crowds=TOWN(2, walk=0.2))
# 13 My brother said it once. One bandage.
S("bro", at(13), "street", [A("bro", 0, -6, 0, "nervous")], BCAM(), vfx=[props(*BAND(0.3, 3.6, fd(13, 18), -20))])
# 20 Mom stepped on a toy and said it five times. Five bandages.
S("mom", at(20), "kitchen", [A("mom", 0, -6, 0, "scream")], BCAM(),
  vfx=[props(dict(shape="box", pos=[1.3, 0.2, -5.0], size=[0.5, 0.4, 0.5], color="#2a7ad6"), dict(shape="box", pos=[1.3, 0.5, -5.0], size=[0.3, 0.2, 0.3], color="#ffd23a"),
             *[p for i, (x, y, r) in enumerate([(-1.25, 3.5, 25), (0.4, 3.9, -15), (1.25, 3.0, -30), (-0.4, 2.8, 10), (0.2, 4.6, 0)]) for p in BAND(x, y, fd(20, 28) + 4 * i, r, 0.9)])])
# 32 Then Grandpa stubbed his toe on every single stair,
S("stairs", at(32), "street", [A("grandpa", 0, -6, 0, "scream", clips=[("armsUp", 34)])], cam([0, 2.6, -6], [1.6, 3.8, 8.0], push=0.05),
  vfx=[props(*[dict(shape="box", pos=[0, 0.25 + 0.5 * i, -7.2 - 0.7 * i], size=[4.0, 0.5, 0.7], color="#9a8a7a") for i in range(6)],
             *[p for i, (x, y, r) in enumerate([(-1.25, 3.4, 25), (0.5, 0.4, -10), (1.25, 3.1, -25), (-0.5, 0.6, 15)]) for p in BAND(x, y, fd(32, 36) + 9 * i, r, 0.9)])], crowds=TOWN(4, walk=0.3))
# 41 and he got wrapped up like a mummy.
S("mummy", at(41), "street", [A("grandpa", 0, -6, 0, "hollowShock", talk=False)], cam([0, 2.8, -6], [1.4, 3.6, 9.5], push=0.06),
  vfx=[props(*MUMMY(0, fd(41, 43), fd(41, 48)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 49 Now he wears slippers everywhere.
S("slippers", at(49), "street", [A("grandpa", 0, -6, 0, "dotSmile", talk=False)], cam([0, 2.4, -6], [1.2, 2.2, 3.5], push=0.03),
  vfx=[props(*SLIPPER(-0.45), *SLIPPER(0.45))], crowds=TOWN(6, walk=0.2))
# 54 Did you say ouch today?
S("you", at(54), "street", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 55)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/ouch_bandages.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
