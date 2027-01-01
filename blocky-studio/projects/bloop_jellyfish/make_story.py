"""Writes story.json for 'Bloop Jellyfish'. usage: python3 projects/bloop_jellyfish/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
JELLO = ["#ff7ac8", "#b78aff", "#7ad8ff", "#ffa0d8", "#8affd0"]
def JELLY(x, y, z, f, s=1.0, c=0, rise=0.35, glow=0.6):
    """a small jellyfish: a soft dome with wavy tentacles, drifting slowly up"""
    C = JELLO[c % len(JELLO)]; k = dict(appear=f, vel=[0, rise, 0], start=f)
    return [dict(shape="ball", pos=[x, y, z], size=[0.9 * s, 0.6 * s, 0.9 * s], color=C, glow=glow, opacity=0.85, **k),
            dict(shape="ball", pos=[x, y - 0.12 * s, z], size=[0.6 * s, 0.3 * s, 0.6 * s], color="#ffffff", glow=glow, opacity=0.6, **k),
            *[dict(shape="cyl", pos=[x + tx * s, y - 0.55 * s, z + tz * s], size=[0.035 * s, 0.75 * s, 0.035 * s], color=C, glow=glow, rotZ=rz, **k)
              for tx, tz, rz in ((-0.25, 0.1, 12), (0, 0.2, -8), (0.25, 0.1, 10), (-0.12, -0.15, -12), (0.14, -0.15, 8))],
            *[dict(shape="ball", pos=[x + dx * s, y + 0.05 * s, z + 0.43 * s], size=[0.08 * s] * 3, color="#2a1a30", **k) for dx in (-0.15, 0.15)]]
def SWARM(seed, f0, f1, n, x=(-12, 12), z=(-40, -2), y=(1.5, 9), avoid=None, cols=(0, 1, 2, 3, 4)):
    r = random.Random(seed); out = []
    while n > 0:
        px, pz = r.uniform(*x), r.uniform(*z)
        if avoid and abs(px - avoid[0]) < 3.2 and pz > avoid[1] - 3: continue   # keep the face clear
        out += JELLY(px, r.uniform(*y), pz, r.randint(f0, f1), r.uniform(0.9, 1.6), r.choice(cols), r.uniform(0.2, 0.5)); n -= 1
    return out
WAND = [dict(shape="cyl", pos=[0.3, 3.5, -4.5], size=[0.04, 0.9, 0.04], color="#f2c230", rotZ=-30), dict(shape="cyl", pos=[0.58, 4.0, -4.5], size=[0.26, 0.05, 0.26], color="#f2c230", rotX=90)]
def BUBBLES(f, n=10, seed=3):
    r = random.Random(seed)
    return [dict(shape="ball", pos=[0.7 + r.uniform(-0.3, 0.6), 4.0 + r.uniform(0, 0.4), -4.4 + r.uniform(-0.3, 0.3)], size=[r.uniform(0.2, 0.45)] * 3, color="#cfefff", opacity=0.45,
                 appear=f + 3 * i, start=f + 3 * i, vel=[r.uniform(0.2, 1.0), r.uniform(0.6, 1.4), 0]) for i in range(n)]
WATER = {"type": "water", "pos": [9, 0.3, -20], "size": [14, 80]}
MANUAL_SFX.update({0: [SND(fd(0, 7), "pop_c", -3)], 8: [SND(fd(8, 10), "pop_c", -3)], 16: [SND(fd(16, 22), "pop_c", -3)],
                   23: [SND(fd(23, 30) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   34: [SND(fd(34, 36), "splash", -3)], 41: [SND(fd(41, 42) + 4 * i, "pop_soft", -6 - i * 0.2) for i in range(10)],
                   47: [SND(fd(47, 50), "bell_pop", -6)]})
MCAM = lambda push=0.05: cam([0.8, 3.0, -5.5], [1.4, 3.8, 10.0], push=push)

# 0 HOOK: a tiny jellyfish pops up next to Ash
S("hook", at(0), "street", [A("ash", -1.2, -6, 10, "hollowShock")], MCAM(0.06), vfx=[props(*JELLY(1.9, 2.0, -4.2, fd(0, 7), 1.5, 0, 0.3))], crowds=TOWN(2, walk=0.2))
# 8 a tiny jellyfish floats up next to you (closer)
S("float", at(8), "street", [A("ash", -1.2, -6.5, 25, "bigHappy", talk=False)], cam([1.0, 3.0, -5.2], [2.6, 3.4, 3.8], push=0.04), vfx=[props(*JELLY(1.6, 1.6, -4.8, fd(8, 10), 1.3, 0, 0.5))], crowds=TOWN(2, walk=0.2))
# 16 My brother said it once. One jellyfish.
S("bro", at(16), "street", [A("bro", -1.2, -6, 10, "bigHappy")], MCAM(), vfx=[props(*JELLY(1.9, 2.2, -4.2, fd(16, 22), 1.5, 2, 0.3))])
# 23 Mom blew some bubbles and said it nine times.
S("mom", at(23), "kitchen", [A("mom", -0.4, -7, 0, "laugh", clips=[HELD("reachForward")])], cam([0, 3.6, -6], [1.2, 5.0, 11.5], push=0.04),
  vfx=[props(*WAND, *BUBBLES(fd(23, 24)), *[p for i in range(9) for p in JELLY(-4.4 + 1.1 * i, 1.4 + 0.8 * (i % 2), -4.0, fd(23, 30) + 4 * i, 0.8, i, 0.15)])])
# 32 Nine jellyfish. (wide)
S("nine", at(32), "kitchen", [A("mom", -0.4, -7, 0, "bigHappy", clips=[HELD("reachForward")], talk=False)], cam([0, 3.0, -5], [-2.0, 6.0, 14.0], push=0.04),
  vfx=[props(*WAND, *[p for i in range(9) for p in JELLY(-4.4 + 1.1 * i, 1.6 + 0.8 * (i % 2), -4.0, -10, 0.8, i, 0.15)])])
# 34 Then Grandpa shouted it into the river,
S("river", at(34), "river", [A("grandpa", 0.6, -7, 50, "scream", clips=[HELD("castForward")], talk=False)], cam([1.6, 3.6, -7.5], [5.0, 4.6, 4.5], push=0.06, shake=IMPACT(fd(34, 36))),
  vfx=[WATER, props(*SWARM(8, fd(34, 37), fd(34, 39), 7, x=(3, 6), z=(-11, -5), y=(1.0, 2.6)))])
# 41 and jellyfish filled the whole town.
S("fill", at(41), "plaza", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("armsUp")], talk=False)], cam([0, 4.0, -12], [1.5, 6.5, 9.0], push=0.06, fov=58),
  vfx=[props(*SWARM(4, fd(41, 42), fd(41, 46), 80, avoid=(0, -6)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 47 Now Grandpa's street glows pink every night.
S("glow", at(47), "night", [A("grandpa", 0, -6, 0, "bigHappy", clips=[("wave", 48)])], cam([0, 4.6, -8], [1.0, 5.0, 9.0], push=0.04),
  vfx=[props(*SWARM(9, -10, -10, 45, y=(3, 11), z=(-40, -4), avoid=(0, -6), cols=(0, 3)))], crowds=TOWN(6, walk=0.2))
# 54 Did you say bloop today?
S("you", at(54), "street", [A("ash", -1.2, -6, 8, "smug", clips=[("handUpQuick", 55)])], MCAM(0.05), vfx=[props(*JELLY(1.9, 2.2, -4.2, -10, 1.5, 0, 0.1))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/bloop_jellyfish.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
