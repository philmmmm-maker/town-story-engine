"""Writes story.json for 'Ribbit Frogs'. usage: python3 projects/ribbit_frogs/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
GREENS = ["#5cc04a", "#3fae5a", "#8ad04a", "#4ab89a"]
def FROG(x, z, f, s=1.2, y=0.0, c=0, k2=None):
    """a tiny round frog facing the camera (+z): squat body, bulging eyes on top, a wide smile"""
    k = dict(appear=f, **(k2 or {})); G = GREENS[c % len(GREENS)]
    return [dict(shape="ball", pos=[x, y + 0.35 * s, z], size=[0.9 * s, 0.6 * s, 0.75 * s], color=G, **k),
            dict(shape="ball", pos=[x, y + 0.3 * s, z + 0.2 * s], size=[0.6 * s, 0.35 * s, 0.45 * s], color="#f2f0b0", **k),
            *[dict(shape="ball", pos=[x + dx * s, y + 0.7 * s, z + 0.15 * s], size=[0.28 * s] * 3, color=G, **k) for dx in (-0.24, 0.24)],
            *[dict(shape="ball", pos=[x + dx * s, y + 0.73 * s, z + 0.28 * s], size=[0.16 * s] * 3, color="#ffffff", **k) for dx in (-0.24, 0.24)],
            *[dict(shape="ball", pos=[x + dx * s, y + 0.73 * s, z + 0.35 * s], size=[0.08 * s] * 3, color="#1a1a1a", **k) for dx in (-0.24, 0.24)],
            dict(shape="box", pos=[x, y + 0.42 * s, z + 0.37 * s], size=[0.4 * s, 0.04 * s, 0.02], color="#2a5a2a", **k),
            *[dict(shape="ball", pos=[x + dx * s, y + 0.08 * s, z + 0.25 * s], size=[0.3 * s, 0.12 * s, 0.3 * s], color=G, **k) for dx in (-0.35, 0.35)]]
def SWARM(seed, f0, f1, n, x=(-12, 12), z=(-40, -2), avoid=None):
    r = random.Random(seed); out = []
    while n > 0:
        px, pz = r.uniform(*x), r.uniform(*z)
        if avoid and abs(px - avoid[0]) < 1.6 and abs(pz - avoid[1]) < 1.6: continue
        f = r.randint(f0, f1)
        out += FROG(px, pz, f, r.uniform(1.0, 1.6), 0.0, r.randint(0, 3)); n -= 1
    return out
CAN = [dict(shape="box", pos=[0.9, 3.0, -4.5], size=[0.7, 0.6, 0.45], color="#5a9ad8"), dict(shape="cyl", pos=[1.45, 3.1, -4.5], size=[0.05, 0.7, 0.08], color="#5a9ad8", rotZ=-60)] + \
      [dict(shape="ball", pos=[1.8 + 0.1 * i, 2.8 - 0.35 * i, -4.5], size=[0.08] * 3, color="#9ad8ff", opacity=0.8) for i in range(5)]
GARDEN = [dict(shape="box", pos=[0, 0.04, -3.2], size=[11, 0.1, 3.2], color="#7a5230")] + \
         [p for i, x in enumerate((-4.5, -3.0, -1.5, 3.0, 4.5)) for p in (dict(shape="cyl", pos=[x, 0.5, -3.6], size=[0.04, 0.9, 0.04], color="#3f9a3a"),
                                                                       dict(shape="ball", pos=[x, 1.0, -3.6], size=[0.4] * 3, color=["#f2c230", "#e84a6a", "#c070d0", "#ff8a40", "#f4f4f4"][i]))]
RIVER = [dict(shape="box", pos=[0, 0.04, -14], size=[60, 0.08, 7], color="#4aa8e0", glow=0.2), dict(shape="box", pos=[0, 0.03, -9], size=[60, 0.06, 3], color="#6cbf4a")] + \
        [dict(shape="cyl", pos=[x, 0.1, -12], size=[0.9, 0.05, 0.9], color="#3f9a3a") for x in (-4, -1, 2.5, 5)]
def LEAP(f0):
    """four frogs play leapfrog in front of Grandpa: each hops over the next in a low arc"""
    out = []
    for i in range(4):
        st = f0 + 10 * i
        out += FROG(-3.6 + 1.5 * i, -3.2, -10, 1.4, 1.4 if i == 1 else 0.0, i, dict(rotZ=-20) if i == 1 else None)
    return out
MANUAL_SFX.update({0: [SND(fd(0, 11), "pop_c", -3)], 15: [SND(fd(15, 19), "pop_c", -3)],
                   22: [SND(fd(22, 27) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   33: [SND(fd(33, 35), "pop_c", -4)], 40: [SND(fd(40, 42) + 4 * i, "pop_soft", -6 - i * 0.2) for i in range(10)],
                   46: [SND(fd(46, 48) + 10 * i, "pop_soft", -7) for i in range(4)]})
MCAM = lambda push=0.05: cam([0.6, 3.0, -5.5], [1.4, 3.8, 9.5], push=push)
HOP = lambda f: None

# 0 HOOK: a tiny frog hops up next to Ash
S("hook", at(0), "street", [A("ash", -1.0, -6, 10, "hollowShock")], MCAM(0.06), vfx=[props(*FROG(2.0, -4.6, fd(0, 11), 1.3, 0.0, 0, HOP(fd(0, 11))))], crowds=TOWN(2, walk=0.2))
# 15 My brother said it once. One frog.
S("bro", at(15), "street", [A("bro", -1.0, -6, 10, "bigHappy")], MCAM(), vfx=[props(*FROG(2.0, -4.6, fd(15, 19), 1.3, 0.0, 1, HOP(fd(15, 19))))])
# 22 Mom watered her garden and said it nine times. Nine frogs.
S("mom", at(22), "street", [A("mom", 0, -6, 0, "laugh", clips=[HELD("reachForward")])], cam([0, 3.4, -6], [1.2, 4.8, 11.0], push=0.04),
  vfx=[props(*GARDEN, *CAN, *[p for i in range(9) for p in FROG(-4.0 + 1.0 * i, -2.4 + 0.6 * (i % 2), fd(22, 27) + 4 * i, 0.8, 0.0, i, HOP(fd(22, 27) + 4 * i))])], crowds=TOWN(3, walk=0.2))
# 33 Then Grandpa sang it by the river,
S("river", at(33), "river", [A("grandpa", 0, -6, 0, "laugh", clips=[HELD("armsUp")])], cam([0, 3.4, -6], [1.0, 4.6, 9.5], push=0.06),
  vfx=[props(*RIVER, *FROG(-2.4, -4.6, fd(33, 36), 1.2, 0.0, 2, HOP(fd(33, 36))), *FROG(2.5, -4.8, fd(33, 37), 1.2, 0.0, 3, HOP(fd(33, 37))))])
# 40 and frogs filled the whole town.
S("fill", at(40), "plaza", [A("grandpa", 0, -6, 0, "hollowShock", clips=[HELD("armsUp")], talk=False)], cam([0, 3.0, -12], [1.5, 6.5, 9.0], push=0.06, fov=58),
  vfx=[props(*SWARM(4, fd(40, 41), fd(40, 45), 130, avoid=(0, -6)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 46 Now Grandpa plays leapfrog every single morning.
S("leap", at(46), "street", [A("grandpa", 2.2, -7.0, -15, "bigHappy", clips=[("cheerLoop", fd(46, 47))])], cam([0, 3.0, -6], [0.3, 3.8, 10.5], push=0.04),
  vfx=[props(*LEAP(fd(46, 48)))], crowds=TOWN(3, walk=0.1))
# 53 Did you say ribbit today?
S("you", at(53), "street", [A("ash", -1.0, -6, 8, "smug", clips=[("handUpQuick", 54)])], MCAM(0.05), vfx=[props(*FROG(2.0, -4.6, -10, 1.3, 0.0, 0))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/ribbit_frogs.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
