"""Writes story.json for 'Happy Flowers'. usage: python3 projects/flowers/make_story.py (from the studio folder)"""
import os, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

PETALS = ["#ff5a8a", "#ffd23a", "#b07aff", "#ff8a2a", "#ffffff", "#ff4f4f"]
def FLOWER(x, z, appear=None, col=0, s=1.0):
    k = {} if appear is None else {"appear": int(appear)}
    return [dict(shape="cyl", pos=[x, 0.6 * s, z], size=[0.08 * s, 1.2 * s], color="#3a9a3a", **k),
            dict(shape="cyl", pos=[x, 1.25 * s, z], size=[0.42 * s, 0.14 * s], color=PETALS[col % 6], rotX=70, **k),
            dict(shape="cyl", pos=[x, 1.27 * s, z + 0.06], size=[0.16 * s, 0.16 * s], color="#ffcf2a", rotX=70, **k)]
def dur(a, b): return (W[b]["t"] - W[a]["t"]) * 30
def TRAIL(x0, z0, x1, z1, frames, n=10, seed=1):
    r = random.Random(seed); it = []
    for i in range(n):
        u = (i + 0.5) / n
        it += FLOWER(x0 + (x1 - x0) * u + r.uniform(-0.6, 0.6), z0 + (z1 - z0) * u + r.uniform(-0.8, 0.8), u * frames + 4, i + seed)
    return props(*it)
def GARDEN(cx, cz, n=60, rad=9, t0=0, spread=30, seed=3):
    r = random.Random(seed); it = []
    for i in range(n):
        d = rad * math.sqrt(r.random()); a = r.uniform(0, 2 * math.pi)
        if d < 1.4: d += 1.4
        it += FLOWER(cx + d * math.cos(a), cz + d * math.sin(a) * 0.7, t0 + d / rad * spread, i, r.uniform(0.9, 1.4))
    return props(*it)
PANCAKES = lambda x, y, z: props(dict(shape="cyl", pos=[x, y, z], size=[0.9, 0.08], color="#f4f4f4"),
                                 *[dict(shape="cyl", pos=[x, y + 0.12 + k * 0.16, z], size=[0.7, 0.15], color="#d89a48") for k in range(4)],
                                 dict(shape="box", pos=[x, y + 0.82, z], size=[0.3, 0.1, 0.3], color="#ffe888"))
WALK = lambda ch, x0, z0, x1, z1, face, yaw=90, **kw: A(ch, x0, z0, yaw, face, clips=[("walk", -1000)], path=[{"u": 0, "pos": [x0, z0]}, {"u": 1, "pos": [x1, z1]}], talk=False, **kw)
G = (0.0, -6.0)
MANUAL_SFX.update({0: [{"type": "pop_soft", "at": 0.2}, {"type": "pop_soft", "at": 0.4}, {"type": "pop_soft", "at": 0.6}, {"type": "pop_soft", "at": 0.8}],
                   27: [{"type": "bell_pop", "at": 0.0}], 31: [{"type": "riser", "at": 0.0, "gain": -6}, {"type": "pop", "at": 0.2}, {"type": "pop_b", "at": 0.35}, {"type": "pop_c", "at": 0.5}],
                   34: [{"type": "crowd_cheer", "at": 0.2, "dur": "shot", "gain": -12}]})

# 0 In this town, when you're happy, flowers grow where you walk.   HOOK: a happy boy walks and flowers pop up behind every step
S("hook", at(0), "street", [WALK("ash", -5, -6, 4, -6, "bigHappy")], cam([0, 3.6, -6], [1.0, 4.6, 9], push=0.08), vfx=[TRAIL(-5, -6, 4, -6, dur(0, 11), 14)], crowds=TOWN(2, walk=0.2))
S("grumpy", at(11), "street", [A("grandpa", *G, 0, "angryFrown", talk=False)], med(*G, side=0.8, dist=11), crowds=TOWN(3, walk=0.3))   # Grandpa was grumpy for years.
S("nothing", at(16), "street", [WALK("grandpa", -4, -6, 3, -6, "grittedAngry")], cam([0, 3.6, -6], [1.0, 4.6, 10], push=0.05), crowds=TOWN(4, walk=0.2))   # Nothing grew around him.
S("pancakes", at(20), "kitchen", [A("grandma", -2.2, -6.4, 30, "bigHappy", clips=[("presentPlate", 21)], talk=False), A("grandpa", 2.2, -6.4, -30, "deadpan", talk=False)],
  cam([0, 3.8, -6.4], [0.4, 4.8, 7.5], push=0.08), vfx=[PANCAKES(-0.7, 3.4, -5.2)])   # Then Grandma made him pancakes.
S("smiled", at(25), "street", [A("grandpa", *G, 0, "deadpan", faces=[(26, "dotSmile")], talk=False)], med(*G, side=0.8, dist=10, ty=3.2, h=3.8, push=0.1),
  vfx=[props(*FLOWER(0.9, -4.8, dur(25, 27), 0, 1.3))], crowds=TOWN(3, walk=0.2))   # He smiled. One flower.
S("laughed", at(29), "street", [A("grandpa", *G, 0, "laugh", clips=[("armsUp", 30)])], close(*G, side=0.4, dist=8.8, push=0.1), vfx=[props(*FLOWER(0.9, -4.8, None, 0, 1.3))], crowds=TOWN(3, walk=0.2))   # He laughed.
S("garden", at(31), "street", [A("grandpa", *G, 0, "laugh", clips=[("cheerLoop", 31)], talk=False)], cam([0, 3, -6], [1.5, 9, 14], push=0.1, rise=2, shake=IMPACT(4)),
  vfx=[GARDEN(*G, 110, 10, 0, 30, 3)], crowds=TOWN(3, walk=0.0, cheer=0.6))   # A whole garden.
S("street", at(34), "street", [A("mom", -2.8, -6, 15, "bigHappy", clips=[("presentPlate", 35)], talk=False), A("teacher", 0, -7, 0, "laugh", clips=[("presentPlate", 35)], talk=False),
                               A("grandma", 2.8, -6, -15, "smug", talk=False)],
  cam([0, 4, -7], [0.5, 5, 9], push=0.08), vfx=[GARDEN(0, -6, 70, 12, -40, 1, 7)], crowds=SIDES(5, walk=0.2, mood="cheer"))   # Now the whole street wants pancakes.
S("you", at(40), "street", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 41)])], close(0, -6, dist=8.0, push=0.05), vfx=[GARDEN(0, -6, 40, 6, -40, 1, 9)], crowds=TOWN(3, walk=0.3))   # What makes you smile?

story = {"audio": "audio/flowers.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
