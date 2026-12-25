"""Writes story.json for 'Frown Mushrooms'. usage: python3 projects/frown_mushrooms/make_story.py (from the studio folder)"""
import os, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
CAPS = ["#d8302a", "#c84a24", "#b8402a", "#e0602a"]
def SHROOM(x, z, f, s=1.0, col=0):
    """a blocky mushroom on the ground: white stem, red cap with white spots"""
    c = CAPS[col % 4]; k = dict(appear=f)
    return [dict(shape="cyl", pos=[x, 0.45 * s, z], size=[0.28 * s, 0.9 * s], color="#f2ece0", **k),
            dict(shape="ball", pos=[x, 1.0 * s, z], size=[1.3 * s, 0.75 * s, 1.3 * s], color=c, **k),
            dict(shape="ball", pos=[x - 0.3 * s, 1.25 * s, z + 0.3 * s], size=[0.22 * s] * 3, color="#ffffff", **k),
            dict(shape="ball", pos=[x + 0.32 * s, 1.2 * s, z + 0.22 * s], size=[0.18 * s] * 3, color="#ffffff", **k),
            dict(shape="ball", pos=[x, 1.35 * s, z - 0.1 * s], size=[0.2 * s] * 3, color="#ffffff", **k)]
def FOREST(seed, n, f0, f1, cx, cz, r0, r1, s=(1.0, 2.6)):
    r = random.Random(seed); out = []
    for i in range(n):
        a, d = r.uniform(3.0, 6.42), r.uniform(r0, r1)
        out += SHROOM(cx + d * math.cos(a), cz + d * math.sin(a), r.randint(f0, f1), r.uniform(*s), r.randrange(4))
    return out
import math
PAPER = lambda x, y, z: [dict(shape="box", pos=[x, y, z], size=[1.1, 0.06, 1.4], color="#f4f4ee", rotX=60), dict(shape="box", pos=[x, y + 0.01, z + 0.02], size=[0.8, 0.07, 0.08], color="#d04a4a", rotX=60)]
MESS = [dict(shape="box", pos=[2.2, 0.3, -4.5], size=[0.9, 0.6, 0.7], color="#3a8ae8", rotY=20), dict(shape="box", pos=[-2.4, 0.15, -4.0], size=[1.2, 0.3, 0.9], color="#e8b53a", rotY=-30), dict(shape="ball", pos=[1.6, 0.4, -3.4], size=[0.8] * 3, color="#4cc45a")]
PP = lambda f, g=-4: SND(f, "pop_b", g)
MANUAL_SFX.update({0: [PP(fd(0, 9))], 11: [PP(fd(11, 17))], 19: [PP(fd(19, 25) + 5 * i, -6) for i in range(3)],
                   27: [SND(fd(27, 32), "riser", -2)], 32: [PP(fd(32, 36) + 3 * i, -4 - i) for i in range(6)], 45: [SND(fd(45, 49), "whoosh_air", -2), SND(fd(45, 46), "pop_c", -2)]})
SK = "street"

# 0 HOOK: Ash frowns, a mushroom pops up
S("hook", at(0), SK, [A("ash", -0.8, -6, 6, "angryFrown", talk=True)], cam([0, 4.4, -6], [1.8, 4.8, 6], push=0.1),
  vfx=[props(*SHROOM(1.6, -4.6, fd(0, 9), 1.4))], crowds=TOWN(2, walk=0.2))
# 11 My brother frowned at his math. One mushroom.
S("math", at(11), SK, [A("bro", -0.6, -6, 6, "angryFrown", clips=[HELD("presentPlate")])], cam([0, 4.2, -6], [1.6, 4.6, 5], push=0.05),
  vfx=[props(*PAPER(-0.2, 3.0, -4.6), *SHROOM(1.8, -4.4, fd(11, 17), 1.3))])
# 19 Mom frowned at the messy room. Three mushrooms.
S("mess", at(19), SK, [A("mom", 0, -6, 6, "angryFrown", clips=[("armsCrossed", -1000)] if False else [])], cam([0, 4.2, -6], [1.8, 4.8, 7], push=0.05),
  vfx=[props(*MESS, *SHROOM(-2.0, -3.6, fd(19, 25), 1.2, 1), *SHROOM(2.6, -3.2, fd(19, 25) + 5, 1.3, 2), *SHROOM(0.6, -2.6, fd(19, 25) + 10, 1.1, 3))])
# 27 Then Grandpa frowned all morning,
S("morning", at(27), SK, [A("grandpa", 0, -6, 6, "angryFrown")], cam([0, 5.0, -6], [1.6, 5.4, 6], push=0.06),
  vfx=[props(*SHROOM(2.0, -4.6, fd(27, 29), 1.2), *SHROOM(-2.2, -4.2, fd(27, 30), 1.4, 2))])
# 32 and a mushroom forest grew around him.
S("forest", at(32), SK, [A("grandpa", 0, -6, 6, "grittedAngry", talk=False)], cam([0, 4.0, -8], [2, 9, 10], push=0.03),
  vfx=[props(*FOREST(1, 46, 0, fd(32, 38), 0, -6, 2.0, 11.0, (1.4, 3.6)))], crowds=TOWN(4, walk=0.0, mood="stunned"))
# 39 So we told him a joke.
S("joke", at(39), SK, [A("ash", -1.8, -6, 30, "bigHappy", clips=[("handUpQuick", 41)]), A("grandpa", 1.8, -6, -30, "angryFrown", talk=False)], cam([0, 4.4, -6], [1.0, 5.0, 8], push=0.05),
  vfx=[props(*FOREST(2, 24, -10, -10, 0, -6, 3.5, 10.0, (1.4, 3.0)))])
# 45 He smiled, and every mushroom vanished.
S("smile", at(45), SK, [A("grandpa", 0, -6, 6, "bigHappy", faces=[(46, "laugh")], clips=[("armsUp", 47)], talk=False)], cam([0, 4.2, -6], [1.6, 5.0, 9], push=0.05),
  vfx=[STEAM([0, 0.5, -6], n=18, size=6, color="#fff6e8", op=0.3)], crowds=TOWN(5, cheer=0.8, walk=0.0))
# 51 What makes you frown?
S("you", at(51), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 53)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/frown_mushrooms.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
