"""Writes story.json for 'Rain Cloud'. usage: python3 projects/cloud/make_story.py (from the studio folder)"""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

TZ = -4.4
def TABLE(cake=False):
    it = [dict(shape="box", pos=[0, 2.15, TZ], size=[7, 0.3, 3], color="#a87a48"),
          *[dict(shape="box", pos=[sx, 1.0, TZ + sz], size=[0.35, 2.0, 0.35], color="#7a5632") for sx in (-3, 3) for sz in (-1.2, 1.2)],
          dict(shape="box", pos=[0, 2.35, TZ], size=[2.4, 0.1, 2.4], color="#f2e8d8")]
    it += [dict(shape="box", pos=[-1.05 + 0.3 * i, 2.41, TZ - 1.05 + 0.3 * j], size=[0.3, 0.02, 0.3], color="#b02a22") for i in range(8) for j in range(8) if (i + j) % 2]
    it += [dict(shape="cyl", pos=[-0.9 + 0.6 * i, 2.5, TZ + 0.75], size=[0.12, 0.1], color="#2a2a2e") for i in range(3)]
    if cake: it += [dict(shape="cyl", pos=[2.4, 2.65, TZ + 0.3], size=[0.55, 0.6], color="#f4a8c8"), dict(shape="cyl", pos=[2.4, 3.0, TZ + 0.3], size=[0.57, 0.1], color="#ffffff")]
    return props(*it)
BRO, OPP = (-1.8, -7.0), (1.8, -7.0)
HEAD = lambda x, z, dy=0: (x, 7.0 + dy, z)
def CLOUD(x, z, size, dy=0, **kw):
    return cloud(x, z, pos=list(HEAD(x, z, dy)), size=size, **kw)
MANUAL_SFX.update({0: [{"type": "pop", "at": 0.05}], 19: [{"type": "pop", "at": 0}], 24: [{"type": "pop", "at": 0}],
                   31: [{"type": "thunder", "at": 0, "gain": 2}], 42: [{"type": "crowd_cheer", "at": 0.2, "dur": "shot", "gain": -10}], 45: [{"type": "pop_soft", "at": 0}]})

# 0 In this town, when you get angry,   HOOK: a stranger stomps, a cloud pops over his head and rains on him
S("hook", at(0), "street", [A("teacher", 0, -6, 10, "angryFrown", clips=[("handUpQuick", 2)], talk=False)],
  med(0, -6, side=1.5, dist=11, ty=4.6, h=5.2, push=0.15), vfx=[CLOUD(0, -6, 2.6, dy=0.2, dark=0.5, appear=0, rain=0.9)], crowds=TOWN(1, mood="worried", walk=0.2))
S("grows", at(7), "street", [A("teacher", 0, -6, -10, "angryTalk", talk=False)],
  close(0, -6, side=-1.0, dist=9.0, ty=6.0, h=5.6, push=0.1), vfx=[CLOUD(0, -6, 2.6, dy=0.2, dark=0.5, rain=0.9), CLOUD(-0.2, -6, 3.6, dy=0.6, dark=0.55, appear=9, rain=0.9)])   # a rain cloud grows over your head.
# 14 My brother lost at checkers.
S("checkers", at(14), "kitchen", [A("bro", *BRO, 15, "worried", faces=[(16, "angryFrown")], talk=False), A("mom", *OPP, -15, "bigHappy", clips=[("cheerLoop", 16)], talk=False)],
  cam([0, 3.6, -6], [0.4, 5.4, 3.6], push=0.15), vfx=[TABLE()])
S("tiny", at(19), "kitchen", [A("bro", *BRO, 10, "angryFrown", talk=False)],
  close(BRO[0], BRO[1], side=0.6, dist=8.2, ty=5.4, h=5.2, push=0.05), vfx=[TABLE(), CLOUD(BRO[0], BRO[1], 1.3, dy=-0.4, appear=19, rain=0.3)])   # Tiny cloud.
S("again", at(21), "kitchen", [A("bro", *BRO, 15, "angryTalk", talk=False), A("mom", *OPP, -15, "laugh", clips=[("armsUp", 22)], talk=False)],
  cam([0, 3.8, -6], [-0.6, 5.2, 3.8], push=0.12), vfx=[TABLE(), CLOUD(BRO[0], BRO[1], 1.3, dy=-0.4, rain=0.3)])   # He lost again.
S("bigger", at(24), "kitchen", [A("bro", *BRO, 10, "angryFrown", talk=False)],
  close(BRO[0], BRO[1], side=0.6, dist=8.6, ty=5.6, h=5.4, push=0.05, shake=IMPACT(0)), vfx=[TABLE(), CLOUD(BRO[0], BRO[1], 1.3, dy=-0.4, rain=0.3, vanish=24), CLOUD(BRO[0], BRO[1], 2.6, dy=0.1, dark=0.45, appear=24, rain=0.6)])   # Bigger cloud.
S("dessert", at(26), "kitchen", [A("mom", *OPP, -10, "angryTalk", clips=[("handUpQuick", 28)], talk=False)],
  close(OPP[0], OPP[1], side=-0.6, dist=8.0, ty=4.4, push=0.08), vfx=[TABLE(cake=True)])   # Then Mom said, no dessert.
S("thunder", at(31), "kitchen", [A("bro", *BRO, 10, "scream", talk=False)],
  close(BRO[0], BRO[1], side=0.4, dist=10.0, ty=6.2, h=5.6, push=0.05, shake=RUMBLE(0, 30)), vfx=[TABLE(), CLOUD(BRO[0], BRO[1], 4.2, dy=1.0, dark=0.8, appear=31, pour=31, rain=1.0)])   # Thunder.
S("soaked", at(32), "kitchen", [A("bro", *BRO, 10, "worried", faces=[(33, "blank")], talk=False)],
  med(BRO[0], BRO[1], side=0.8, dist=11.5, ty=5.0, h=5.2, push=0.1), vfx=[TABLE(), CLOUD(BRO[0], BRO[1], 4.2, dy=1.0, dark=0.8, pour=31, rain=1.0)])   # He was soaked.
S("grandpa", at(35), "kitchen", [A("grandpa", *OPP, -15, "dotSmile", faces=[(40, "smug")], clips=[("handUpQuick", 40)], talk=False), A("bro", *BRO, 15, "angryFrown", faces=[(41, "hollowShock")], talk=False)],
  cam([0, 3.8, -6], [0.6, 5.4, 3.8], push=0.12), vfx=[TABLE(), CLOUD(BRO[0], BRO[1], 2.6, dy=0.1, dark=0.45, rain=0.6)])   # So Grandpa played him, and lost on purpose.
S("vanished", at(43), "kitchen", [A("bro", *BRO, 10, "hollowShock", faces=[(45, "bigHappy")], clips=[("armsUp", 46)], talk=False)],
  close(BRO[0], BRO[1], side=0.6, dist=8.6, ty=5.4, h=5.4, push=0.05), vfx=[TABLE(), CLOUD(BRO[0], BRO[1], 2.6, dy=0.1, dark=0.45, rain=0.6, vanish=45)])   # The cloud just vanished.
S("you", at(47), "kitchen", [A("bro", *BRO, 4, "smug", clips=[("handUpQuick", 49)])], close(BRO[0], BRO[1], dist=7.6, push=0.05), vfx=[TABLE()])   # What makes your cloud go away?

story = {"audio": "audio/cloud.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
