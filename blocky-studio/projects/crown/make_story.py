"""Writes story.json for 'Brag Crown'. usage: python3 projects/crown/make_story.py (from the studio folder)"""
import os, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

GOLD_C, GEM = "#f2c230", ["#e0302a", "#3a7ae0", "#2ab05a"]
def CROWN(x, z, s=1.0, appear=None, head=5.3, **mv):
    """a gold crown of size s sitting on a head whose top is at height head"""
    ap = {} if appear is None else dict(appear=appear)
    h = 0.55 * s; y = head + h / 2
    it = [dict(shape="cyl", pos=[x, y, z], size=[0.78 * s, h, 0.7 * s], color=GOLD_C, glow=0.15, **ap, **mv)]
    for k in range(6):
        a = k * math.pi / 3
        it.append(dict(shape="box", pos=[x + 0.62 * s * math.sin(a), y + h / 2 + 0.22 * s, z + 0.62 * s * math.cos(a)], size=[0.28 * s, 0.45 * s, 0.28 * s], rotY=math.degrees(a), color=GOLD_C, **ap, **mv))
    it.append(dict(shape="ball", pos=[x, y, z + 0.76 * s], size=[0.22 * s, 0.22 * s, 0.1 * s], color=GEM[int(s * 3) % 3], glow=0.3, **ap, **mv))
    return it
POP = lambda *fs: [{"type": "pop", "at": f / 30, "gain": 2} for f in fs]
X, Z = 0.0, -6.0
MANUAL_SFX.update({0: POP(0, 10, 20), 7: POP(22), 19: POP(15), 31: POP(3), 42: [{"type": "pop", "at": 2 / 30, "gain": 4}, {"type": "thud", "at": 46 / 30, "gain": 6}, {"type": "thud", "at": 50 / 30, "gain": 2}],
                   53: [{"type": "crowd_cheer", "at": 0.1, "dur": "shot", "gain": -14}], 56: POP(20)})

# 0 In this town, every time you brag,   HOOK: the brother's crown pops bigger and bigger
S("hook", at(0), "street", [A("bro", X, Z, 10, "smug", clips=[("armsUp", 2)], talk=False)], med(X, Z, side=2, dist=14, ty=4.8, push=0.15, shake=IMPACT(20)),
  vfx=[props(*CROWN(X, Z, 1.0), *CROWN(X, Z, 1.5, 10), *CROWN(X, Z, 2.2, 20))], crowds=TOWN(2, walk=0.0, mood="stunned"))
# 7 your crown gets bigger.
S("rule", at(7), "street", [A("ash", X, Z, 8, "smug", talk=False)], med(X, Z, side=1.5, dist=12, ty=5.0, push=0.06), vfx=[props(*CROWN(X, Z, 0.8), *CROWN(X, Z, 1.3, 22))], crowds=TOWN(3, walk=0.3))
# 11 My brother said he was the fastest runner.
S("fast", at(11), "street", [A("bro", X, Z, 10, "smug", clips=[("handUpQuick", 17)])], med(X, Z, side=1.5, dist=12, ty=5.0, push=0.06), vfx=[props(*CROWN(X, Z, 1.0))], crowds=TOWN(4, walk=0.5))
# 19 His crown grew.
S("grew1", at(19), "street", [A("bro", X, Z, 10, "happyArcs", talk=False)], med(X, Z, side=-1.5, dist=12.5, ty=5.4, push=0.05, shake=IMPACT(15)), vfx=[props(*CROWN(X, Z, 1.0), *CROWN(X, Z, 1.6, 15))])
# 22 He said he was the smartest kid in school.
S("smart", at(22), "plaza", [A("bro", X, -4, 10, "smug", clips=[("pointUp", 27)])], med(X, -4, side=1.5, dist=12.5, ty=5.4, push=0.06), vfx=[props(*CROWN(X, -4, 1.6))])
# 31 It grew again.
S("grew2", at(31), "plaza", [A("bro", X, -4, 10, "happyArcs", talk=False)], med(X, -4, side=1.5, dist=14, ty=5.8, push=0.05, shake=IMPACT(3)), vfx=[props(*CROWN(X, -4, 1.6), *CROWN(X, -4, 2.4, 3))])
# 34 Then he said he never loses at anything.
S("never", at(34), "street", [A("bro", X, Z, 10, "smug", clips=[("armsUp", 36)])], med(X, Z, side=-1.5, dist=14, ty=5.8, push=0.06), vfx=[props(*CROWN(X, Z, 2.4))], crowds=TOWN(5, walk=0.3))
# 42 The crown got so heavy, he fell flat on his face.   (side view: he tips over toward the camera's right)
S("fall", at(42), "street", [A("bro", X, Z, 90, "hollowShock", talk=False, tip=[38, 8])], cam([X + 0.5, 2.8, Z + 2.5], [X - 15, 5.5, Z + 13], push=0.05, shake=IMPACT(46)),
  vfx=[props(*CROWN(X, Z, 2.4, vel=[0, -30, 0], start=38, floor=0.3), *CROWN(X, Z, 3.4, 2, vel=[0, -30, 0], start=38, floor=0.3))], crowds=TOWN(6, walk=0.0, mood="stunned"))
# 53 Grandpa just laughed.
S("grandpa", at(53), "street", [A("grandpa", -2.5, -4, 25, "laugh", clips=[("cheerLoop", 54)]), A("bro", 1.5, -13, 90, "worried", talk=False, tip=[-100, 1])],
  med(-0.5, -5, side=1.5, dist=13, ty=4.0, push=0.06), vfx=[props(*CROWN(3.6, -12.5, 3.4, head=0.0))], crowds=TOWN(7, walk=0.2, mood="cheer"))
# 56 What's the biggest brag you ever heard?
S("you", at(56), "street", [A("ash", X, Z, 6, "smug", clips=[("handUpQuick", 57)])], med(X, Z, side=1.2, dist=12, ty=5.0, push=0.05), vfx=[props(*CROWN(X, Z, 0.8), *CROWN(X, Z, 1.3, 20))], crowds=TOWN(3, walk=0.3))

story = {"audio": "audio/crown.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
