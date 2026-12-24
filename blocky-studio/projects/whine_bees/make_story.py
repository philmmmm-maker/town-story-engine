"""Writes story.json for 'Whine Bees'. usage: python3 projects/whine_bees/make_story.py (from the studio folder)"""
import os, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
def BEE(x, y, z, f, s=0.5, vel=(1.2, 0.8, 0)):
    """a blocky bee: yellow body, black stripes, white wings"""
    k = dict(vel=list(vel), start=f, appear=f)
    return [dict(shape="box", pos=[x, y, z], size=[0.9 * s, 0.6 * s, 0.6 * s], color="#f2c230", **k),
            dict(shape="box", pos=[x - 0.15 * s, y, z], size=[0.14 * s, 0.64 * s, 0.64 * s], color="#222", **k), dict(shape="box", pos=[x + 0.18 * s, y, z], size=[0.14 * s, 0.64 * s, 0.64 * s], color="#222", **k),
            dict(shape="box", pos=[x, y + 0.42 * s, z + 0.25 * s], size=[0.4 * s, 0.06 * s, 0.4 * s], color="#f4fbff", rotX=25, **k), dict(shape="box", pos=[x, y + 0.42 * s, z - 0.25 * s], size=[0.4 * s, 0.06 * s, 0.4 * s], color="#f4fbff", rotX=-25, **k)]
def SWARM(seed, n, f0, f1, x0, x1, y0, y1, z0, z1, s=0.6, vx=(-1, 1), vy=(-0.3, 0.6), vz=(-0.4, 0.4)):
    r = random.Random(seed); out = []
    for i in range(n): out += BEE(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(z0, z1), r.randint(f0, f1), s * r.uniform(0.8, 1.2), (r.uniform(*vx), r.uniform(*vy), r.uniform(*vz)))
    return out
def BROC(x, y, z, s=0.5):
    it = [dict(shape="cyl", pos=[x, y + 0.45 * s, z], size=[0.22 * s, 0.9 * s, 0.32 * s], color="#9ac86a")]
    for dx, dy, dz, r in [(0, 1.25, 0, 0.55), (-0.42, 1.05, 0.1, 0.42), (0.42, 1.05, -0.05, 0.42), (0.05, 1.05, 0.42, 0.42)]:
        it.append(dict(shape="ball", pos=[x + dx * s, y + dy * s, z + dz * s], size=[2 * r * s] * 3, color="#4f9a3a"))
    return it
HONEY = [dict(shape="cyl", pos=[1.0, 3.4, -5.0], size=[0.5, 0.7, 0.5], color="#f0a020", glow=0.3), dict(shape="cyl", pos=[1.0, 3.8, -5.0], size=[0.55, 0.13, 0.55], color="#c06a20")]
BZ = lambda f, g=-6: SND(f, "whoosh_air", g)
MANUAL_SFX.update({0: [BZ(fd(0, 8), -4)], 11: [BZ(fd(11, 17))], 19: [BZ(fd(19, 24) + 4 * i, -8) for i in range(3)],
                   26: [SND(fd(26, 33), "riser", -2), BZ(fd(26, 34), 2), BZ(fd(26, 36), 0)], 40: [SND(fd(40, 43), "pop_b", -4)], 46: [SND(fd(46, 50), "pop_c", -2)]})
SK = "street"
RAIN = cloud(0, -6, kind="mid", pos=[0, 13, -6], dark=0.6, size=8, rain=1.0)

# 0 In this town, every time you whine, a bee buzzes out.  HOOK: Ash whining, a bee pops out
S("hook", at(0), SK, [A("ash", 0, -6, 6, "angryTalk", clips=[("armsUp", 6)])], cam([0, 5.2, -6], [1.8, 5.2, 5], push=0.1, rise=1),
  vfx=[props(*BEE(0.8, 5.1, -5.3, fd(0, 8), 0.7, (1.4, 0.6, 0.2)))], crowds=TOWN(2, walk=0.2))
# 11 My brother whined about his broccoli. One bee.
S("broc", at(11), SK, [A("bro", 0, -6, 6, "angryTalk", clips=[HELD("presentPlate")])], cam([0, 4.6, -6], [1.6, 5.0, 3], push=0.05),
  vfx=[props(*BROC(0.4, 3.0, -4.7, 0.45), *BEE(0.9, 5.0, -5.3, fd(11, 17), 0.6, (1.2, 0.5, 0)))])
# 19 Mom whined about the rain. Three bees.
S("rain", at(19), SK, [A("mom", 0, -6, 6, "angryTalk")], cam([0, 5.2, -6], [1.8, 5.6, 6], push=0.05),
  vfx=[RAIN, props(*sum([BEE(0.9, 5.0, -5.3, fd(19, 24) + 4 * i, 0.6, (1.0 + 0.4 * i, 0.4 + 0.3 * i, 0.2 * (i - 1))) for i in range(3)], []))])
# 26 Then Grandpa whined about everything,
S("everything", at(26), SK, [A("grandpa", 0, -6, 6, "angryTalk", clips=[("armsUp", 29)])], cam([0, 5.4, -6], [1.6, 5.6, 6], push=0.06),
  vfx=[props(*SWARM(1, 18, fd(26, 28), fd(26, 31), -2.5, 3.5, 4.5, 8.5, -7, -4, 0.6))])
# 31 and a giant swarm chased him down the street.
S("chase", at(31), SK, [A("grandpa", 1.0, -10, None, "scream", clips=[("runLeaning", -1000)], path=[{"u": 0, "pos": [1.0, -10]}, {"u": 1, "pos": [1.0, 4]}], talk=False)],
  cam([1, 4.5, -2], [7, 6, 14], push=0.02), vfx=[props(*SWARM(2, 45, -20, 0, -2, 4, 3.5, 8, -20, -12, 0.6, vx=(-0.5, 0.5), vz=(5.0, 6.5)))], crowds=TOWN(4, walk=0.0, mood="stunned", z0=-40, z1=-14))
# 40 So he said thank you instead.
S("thanks", at(40), SK, [A("grandpa", 0, -6, 6, "bigHappy", clips=[("handUpQuick", 43)])], med(0, -6, side=1.2, dist=11, ty=4.6, push=0.05),
  vfx=[props(*SWARM(3, 8, -10, -10, -3.5, 3.5, 7, 9, -8, -6, 0.5, vx=(-0.2, 0.2), vy=(-0.1, 0.1), vz=(0, 0)))])
# 46 The bees made him honey.
S("honey", at(46), SK, [A("grandpa", 0, -6, 6, "laugh", clips=[HELD("presentPlate")], talk=False)], cam([0, 4.6, -6], [1.6, 5.0, 3.5], push=0.05),
  vfx=[props(*[dict(it, appear=fd(46, 50)) for it in HONEY], *SWARM(4, 5, -10, -10, -1.5, 2.5, 5.8, 6.8, -6.5, -5, 0.45, vx=(-0.2, 0.2), vy=(-0.1, 0.1), vz=(0, 0)))])
# 51 What do you whine about?
S("you", at(51), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 53)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/whine_bees.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
