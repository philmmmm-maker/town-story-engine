"""Writes story.json for 'Cheese Mice'. usage: python3 projects/cheese_mice/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
def MOUSE(x, z, f, s=1.4, y=0.0, c="#a8a8b4"):
    """a tiny round mouse facing the camera (+z), with big ears, pink nose and a tail"""
    k = dict(appear=f)
    return [dict(shape="ball", pos=[x, y + 0.3 * s, z], size=[0.8 * s, 0.6 * s, 0.95 * s], color=c, **k),
            dict(shape="ball", pos=[x, y + 0.5 * s, z + 0.42 * s], size=[0.52 * s] * 3, color=c, **k),
            *[dict(shape="ball", pos=[x + dx * s, y + 0.82 * s, z + 0.38 * s], size=[0.32 * s, 0.32 * s, 0.07 * s], color="#f0a8b8", **k) for dx in (-0.22, 0.22)],
            dict(shape="ball", pos=[x, y + 0.46 * s, z + 0.7 * s], size=[0.11 * s] * 3, color="#ff7a9a", **k),
            *[dict(shape="ball", pos=[x + dx * s, y + 0.58 * s, z + 0.65 * s], size=[0.08 * s] * 3, color="#1a1a1a", **k) for dx in (-0.11, 0.11)],
            dict(shape="cyl", pos=[x + 0.25 * s, y + 0.35 * s, z - 0.6 * s], size=[0.03 * s, 0.6 * s, 0.03 * s], color="#f0a8b8", rotX=60, rotZ=-30, **k)]
def CHEESE(x, y, z, s=1.0, f=-10):
    return [dict(shape="box", pos=[x, y, z], size=[0.9 * s, 0.5 * s, 0.6 * s], color="#f4c430", rotY=20, appear=f),
            *[dict(shape="ball", pos=[x + dx * s, y + dy * s, z + 0.31 * s], size=[0.12 * s, 0.12 * s, 0.03], color="#d8a018", appear=f) for dx, dy in ((-0.2, 0.08), (0.15, -0.1), (0.25, 0.12))]]
def SWARM(seed, f0, f1, n, x=(-12, 12), z=(-40, -2), avoid=None):
    r = random.Random(seed); out = []
    while n > 0:
        px, pz = r.uniform(*x), r.uniform(*z)
        if avoid and abs(px - avoid[0]) < 1.6 and abs(pz - avoid[1]) < 1.6: continue
        out += MOUSE(px, pz, r.randint(f0, f1), r.uniform(1.0, 1.6), c=r.choice(["#a8a8b4", "#b89a80", "#d8d8e0"])); n -= 1
    return out
CAMERA = [dict(shape="box", pos=[0, 3.6, -4.4], size=[1.0, 0.65, 0.45], color="#2a2a2e"), dict(shape="cyl", pos=[0, 3.6, -4.1], size=[0.22, 0.3, 0.22], color="#4a4a52", rotX=90),
          dict(shape="box", pos=[0.3, 4.0, -4.4], size=[0.25, 0.15, 0.2], color="#f4f4f4", glow=1.5)]
SHOP = [dict(shape="box", pos=[0, 1.3, -4.2], size=[6.0, 2.6, 1.4], color="#8a5a32"), dict(shape="box", pos=[0, 2.63, -4.2], size=[6.2, 0.1, 1.6], color="#c89a62")] + \
       [p for i, x in enumerate((-2.2, -0.9, 0.9, 2.2)) for p in CHEESE(x, 2.95, -4.2, 0.9 + 0.1 * (i % 2))] + \
       [dict(shape="box", pos=[0, 7.0, -8.0], size=[5.0, 1.2, 0.2], color="#f4c430"), dict(shape="box", pos=[0, 7.0, -7.88], size=[4.4, 0.8, 0.04], color="#fff6e0")]
MANUAL_SFX.update({0: [SND(fd(0, 11), "pop_c", -3)], 13: [SND(fd(13, 17), "pop_c", -3)],
                   20: [SND(fd(20, 25) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   31: [SND(fd(31, 33), "pop_soft", -4)], 37: [SND(fd(37, 39) + 4 * i, "pop_soft", -6 - i * 0.2) for i in range(10)],
                   43: [SND(fd(43, 45), "pop_soft", -6)]})
MCAM = lambda push=0.05: cam([0.6, 3.0, -5.5], [1.4, 3.8, 9.5], push=push)

# 0 HOOK: a tiny mouse pops out next to Ash
S("hook", at(0), "street", [A("ash", -0.8, -6, 10, "hollowShock")], MCAM(0.06), vfx=[props(*MOUSE(1.8, -4.4, fd(0, 11)))], crowds=TOWN(2, walk=0.2))
# 13 My brother said it once. One mouse.
S("bro", at(13), "street", [A("bro", -0.8, -6, 10, "bigHappy")], MCAM(), vfx=[props(*MOUSE(1.8, -4.4, fd(13, 17)))])
# 20 Mom took family photos and said it nine times. Nine mice.
S("mom", at(20), "kitchen", [A("mom", 0, -6, 0, "laugh", clips=[HELD("presentPlate")])], cam([0, 3.4, -6], [1.2, 4.8, 10.5], push=0.04),
  vfx=[props(*CAMERA, *[p for i in range(9) for p in MOUSE(-4.0 + 1.0 * i, -3.8 + 0.8 * (i % 2), fd(20, 25) + 4 * i, 1.0)])])
# 31 Then Grandpa opened a cheese shop,
S("shop", at(31), "plaza", [A("grandpa", 0, -6, 0, "bigHappy", clips=[("armsUp", fd(31, 33))])], cam([0, 4.0, -6], [1.0, 4.6, 9.5], push=0.06), vfx=[props(*SHOP)], crowds=TOWN(4, walk=0.2))
# 37 and mice filled the whole town.
S("fill", at(37), "plaza", [A("grandpa", 0, -6, 0, "hollowShock", clips=[HELD("armsUp")], talk=False)], cam([0, 3.0, -12], [1.5, 6.5, 9.0], push=0.06, fov=58),
  vfx=[props(*SWARM(4, fd(37, 38), fd(37, 42), 150, avoid=(0, -6)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 43 Now Grandpa shares his cheese with every mouse in town.
S("share", at(43), "street", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("presentPlate")])], cam([0, 3.4, -5.5], [1.0, 4.2, 9.5], push=0.04),
  vfx=[props(*CHEESE(0, 3.55, -4.5, 1.0), *[p for i, (x, z) in enumerate(((-2.2, -4.4), (2.2, -4.6), (-3.2, -6.0), (3.3, -6.2), (-1.2, -3.4), (1.3, -3.3))) for p in MOUSE(x, z, -10, 1.2)])],
  crowds=TOWN(6, walk=0.2))
# 53 Did you say cheese today?
S("you", at(53), "street", [A("ash", -0.8, -6, 8, "smug", clips=[("handUpQuick", 54)])], MCAM(0.05), vfx=[props(*MOUSE(1.8, -4.4, -10))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/cheese_mice.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
