"""Writes story.json for 'Tattle Bells'. usage: python3 projects/bells/make_story.py (from the studio folder)"""
import os, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

GOLD_B = "#e8b830"
def BELL(x, z, s=1.0, appear=None, y=None, tilt=12):
    """a gold bell hanging over a head (top of head at 5.5)"""
    k = {} if appear is None else dict(appear=appear)
    y = 6.4 + 0.6 * s if y is None else y
    return [dict(shape="cyl", pos=[x, y, z], size=[0.38 * s, 1.1 * s, 0.8 * s], rotZ=tilt, color=GOLD_B, glow=0.2, **k),
            dict(shape="ball", pos=[x - 0.1 * s * tilt / 12, y + 0.6 * s, z], size=[0.75 * s, 0.6 * s, 0.75 * s], color=GOLD_B, glow=0.2, **k),
            dict(shape="cyl", pos=[x - 0.15 * s * tilt / 12, y + 1.0 * s, z], size=[0.12 * s, 0.3 * s], color="#8a6a20", **k),
            dict(shape="ball", pos=[x + 0.12 * s * tilt / 12, y - 0.62 * s, z], size=[0.3 * s, 0.3 * s, 0.3 * s], color="#6a5020", **k)]
def SHARDS(x, z, seed=1):
    r = random.Random(seed)
    return [dict(shape="box", pos=[x + r.uniform(-1.2, 1.2), 0.08, z + r.uniform(-0.8, 0.8)], size=[r.uniform(0.3, 0.6), 0.12, r.uniform(0.25, 0.5)], rotY=r.uniform(0, 180), color=["#3a6ad0", "#f0f0f0"][i % 2]) for i in range(9)]
DING = lambda *fs, g=0: [{"type": "ding", "at": f / 30, "gain": g} for f in fs]
X, Z = 0.0, -6.0
MANUAL_SFX.update({0: DING(4, 14, 24), 7: DING(11), 20: DING(1, g=2), 28: DING(1, 7, g=2), 42: DING(2, 10, 18, g=6) + [{"type": "crowd_panic", "at": 0.3, "dur": "shot", "gain": -10}], 51: DING(20)})

# 0 In this town, every time you tattle,   HOOK: bells pop over the brother's head, bigger each time
S("hook", at(0), "street", [A("bro", X, Z, 10, "smug", clips=[("pointUp", 2)], talk=False)], med(X, Z, side=2, dist=15, ty=5.6, push=0.15, shake=IMPACT(24)),
  vfx=[props(*BELL(X, Z, 0.9, 4), *BELL(X, Z, 1.3, 14, tilt=-12), *BELL(X, Z, 1.8, 24))], crowds=TOWN(2, walk=0.0, mood="stunned"))
# 7 a bell rings over your head.
S("rule", at(7), "street", [A("ash", X, Z, 8, "worried", talk=False)], med(X, Z, side=1.5, dist=13, ty=5.6, push=0.06), vfx=[props(*BELL(X, Z, 1.0, 11))], crowds=TOWN(3, walk=0.3))
# 13 My brother told Mom I ate candy.
S("mom", at(13), "kitchen", [A("bro", -1.8, -6, 25, "smug", clips=[("pointUp", 15)]), A("mom", 1.8, -6.5, -25, "angryFrown", talk=False)], med(0, -6.2, side=0.5, dist=13, ty=4.6, push=0.06))
# 20 Ding.
S("ding1", at(20), "kitchen", [A("bro", 0, -6, 10, "hollowShock", talk=False)], med(0, -6, side=1.5, dist=13, ty=5.6, push=0.05, shake=IMPACT(1)), vfx=[props(*BELL(0, -6, 1.1, 1))])
# 21 He told Grandpa I stayed up late.
S("grandpa", at(21), "kitchen", [A("bro", -1.8, -6, 25, "smug", clips=[("pointUp", 23)]), A("grandpa", 1.8, -6.5, -25, "worried", talk=False)],
  med(0, -6.2, side=-0.5, dist=13, ty=4.6, push=0.06), vfx=[props(*BELL(-1.8, -6, 1.1))])
# 28 Ding, ding.
S("ding2", at(28), "kitchen", [A("bro", 0, -6, 10, "nervous", talk=False)], med(0, -6, side=-1.5, dist=14, ty=6.0, push=0.05, shake=IMPACT(1)),
  vfx=[props(*BELL(0, -6, 1.1), *BELL(-1.4, -6, 1.2, 1, y=8.4, tilt=-14), *BELL(1.4, -6, 1.2, 7, y=8.6))])
# 30 Then he told Grandma I broke her vase.
S("grandma", at(30), "street", [A("bro", -1.8, -6, 25, "smug", clips=[("pointUp", 32)]), A("grandma", 1.8, -6.5, -25, "hollowShock", talk=False)],
  med(0, -6.2, side=0.5, dist=13, ty=4.0, push=0.06), vfx=[props(*SHARDS(0, -4.6))], crowds=TOWN(4, walk=0.2))
# 38 But he broke it.
S("broke", at(38), "street", [A("bro", X, Z, 10, "nervous", talk=False)], med(X, Z + 1, side=1.5, dist=12, ty=3.6, push=0.06), vfx=[props(*SHARDS(X + 0.3, Z + 1.4, 2))], crowds=TOWN(5, walk=0.2))
# 42 The bell was so loud, the whole town heard.
S("loud", at(42), "street", [A("bro", X, -8, 10, "hollowShock", clips=[("armsUp", 3)], talk=False)], cam([X, 6.5, -8], [X + 6, 8, 14], push=0.06, shake=RUMBLE(2, 40)),
  vfx=[props(*BELL(X, -8, 4.0, 2, y=10.0))], crowds=SIDES(6, walk=0.0, mood="panic"))
# 51 Do you know a tattletale?
S("you", at(51), "street", [A("ash", X, Z, 6, "smug", clips=[("handUpQuick", 52)])], med(X, Z, side=1.2, dist=13, ty=5.4, push=0.05), vfx=[props(*BELL(X, Z, 0.9, 20))], crowds=TOWN(3, walk=0.3))

story = {"audio": "audio/bells.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
