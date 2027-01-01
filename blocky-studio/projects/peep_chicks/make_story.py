"""Writes story.json for 'Peep Chicks'. usage: python3 projects/peep_chicks/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
def CHICK(x, z, f, s=1.3, y=0.0, yaw=0):
    """a fluffy yellow baby chick facing +z (turned by yaw degrees), sitting at height y"""
    k = dict(appear=f); c, sn = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    P = lambda dx, dy, dz: [x + (dx * c + dz * sn) * s, y + dy * s, z + (-dx * sn + dz * c) * s]
    return [dict(shape="ball", pos=P(0, 0.4, 0), size=[0.9 * s, 0.8 * s, 0.9 * s], color="#ffd83a", **k),
            dict(shape="ball", pos=P(0, 0.98, 0.12), size=[0.58 * s] * 3, color="#ffe15a", **k),
            dict(shape="box", pos=P(0, 0.92, 0.44), size=[0.16 * s, 0.1 * s, 0.18 * s], color="#ff8a1a", rotY=yaw, **k),
            *[dict(shape="ball", pos=P(dx, 1.06, 0.38), size=[0.09 * s] * 3, color="#1a1a1a", **k) for dx in (-0.13, 0.13)]]
def FLOCK(seed, f0, f1, n, x=(-12, 12), z=(-40, -2), avoid=None):
    r = random.Random(seed); out = []
    while n > 0:
        px, pz = r.uniform(*x), r.uniform(*z)
        if avoid and abs(px - avoid[0]) < 1.5 and abs(pz - avoid[1]) < 1.5: continue
        out += CHICK(px, pz, r.randint(f0, f1), r.uniform(1.0, 1.6), yaw=r.uniform(-50, 50)); n -= 1
    return out
MIC = [dict(shape="cyl", pos=[1.0, 1.8, -4.8], size=[0.08, 3.6, 0.08], color="#2a2a2e"), dict(shape="cyl", pos=[1.0, 0.05, -4.8], size=[0.6, 0.1, 0.6], color="#2a2a2e"),
       dict(shape="cyl", pos=[0.75, 3.9, -4.8], size=[0.12, 0.7, 0.12], color="#3a3a40", rotZ=40), dict(shape="ball", pos=[0.5, 4.2, -4.8], size=[0.38] * 3, color="#9a9aa4")]
MANUAL_SFX.update({0: [SND(fd(0, 12), "pop_c", -3)], 14: [SND(fd(14, 18), "pop_c", -3)],
                   21: [SND(fd(21, 27) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   33: [SND(fd(33, 35), "riser", -3)], 40: [SND(fd(40, 42) + 4 * i, "pop_soft", -6 - i * 0.2) for i in range(10)],
                   46: [SND(fd(46, 48), "pop_soft", -6)]})
CCAM = lambda push=0.05: cam([0.6, 3.2, -5.5], [1.4, 4.0, 9.5], push=push)

# 0 HOOK: a fluffy chick pops out next to Ash
S("hook", at(0), "street", [A("ash", -0.8, -6, 10, "hollowShock")], CCAM(0.06), vfx=[props(*CHICK(1.8, -4.4, fd(0, 12), yaw=-15))], crowds=TOWN(2, walk=0.2))
# 14 My brother said it once. One chick.
S("bro", at(14), "street", [A("bro", -0.8, -6, 10, "bigHappy")], CCAM(), vfx=[props(*CHICK(1.8, -4.4, fd(14, 18), yaw=-15))])
# 21 Mom sang a silly song and said it nine times. Nine chicks.
S("mom", at(21), "kitchen", [A("mom", 0, -7, 0, "laugh", clips=[HELD("armsUp")])], cam([0, 3.6, -6], [1.2, 5.0, 10.5], push=0.04),
  vfx=[props(*[p for i in range(9) for p in CHICK(-4.0 + 1.0 * i, -4.6 + 0.9 * (i % 2), fd(21, 27) + 4 * i, 1.0, yaw=(i - 4) * 6)])])
# 33 Then Grandpa shouted it into a microphone,
S("mic", at(33), "plaza", [A("grandpa", -0.4, -6, 12, "scream", clips=[HELD("armsUp")])], cam([0.2, 3.8, -6], [1.2, 4.2, 9.0], push=0.07, shake=RUMBLE(fd(33, 35), 30)), vfx=[props(*MIC)])
# 40 and chicks covered the whole town.
S("flock", at(40), "plaza", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("armsUp")], talk=False)], cam([0, 3.0, -12], [1.5, 6.5, 9.0], push=0.06, fov=58),
  vfx=[props(*FLOCK(4, fd(40, 41), fd(40, 45), 160, avoid=(0, -6)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 46 Now Grandpa has a thousand tiny friends.
S("friends", at(46), "street", [A("grandpa", 0, -6, 0, "bigHappy", clips=[("wave", fd(46, 48))])], cam([0.2, 3.6, -6], [1.0, 4.4, 10.0], push=0.04),
  vfx=[props(*CHICK(0, -6.1, -10, 0.9, y=5.2),
             *[p for i, (x, z, yw) in enumerate(((-2.2, -4.4, 20), (2.2, -4.6, -20), (-3.2, -6.2, 30), (3.3, -6.4, -30), (-1.2, -3.6, 10), (1.3, -3.5, -10))) for p in CHICK(x, z, -10, 1.1, yaw=yw)])],
  crowds=TOWN(6, walk=0.2))
# 53 Did you say peep today?
S("you", at(53), "street", [A("ash", -0.8, -6, 8, "smug", clips=[("handUpQuick", 54)])], CCAM(0.05), vfx=[props(*CHICK(1.8, -4.4, -10, yaw=-15))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/peep_chicks.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
