"""Writes story.json for 'It's Fine Fires'. usage: python3 projects/fine/make_story.py (from the studio folder)"""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

def FIRE(x, z, appear=None, size=2.4, y=0.0, light=5):
    f = {"type": "flame", "pos": [x, y, z], "size": size, "light": light}
    if appear is not None: f["appear"] = appear
    return f
WHOOSH = lambda *fs: [{"type": "whoosh_short", "at": f / 30, "gain": -2} for f in fs]
FIRE_BED = lambda g=-6: {"type": "fire", "at": 0, "dur": "shot", "gain": g}
TOAST = [dict(shape="cyl", pos=[0.0, 3.0, -3.6], size=[0.9, 0.08], color="#f6f2ea"), dict(shape="box", pos=[-0.25, 3.15, -3.6], size=[0.7, 0.18, 0.7], rotY=15, color="#2a1a10"),
         dict(shape="box", pos=[0.3, 3.2, -3.5], size=[0.7, 0.18, 0.7], rotY=-20, color="#3a2414")]
SHOE = [dict(shape="box", pos=[-2.6, 0.25, -4.2], size=[0.7, 0.5, 1.3], rotY=35, color="#d03a3a"), dict(shape="box", pos=[-2.6, 0.06, -4.2], size=[0.75, 0.12, 1.35], rotY=35, color="#f0f0f0")]
GLASSES = [dict(shape="cyl", pos=[1.6, 0.06, -4.4], size=[0.35, 0.06], color="#202020"), dict(shape="cyl", pos=[2.4, 0.06, -4.3], size=[0.35, 0.06], color="#202020"),
           dict(shape="box", pos=[2.0, 0.07, -4.35], size=[0.5, 0.05, 0.08], rotY=20, color="#202020"), dict(shape="box", pos=[1.2, 0.07, -4.9], size=[0.06, 0.05, 0.7], rotY=50, color="#202020")]
X, Z = 0.0, -6.0
MANUAL_SFX.update({0: WHOOSH(6, 14, 22) + [FIRE_BED(-8)], 12: WHOOSH(14), 24: WHOOSH(2) + [FIRE_BED(-10)], 33: WHOOSH(2, 8), 42: [FIRE_BED(2), {"type": "crowd_panic", "at": 0.1, "dur": "shot", "gain": -8}]})

# 0 In this town, every time you say it's fine when it's not,   HOOK: he grins while fires pop up all around him
S("hook", at(0), "street", [A("bro", X, Z, 10, "dotSmile", clips=[("handUpQuick", 3)], talk=False)], med(X, Z + 1, side=2, dist=14, ty=4.0, push=0.14),
  vfx=[FIRE(-2.4, Z + 1.0, 6), FIRE(2.6, Z + 0.6, 14), FIRE(-1.2, Z - 2.0, 22, 3.2)], crowds=TOWN(2, walk=0.0, mood="panic"))
# 12 a little fire starts.
S("rule", at(12), "street", [A("ash", X, Z, 8, "dotSmile", talk=False)], med(X, Z + 1, side=1.5, dist=12, ty=4.0, push=0.06), vfx=[FIRE(1.9, Z + 1.0, 14, 1.3)], crowds=TOWN(3, walk=0.3))
# 16 Mom burned the toast.
S("toast", at(16), "kitchen", [A("mom", 0, -6, 5, "worried")], med(0, -5, side=1.5, dist=12, ty=4.0, push=0.06), vfx=[props(*DINNER(0, -3.6, dish=False), *TOAST), STEAM((0, 3.4, -3.6), 10, 5, SMOKE, 0.5)])
# 20 It's fine, she said.
S("momfine", at(20), "kitchen", [A("mom", 0, -6, 5, "dotSmile")], med(0, -5.5, side=-1.5, dist=11, ty=4.6, push=0.08), vfx=[props(*DINNER(0, -3.6, dish=False), *TOAST)])
# 24 One fire.
S("one", at(24), "kitchen", [A("mom", 0, -6, 5, "dotSmile", talk=False)], med(0, -5, side=1.5, dist=12.5, ty=4.0, push=0.05), vfx=[props(*DINNER(0, -3.6, dish=False), *TOAST), FIRE(0, -3.6, 2, 1.4, y=3.0)])
# 26 My brother lost his shoe.
S("shoe", at(26), "street", [A("bro", X, Z, 10, "worried")], med(X, Z + 1, side=1.5, dist=12.5, ty=3.6, push=0.06), vfx=[props(*SHOE)], crowds=TOWN(4, walk=0.3))
# 31 It's fine.
S("brofine", at(31), "street", [A("bro", X, Z, 10, "dotSmile")], med(X, Z, side=-1.5, dist=11, ty=4.8, push=0.08), crowds=TOWN(4, walk=0.3))
# 33 Two fires.
S("two", at(33), "street", [A("bro", X, Z, 10, "dotSmile", talk=False)], med(X, Z + 1, side=1.5, dist=13, ty=4.0, push=0.05), vfx=[FIRE(-2.2, Z + 0.8, 2), FIRE(2.2, Z + 0.8, 8)], crowds=TOWN(4, walk=0.0, mood="worried"))
# 35 Grandpa sat on his glasses.
S("glasses", at(35), "plaza", [A("grandpa", X, -6, 10, "hollowShock")], med(1.0, -5, side=1.5, dist=12.5, ty=3.6, push=0.06), vfx=[props(*GLASSES)])
# 40 It's fine.
S("gpfine", at(40), "plaza", [A("grandpa", X, -6, 10, "dotSmile")], med(X, -6, side=-1.5, dist=11, ty=4.8, push=0.08), vfx=[FIRE(2.0, -5.0, 8, 1.4)])
# 42 Soon the whole street was on fire.
S("street", at(42), "street", [A("bro", X, -8, 10, "dotSmile", talk=False)], wide(X, -10, side=6, dist=26, h=9, ty=4, push=0.06),
  vfx=[FIRE(x, z, None, 4.5, light=4) for x, z in [(-6, -8), (6, -9), (-5, -16), (5, -18), (-7, -26), (7, -28), (-2.5, -12), (3, -13)]] + [EMBERS((0, 8, -14), 200, 0.18)],
  crowds=SIDES(6, walk=0.0, mood="panic"))
# 49 Next time, just say how you feel.
S("you", at(49), "street", [A("ash", X, Z, 6, "happyArcs", clips=[("handUpQuick", 50)])], med(X, Z, side=1.2, dist=12, ty=4.8, push=0.05), crowds=TOWN(3, walk=0.3))

story = {"audio": "audio/fine.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
