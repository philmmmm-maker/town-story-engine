"""Writes story.json for 'Promise Bricks'. usage: python3 projects/bricks/make_story.py (from the studio folder)"""
import os, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

BRK = ["#a8442e", "#b5502f", "#9a3c2a", "#b84a34"]
def BRICK(x, z, f=None, y=0.3, i=0, rot=0):
    """a brick that drops from the sky at frame f and lands at height y (f=None: already there)"""
    b = dict(shape="box", pos=[x, y, z], size=[1.3, 0.6, 0.65], color=BRK[i % 4], rotY=rot)
    if f is not None: b.update(pos=[x, y + 22, z], vel=[0, -55, 0], start=f, appear=f, floor=y)
    return b
def WALL(x, z, rows=8, f0=None, step=1):
    """a brick box around (x, z): front, back and both sides, rows high"""
    it, k = [], 0
    for r in range(rows):
        y, off = 0.3 + r * 0.6, 0.65 * (r % 2)
        for j in range(4):
            bx = x - 2.0 + off + j * 1.3 - 0.33
            for bz in (z + 1.6, z - 1.6):
                it.append(BRICK(bx, bz, None if f0 is None else f0 + k * step, 0.3 + r * 0.6, k)); k += 1
            bzz = z - 1.6 + 0.33 + off + j * 1.0
            if bzz < z + 1.4:
                for sx in (x - 2.2, x + 2.2):
                    it.append(dict(BRICK(sx, bzz, None if f0 is None else f0 + k * step, 0.3 + r * 0.6, k), size=[0.65, 0.6, 1.0])); k += 1
    return it
def BOWL(x, y, z):
    return [dict(shape="box", pos=[x, y - 0.6, z], size=[1.8, 0.2, 1.4], color="#6a4a30"), dict(shape="cyl", pos=[x, y - 1.6, z], size=[0.12, 2.0], color="#6a4a30"),
            dict(shape="ball", pos=[x, y + 0.2, z], size=[1.3, 1.1, 1.3], color="#8ec8f0", opacity=0.55), dict(shape="ball", pos=[x + 0.1, y + 0.15, z + 0.1], size=[0.35, 0.22, 0.18], color="#f08a24")]

THUD = lambda *fs: [{"type": "thud", "at": f / 30, "gain": 4} for f in fs]
KIT = (0.0, -6.0)
MANUAL_SFX.update({0: THUD(4, 16, 26), 9: THUD(10), 24: THUD(2), 31: THUD(2), 39: THUD(2, 8, 15), 42: [{"type": "riser", "at": 0.0, "gain": -6}], 56: THUD(22)})

# 0 In this town, every time you tell break a promise,   HOOK: bricks slam down around the brother
S("hook", at(0), "street", [A("bro", 0, -6, 10, "hollowShock", clips=[("armsUp", 4)], talk=False)],
  med(0, -6, side=2, dist=14, ty=4.5, push=0.12, shake=IMPACT(4)), vfx=[props(BRICK(-1.8, -5.2, 4, i=0, rot=10), BRICK(1.7, -5.0, 16, i=1, rot=-8), BRICK(0.0, -4.0, 26, i=2, rot=4))],
  crowds=TOWN(2, walk=0.0, mood="stunned"))
# 9 a brick falls from the sky.
S("rule", at(9), "street", [A("ash", 0, -6, 8, "smug", clips=[("pointUp", 9)], talk=False)], med(0, -6, side=1.5, dist=13, ty=3.8, push=0.06, shake=IMPACT(10)),
  vfx=[props(BRICK(1.2, -3.8, 10, i=1, rot=12))], crowds=TOWN(3, walk=0.3))
# 15 My brother promised to clean his room.
S("room", at(15), "kitchen", [A("bro", *KIT, 10, "smug", clips=[("handUpQuick", 17)])], med(*KIT, side=1.5, dist=13, ty=3.8, push=0.06),
  vfx=[props(dict(shape="box", pos=[-2.2, 0.25, -4.5], size=[1.4, 0.5, 1.0], color="#4a6ab0", rotY=20), dict(shape="box", pos=[2.4, 0.2, -4.8], size=[1.2, 0.4, 0.9], color="#c84a5a", rotY=-30),
               dict(shape="box", pos=[1.6, 0.15, -3.6], size=[0.9, 0.3, 0.7], color="#e0b030", rotY=50))])
# 22 He didn't.
S("didnt", at(22), "kitchen", [A("bro", *KIT, -10, "smug", clips=[("wave", 22)])], med(*KIT, side=-1.5, dist=11, ty=5.0, push=0.08))
# 24 Thunk.
S("thunk1", at(24), "kitchen", [A("bro", *KIT, 10, "hollowShock", talk=False)], med(*KIT, side=1.5, dist=13, ty=3.6, push=0.04, shake=IMPACT(2)), vfx=[props(BRICK(1.3, -3.9, 2, rot=10))])
# 25 He promised to feed the fish.
S("fish", at(25), "kitchen", [A("bro", -1.0, -6, 15, "smug", clips=[("pointUp", 27)])], med(0.2, -6, side=1.5, dist=12, ty=4.6, push=0.06), vfx=[props(*BOWL(2.2, 3.4, -5.4))])
# 31 Thunk.
S("thunk2", at(31), "kitchen", [A("bro", -1.0, -6, 15, "hollowShock", talk=False)], med(0.2, -6, side=-1.5, dist=13, ty=3.8, push=0.04, shake=IMPACT(2)),
  vfx=[props(*BOWL(2.2, 3.4, -5.4), BRICK(-2.2, -4.2, 2, i=1, rot=-12))])
# 32 He promised Grandma he would call her.
S("grandma", at(32), "kitchen", [A("grandma", 1.5, -6.5, -15, "worried"), A("bro", -1.8, -6, 20, "smug", clips=[("handUpQuick", 35)], talk=False)],
  med(0, -6.2, side=0.5, dist=13, ty=4.6, push=0.06))
# 39 Thunk, thunk, thunk.
S("thunk3", at(39), "kitchen", [A("bro", *KIT, 10, "hollowShock", clips=[("armsUp", 2)], talk=False)], med(*KIT, side=1.5, dist=14, ty=3.6, push=0.06, shake=RUMBLE(2, 20)),
  vfx=[props(BRICK(-1.8, -5.0, 2, i=0, rot=8), BRICK(1.8, -5.1, 8, i=1, rot=-10), BRICK(0.2, -4.2, 15, i=2, rot=3))])
# 42 By Sunday, he was stuck inside a brick wall.
S("wall", at(42), "street", [A("bro", 0, -6, 10, "nervous", talk=False)], med(0, -6, side=3, dist=16, ty=4.2, push=0.1), vfx=[props(*WALL(0, -6, 5))],
  crowds=TOWN(5, walk=0.2, mood="stunned"))
# 51 Now he keeps every promise.
S("keeps", at(51), "kitchen", [A("bro", -1.0, -6, 15, "bigHappy", clips=[("reachForward", 52)])], med(0.2, -6, side=1.5, dist=12, ty=4.6, push=0.06), vfx=[props(*BOWL(1.6, 3.4, -5.0))])
# 56 Have you ever broken a promise?
S("you", at(56), "street", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 57)])], med(0, -6, side=1.2, dist=12.5, ty=4.0, push=0.05),
  vfx=[props(BRICK(1.4, -3.8, 22, i=3, rot=-6))], crowds=TOWN(3, walk=0.3))

story = {"audio": "audio/bricks.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
