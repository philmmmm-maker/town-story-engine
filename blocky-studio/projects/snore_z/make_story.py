"""Writes story.json for 'Snore Zs'. usage: python3 projects/snore_z/make_story.py (from the studio folder)"""
import os, math, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
COLS = ["#bfe8ff", "#d8c8ff", "#fff6c8", "#c8ffe0"]
def Z(x, y, z, f, col="#bfe8ff", s=1.0, vy=1.2, vx=0.6):
    """a letter Z: top bar, bottom bar and a slanted middle, floating up together"""
    k = dict(color=col, glow=0.5, vel=[vx, vy, 0], start=f, appear=f)
    return [dict(shape="box", pos=[x, y + 0.45 * s, z], size=[1.0 * s, 0.22 * s, 0.15 * s], **k), dict(shape="box", pos=[x, y - 0.45 * s, z], size=[1.0 * s, 0.22 * s, 0.15 * s], **k),
            dict(shape="box", pos=[x, y, z], size=[0.22 * s, 1.2 * s, 0.15 * s], rotZ=-40, **k)]
def SNORE(x, z, f0, n=4, gap=10, s=1.0, seed=0, y=4.8, vy=1.2):
    r = random.Random(seed); out = []
    for i in range(n): out += Z(x + 0.9 + 0.5 * s, y + 0.3 * s, z + 0.7, f0 + i * gap, r.choice(COLS), s * (0.8 + 0.15 * i), vy, 0.9 + 0.3 * s)
    return out
def SKYZ(seed, n, f0, f1, x0=-16, x1=16, y0=6, y1=20, z0=-40, z1=-14, s=1.2):
    r = random.Random(seed); out = []
    for i in range(n): out += Z(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(z0, z1), r.randint(f0, f1), r.choice(COLS), s * r.uniform(0.7, 1.4), r.uniform(0.6, 1.4), r.uniform(-0.4, 0.4))
    return out
def LAMP(x, z, hit=None):
    k = {} if hit is None else dict(vel=[7, 2, -1], spin=[0, 0, -300], start=hit)
    return [dict(shape="cyl", pos=[x, 4.0, z], size=[0.3, 8.0, 0.3], color="#2a2a34", **k), dict(shape="box", pos=[x, 8.3, z], size=[0.9, 0.7, 0.9], color="#ffe08a", glow=1.8, **k)]
SNO = lambda f, g=-4: [SND(f, "whoosh_air", g)]
HIT = fd(25, 31) + 2
MANUAL_SFX.update({0: SNO(6, 0) + SNO(24), 13: SNO(fd(13, 16), -10), 19: SNO(fd(19, 21), -6), 23: SNO(4, -2), 25: SNO(0, 2) + [SND(HIT, "thud", 2), SND(HIT + 3, "pop_c", -2)],
                   36: [SND(0, "whoosh_air", -6)], 42: [SND(0, "riser", -6)], 49: [SND(fd(49, 51), "pop_b", -4)]})

SK = "night"
# 0 In this town, when you snore, big Z's float out of your nose.  HOOK: Ash asleep standing, Z's pour out
S("hook", at(0), SK, [A("ash", 0, -6, 6, "eyesClosedTalk", talk=False)], cam([0, 5.6, -6], [1.6, 4.8, 10], push=0.1, rise=2.5), vfx=[props(*SNORE(0, -6, 4, n=6, gap=10, s=1.0, seed=1, vy=1.6))], crowds=TOWN(2, walk=0.2))
# 13 My brother snores tiny little Z's.
S("tiny", at(13), SK, [A("bro", 0, -6, 6, "eyesClosedTalk", talk=False)], cam([0, 5.0, -6], [0.9, 4.8, 7], push=0.05), vfx=[props(*SNORE(0, -6, fd(13, 15), n=5, gap=7, s=0.3, seed=2, y=4.6, vy=0.8))])
# 19 Mom snores medium Z's.
S("medium", at(19), SK, [A("mom", 0, -6, 6, "eyesClosedTalk", talk=False)], cam([0, 5.4, -6], [-1.0, 4.8, 9], push=0.05), vfx=[props(*SNORE(0, -6, 2, n=4, gap=10, s=0.7, seed=3, vy=1.2))])
# 23 But Grandpa?
S("grandpa", at(23), SK, [A("grandpa", 0, -6, 6, "eyesClosedTalk", talk=False)], cam([0, 5.0, -6], [0.6, 4.8, 6.5], push=0.08))
# 25 His Z's are so big, they knock over the lamp post.
S("lamp", at(25), SK, [A("grandpa", -2.5, -6, 20, "eyesClosedTalk", talk=False)], cam([0, 7, -7], [1, 5.5, 16], push=0.03, shake=IMPACT(HIT)),
  vfx=[props(*Z(-1.4, 6.0, -5.6, 0, "#bfe8ff", 2.6, 0.5, (4.0 - -1.4) / ((HIT) / 30)), *LAMP(4.0, -5.6, HIT), *Z(-1.6, 6.4, -5.8, HIT + 8, "#d8c8ff", 2.2, 1.0, 1.2))])
# 36 Then the whole street fell asleep.
S("street", at(36), SK, [], wide(0, -18, side=5, dist=20, h=12, ty=6, push=0.04), vfx=[props(*SKYZ(4, 16, 0, 30, y0=6, y1=10, z0=-34, z1=-12, s=0.9))], crowds=TOWN(5, walk=0.0, mood="calm", z0=-40, z1=-16))
# 42 The night sky filled up with Z's.
S("sky", at(42), SK, [], cam([0, 12, -30], [2, 3, 6], push=0.02, fov=60, rise=4), vfx=[props(*SKYZ(5, 40, -30, 20, y0=4, y1=22, z0=-40, z1=-16, s=1.6))], crowds=TOWN(6, walk=0.0, mood="calm", z0=-40, z1=-10))
# 49 Do you snore?
S("you", at(49), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 50)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), vfx=[props(*SKYZ(6, 8, -40, 10, y0=9, y1=15, z0=-30, z1=-20, s=1.0))], crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/snore_z.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
