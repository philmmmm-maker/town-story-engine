"""Writes story.json for 'Brr Snowflakes'. usage: python3 projects/brr_snowflakes/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
ICE = "#e8f4ff"
def FLAKE(x, y, z, f, s=1.0, fall=0.6, drift=0.0, floor=None):
    """a six-armed snowflake facing the camera, appearing at frame f and twirling slowly down"""
    k = dict(appear=f, start=f, vel=[drift, -fall, 0], spin=[0, 0, 40])
    if floor is not None: k["floor"] = floor
    return [dict(shape="box", pos=[x, y, z], size=[1.0 * s, 0.13 * s, 0.06 * s], color=ICE, glow=0.5, rotZ=r, **k) for r in (0, 60, 120)] + \
           [dict(shape="ball", pos=[x, y, z + 0.02], size=[0.26 * s] * 3, color="#ffffff", glow=0.5, **k)]
def SNOWFALL(seed, f0, f1, n, zr=(-40, -6)):
    r = random.Random(seed); out = []
    for i in range(n):
        out += FLAKE(r.uniform(-14, 14), r.uniform(8, 20), r.uniform(*zr), r.randint(f0, f1), r.uniform(0.7, 1.3), r.uniform(1.0, 2.0), r.uniform(-0.3, 0.3), floor=0.2)
    return out
FREEZER = [dict(shape="box", pos=[3.4, 3.0, -8], size=[2.6, 6.0, 1.8], color="#f2f2f2"), dict(shape="box", pos=[3.4, 3.0, -7.08], size=[2.2, 5.4, 0.05], color="#9fd8ff", glow=1.4),
           dict(shape="box", pos=[5.4, 3.0, -6.4], size=[0.15, 6.0, 2.4], color="#e6e6e6", rotY=-30)]
def LAKE(x=0, z=-6): return [dict(shape="box", pos=[x, 1.0, z], size=[14, 2.4, 9], color="#3a8ad6", opacity=0.85)]
def SPLASH(x, z, f, n=10, seed=4):
    r = random.Random(seed)
    return [dict(shape="ball", pos=[x + r.uniform(-1.4, 1.4), 2.3, z + r.uniform(-0.5, 1.2)], size=[0.3] * 3, color="#cfeaff", appear=f, start=f, vel=[r.uniform(-1.5, 1.5), r.uniform(2.5, 4.5), 0]) for _ in range(n)]
MANUAL_SFX.update({0: [SND(fd(0, 10), "pop_c", -3)], 12: [SND(fd(12, 16), "pop_c", -3)],
                   19: [SND(fd(19, 24) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   30: [SND(fd(30, 32), "thud", -2)], 36: [SND(fd(36, 39), "whoosh_air", -1)],
                   44: [SND(fd(44, 47), "pop_soft", -6)]})
FCAM = lambda push=0.05: cam([0, 4.8, -6], [1.2, 4.8, 9.0], push=push)

# 0 HOOK: a tiny snowflake falls in front of Ash
S("hook", at(0), "street", [A("ash", -0.4, -6, 8, "hollowShock")], FCAM(0.06), vfx=[props(*FLAKE(1.2, 7.2, -5.2, fd(0, 10), 0.9))], crowds=TOWN(2, walk=0.2))
# 12 My brother said it once. One snowflake.
S("bro", at(12), "street", [A("bro", -0.4, -6, 8, "nervous")], FCAM(), vfx=[props(*FLAKE(1.2, 7.2, -5.2, fd(12, 16), 0.9))])
# 19 Mom opened the freezer and said it nine times. Nine snowflakes.
S("mom", at(19), "kitchen", [A("mom", -1.4, -6, 20, "worried", clips=[HELD("armsUp")])], cam([0.4, 4.6, -6], [1.6, 4.8, 10.5], push=0.04),
  vfx=[props(*FREEZER, *[p for i in range(9) for p in FLAKE(-3.6 + 0.9 * i, 7.4 + 0.5 * (i % 2), -5.4, fd(19, 24) + 4 * i, 0.7, 0.7)])])
# 30 Then Grandpa jumped into the lake,
S("lake", at(30), "plaza", [A("grandpa", 0, -6, 0, "hollowShock", clips=[HELD("armsUp")])], cam([0, 3.6, -6], [1.2, 4.2, 9.0], push=0.06),
  vfx=[props(*LAKE(), *SPLASH(0, -6, fd(30, 32)))])
# 36 and the whole town got a snow day.
S("snowday", at(36), "street", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("armsUp")], talk=False)], cam([0, 6.0, -10], [1.5, 3.4, 9.0], push=0.06, fov=58),
  vfx=[props(*SNOWFALL(5, -40, fd(36, 43), 90))], crowds=TOWN(5, walk=0.0, cheer=0.8))
# 44 Now the kids beg Grandpa to swim every morning.
S("beg", at(44), "plaza", [A("grandpa", -1.8, -6, 15, "laugh"), A("bro", 3.2, -3.0, -30, "bigHappy", clips=[("wave", fd(44, 47))], talk=False)],
  cam([0.8, 3.8, -5], [1.2, 4.6, 13.0], push=0.04), vfx=[props(*LAKE(-6.0, -7), *SNOWFALL(6, -40, fd(44, 52), 25, (-30, -4)))])
# 53 Did you say brr today?
S("you", at(53), "street", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 54)])], med(0, -6, side=1.2, dist=12, ty=4.6, push=0.05),
  vfx=[props(*FLAKE(2.0, 6.8, -5.4, -10, 0.8, 0.3))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/brr_snowflakes.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
