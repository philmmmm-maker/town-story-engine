"""Writes story.json for 'Stomp Puddles'. usage: python3 projects/puddles/make_story.py (from the studio folder)"""
import os, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

WATER, DEEP = "#4a9ee0", "#2f78c4"
def PUDDLE(x, z, r, appear=None, y=0.04):
    k = {} if appear is None else dict(appear=appear)
    return [dict(shape="cyl", pos=[x, y, z], size=[2 * r, 0.06], color=WATER, **k), dict(shape="cyl", pos=[x + 0.2 * r, y + 0.01, z - 0.15 * r], size=[1.1 * r, 0.06], color=DEEP, **k)]
LAKE = [dict(shape="box", pos=[0, 0.25, -30], size=[60, 0.5, 70], color=WATER)]
ROD = [dict(shape="cyl", pos=[1.9, 4.6, -5.6], size=[0.14, 5.0], color="#7a5230", rotZ=-55),
       dict(shape="cyl", pos=[3.95, 3.3, -5.6], size=[0.03, 5.5], color="#eeeeee"),
       dict(shape="ball", pos=[3.95, 0.55, -5.6], size=[0.35, 0.35, 0.35], color="#e04848")]
SPL = lambda *fs, g=0: [{"type": "splash", "at": f, "gain": g} for f in fs]
MANUAL_SFX.update({0: SPL(10), 19: SPL(1, g=3), 27: SPL(2), 31: SPL(*range(2, 32, 3), g=-3), 12: SPL(14), 20: SPL(18), 39: [{"type": "riser", "at": 0.0, "gain": -4}]})
BX, BZ = 0, -6
STOMP = lambda f: [("armsUp", f)]

# 0 In this town, every time you stomp your feet, a puddle appears.  HOOK: stomp -> puddle splashes out under him
S("hook", at(0), "street", [A("bro", BX, BZ, 6, "angryFrown", clips=STOMP(6), talk=False)], med(BX, BZ, side=1.5, dist=12, ty=3.0, push=0.15, shake=IMPACT(10)),
  vfx=[props(*PUDDLE(BX, BZ, 1.6, 10), *PUDDLE(BX, BZ, 2.6, 16))])
# 9 a puddle appears.
S("rule", at(9), "street", [A("ash", 0, -6, 8, "worried", talk=False)], cam([0, 0.5, -6], [2, 6, 4], push=0.06), vfx=[props(*PUDDLE(0, -6, 2.2, 6))], crowds=TOWN(3, walk=0.3))
# 12 My brother stomped because it was bedtime.
S("bedtime", at(12), "night", [A("bro", BX, BZ, 6, "angryTalk", clips=STOMP(10))], med(BX, BZ, side=-1.5, dist=11, ty=3.4, push=0.08, shake=IMPACT(14)), vfx=[props(*PUDDLE(BX, BZ, 1.6, 14))])
# 19 Splash.
S("splash", at(19), "night", [A("bro", BX, BZ, 6, "hollowShock", talk=False)], cam([BX, 0.6, BZ], [2.5, 3.0, 2], push=0.05, shake=IMPACT(1)), vfx=[props(*PUDDLE(BX, BZ, 1.6), *PUDDLE(BX, BZ, 2.4, 1)), STEAM((BX, 0.6, BZ), 14, 3, color="#bfe2ff", op=0.7)])
# 20 He stomped because there was no candy.
S("candy", at(20), "street", [A("bro", BX, BZ, 6, "angryTalk", clips=STOMP(14))], med(BX, BZ, side=1.5, dist=12, ty=3.4, push=0.06, shake=IMPACT(18)), vfx=[props(*PUDDLE(BX, BZ, 2.4))])
# 27 The puddle got bigger.
S("bigger", at(27), "street", [A("bro", BX, BZ, 6, "hollowShock", talk=False)], cam([BX, 0.5, BZ], [4, 7, 6], push=0.05), vfx=[props(*PUDDLE(BX, BZ, 2.4), *PUDDLE(BX, BZ, 4.5, 2))])
# 31 Then he stomped ten times in a row.
S("ten", at(31), "street", [A("bro", BX, BZ, 6, "angryFrown", clips=[("armsUp", 2), ("armsUp", 12), ("armsUp", 22)], talk=False)], med(BX, BZ, side=-1.5, dist=15, ty=3.6, push=0.05, shake=RUMBLE(0, 40)),
  vfx=[props(*PUDDLE(BX, BZ, 4.5), *PUDDLE(BX, BZ, 7, 6), *PUDDLE(BX, BZ, 10, 14), *PUDDLE(BX, BZ, 14, 22))])
# 39 Our whole street became a lake.
S("lake", at(39), "street", [A("bro", -2, -6, 20, "hollowShock", clips=[("armsUp", 2)], talk=False)], cam([0, 3, -20], [8, 12, 12], push=0.06), vfx=[props(*LAKE)], crowds=SIDES(4, walk=0.0, mood="stunned"))
# 45 Grandma went fishing.
S("fish", at(45), "street", [A("grandma", -0.6, -5.6, 30, "dotSmile", clips=[("reachForward", 46)], talk=False)], med(0.8, -5.6, side=1.6, dist=13, ty=3.6, push=0.06), vfx=[props(*LAKE, *ROD)])
# 48 What makes you stomp your feet?
S("you", at(48), "street", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 49)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), vfx=[props(*PUDDLE(0, -6, 2.0))], crowds=TOWN(3, walk=0.3))

story = {"audio": "audio/puddles.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
