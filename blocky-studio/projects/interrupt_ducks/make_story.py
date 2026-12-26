"""Writes story.json for 'Interrupt Ducks'. usage: python3 projects/interrupt_ducks/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
def DUCK(x, y, z, f, s=1.0, yaw=0, mv=None):
    """a blocky rubber duck sitting at height y (its bottom); mv = extra motion fields"""
    k = dict(appear=f, **(mv or {}))
    c, sn = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    fx, fz = sn, c                                     # facing direction
    return [dict(shape="box", pos=[x, y + 0.35 * s, z], size=[0.9 * s, 0.7 * s, 1.2 * s], color="#f8d030", rotY=yaw, **k),
            dict(shape="box", pos=[x + 0.35 * s * fx, y + 0.95 * s, z + 0.35 * s * fz], size=[0.6 * s, 0.6 * s, 0.6 * s], color="#f8d030", rotY=yaw, **k),
            dict(shape="box", pos=[x + 0.72 * s * fx, y + 0.88 * s, z + 0.72 * s * fz], size=[0.3 * s, 0.16 * s, 0.3 * s], color="#f08a1e", rotY=yaw, **k),
            dict(shape="box", pos=[x + 0.5 * s * fx - 0.31 * s * c, y + 1.05 * s, z + 0.5 * s * fz + 0.31 * s * sn], size=[0.08 * s, 0.12 * s, 0.12 * s], color="#111", rotY=yaw, **k),
            dict(shape="box", pos=[x + 0.5 * s * fx + 0.31 * s * c, y + 1.05 * s, z + 0.5 * s * fz - 0.31 * s * sn], size=[0.08 * s, 0.12 * s, 0.12 * s], color="#111", rotY=yaw, **k)]
def RAIN_D(seed, n, f0, f1, x0, x1, z0, z1, s=(0.9, 1.6)):
    r = random.Random(seed); out = []
    for i in range(n):
        ss = r.uniform(*s); y = r.uniform(10, 18)
        out += DUCK(r.uniform(x0, x1), y, r.uniform(z0, z1), r.randint(f0, f1), ss, r.uniform(-60, 60), dict(vel=[0, -9, 0], start=0, floor=0.0))
    return out
def LANDED(seed, n, x0, x1, z0, z1, s=(0.9, 1.5), walk=None, skip_mid=False):
    r = random.Random(seed); out = []
    for i in range(n):
        x, z = r.uniform(x0, x1), r.uniform(z0, z1)
        if skip_mid and abs(x) < 2.2 and z > -9: continue
        mv = None if walk is None else dict(vel=[walk[0] * (1 if x > 0 else -1), 0, walk[1]], start=walk[2])
        out += DUCK(x, 0, z, -10, r.uniform(*s), (90 if x > 0 else -90) if walk else r.uniform(-40, 40), mv)
    return out
PHONE = [dict(shape="box", pos=[1.3, 4.6, -5.6], size=[0.35, 0.7, 0.12], color="#222")]
QK = lambda f, g=-4: SND(f, "pop_b", g)
MANUAL_SFX.update({0: [QK(fd(0, 9))], 12: [QK(fd(12, 19))], 21: [QK(fd(21, 25) + 5 * i, -6) for i in range(3)],
                   27: [SND(fd(27, 30), "riser", -2)], 31: [QK(fd(31, 33) + 4 * i, -4 - i) for i in range(6)], 39: [SND(fd(39, 46), "whoosh_air", -4)]})
SK = "street"

# 0 HOOK: Ash interrupts, a rubber duck pops out
S("hook", at(0), SK, [A("ash", -0.8, -6, 6, "angryTalk", clips=[("handUpQuick", 6)])], cam([0, 4.4, -6], [1.8, 4.8, 6], push=0.1),
  vfx=[props(*DUCK(1.7, 0, -4.4, fd(0, 9), 1.4, -20))], crowds=TOWN(2, walk=0.2))
# 12 My brother interrupted Mom on the phone. One duck.
S("phone", at(12), SK, [A("mom", 1.6, -6, -30, "deadpan", clips=[HELD("handUpQuick")], talk=False), A("bro", -1.8, -6, 30, "angryTalk")], cam([0, 4.4, -6], [1.0, 5.0, 8], push=0.05),
  vfx=[props(*DUCK(-0.2, 0, -3.8, fd(12, 19), 1.3, 0))])
# 21 Mom interrupted Dad's story. Three ducks.
S("story", at(21), SK, [A("mom", 0, -6, 6, "angryTalk", clips=[("handUpQuick", 22)])], cam([0, 4.2, -6], [1.8, 4.8, 7], push=0.05),
  vfx=[props(*DUCK(-2.2, 0, -3.6, fd(21, 25), 1.2, 20), *DUCK(2.4, 0, -3.4, fd(21, 25) + 5, 1.3, -20), *DUCK(0.7, 0, -2.6, fd(21, 25) + 10, 1.1, 0))])
# 27 Then Grandpa interrupted everybody,
S("everybody", at(27), SK, [A("grandpa", 0, -6, 6, "angryTalk", clips=[("handUpQuick", 29)])], cam([0, 5.0, -6], [1.6, 5.4, 6], push=0.06),
  vfx=[props(*DUCK(2.0, 0, -4.6, fd(27, 29), 1.3, -20), *DUCK(-2.2, 0, -4.2, fd(27, 30), 1.4, 20))])
# 31 and it rained ducks all over the street.
S("rain", at(31), SK, [A("grandpa", 0, -6, 6, "hollowShock", talk=False)], cam([0, 4.0, -8], [2, 9, 10], push=0.03),
  vfx=[props(*RAIN_D(1, 60, 0, fd(31, 37), -16, 16, -30, 0))], crowds=TOWN(4, walk=0.0, mood="stunned"))
# 39 So he finally listened.
S("listened", at(39), SK, [A("grandpa", 0, -6, 6, "dotSmile", talk=False)], cam([0, 4.2, -6], [1.6, 5.0, 9], push=0.05),
  vfx=[props(*LANDED(2, 30, -12, 12, -24, -1, skip_mid=True))])
# 43 And the ducks waddled away.
S("waddle", at(43), SK, [A("grandpa", 0, -6, 6, "laugh", clips=[("wave", 45)], talk=False)], cam([0, 4.0, -8], [2, 9, 10], push=0.03),
  vfx=[props(*LANDED(2, 30, -12, 12, -24, -1, walk=(4.0, 0, 0), skip_mid=True))], crowds=TOWN(5, cheer=0.5, walk=0.0))
# 48 Do you interrupt?
S("you", at(48), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 49)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/interrupt_ducks.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
