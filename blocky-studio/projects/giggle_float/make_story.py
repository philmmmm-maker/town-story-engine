"""Writes story.json for 'Giggle Float'. usage: python3 projects/giggle_float/make_story.py (from the studio folder)"""
import os, math, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
PHONE = lambda x, y, z: [dict(shape="box", pos=[x, y, z], size=[0.6, 1.0, 0.08], color="#1a1a22"), dict(shape="box", pos=[x, y, z + 0.05], size=[0.5, 0.85, 0.02], color="#7ad0ff", glow=1.0)]
ROOF = lambda x, y, z: [dict(shape="box", pos=[x, y, z], size=[5.0, 0.5, 4.0], color="#b83a32"), dict(shape="box", pos=[x - 2.3, y / 2, z - 1.6], size=[0.3, y, 0.3], color="#6a4a32"),
                        dict(shape="box", pos=[x + 2.3, y / 2, z - 1.6], size=[0.3, y, 0.3], color="#6a4a32")]
BUMP = 36; RY = 5.3 + 2.0 + 2.4 * BUMP / 30 + 0.25
MANUAL_SFX.update({0: [SND(4, "whoosh_air", -2)], 8: [SND(fd(8, 10), "pop_c", -4)], 15: [SND(BUMP, "thud", 2)], 22: [SND(fd(22, 23), "whoosh_air", -4)], 28: [SND(0, "whoosh_quick", -2)],
                   33: [SND(fd(33, 39) + 4, "crowd_cheer", -4)], 40: [SND(0, "riser", -2)] + [SND(6 + 6 * i, "whoosh_air", -8) for i in range(4)], 46: []})

SK = "street"
# 0 In this town, when you giggle, you float.  HOOK: Ash giggles and drifts off the ground
S("hook", at(0), SK, [A("ash", 0, -6, 6, "laugh", clips=[("armsUp", -1000)], talk=False, lift=[0, 2.6, 4])], cam([0, 6.5, -6], [1.4, 5.0, 11], push=0.08, rise=2.5), crowds=TOWN(2, walk=0.0, mood="stunned"))
# 8 My brother giggled at a funny video.
S("video", at(8), SK, [A("bro", 0, -6, 6, "laugh", clips=[HELD("presentPlate")], talk=False, lift=[0, 0.8, fd(8, 10)])], med(0, -6, side=1.2, dist=11, ty=4.6, push=0.06, rise=1),
  vfx=[props(*PHONE(0, 3.2, -4.9))], crowds=TOWN(3, walk=0.3))
# 15 He bumped his head on a roof!
S("roof", at(15), SK, [A("bro", 0, -6, 6, "laugh", faces=[(17, "hollowShock")], clips=[HELD("presentPlate")], talk=False, lift=[2.0, 2.4, 0])], cam([0, 8.5, -6], [2.5, 6.0, 13], push=0.03, shake=IMPACT(BUMP)),
  vfx=[props(*ROOF(0, RY, -6.5))])
# 22 Mom giggled at Dad's silly dance.
S("dance", at(22), SK, [A("grandma", 1.5, -6, -20, "bigHappy", clips=[("cheerLoop", -1000)], talk=False), A("mom", -1.6, -6, 30, "laugh", talk=False, lift=[0, 1.2, 8])],
  cam([0, 6, -6], [0, 5.0, 13], push=0.05), crowds=TOWN(4, walk=0.3))
# 28 She floated right over him.
S("over", at(28), SK, [A("grandma", 1.5, -6, -20, "hollowShock", clips=[("cheerLoop", -1000)], talk=False), A("mom", -1.0, -6.2, 30, "laugh", talk=False, lift=[4.0, 1.5, 0])],
  cam([0, 8.5, -6], [-2, 5.5, 15], push=0.03, rise=2))
# 33 Then Grandpa told the funniest joke ever.
S("joke", at(33), SK, [A("grandpa", 0, -6, 6, "bigHappy")], med(0, -6, side=1.2, dist=12, ty=4.6, push=0.08), crowds=TOWN(5, cheer=0.8, walk=0.0, z0=-40, z1=-14))
# 40 Everybody floated up into the clouds.
CAST = [("ash", -3.5, -7, 3.0, 4.6), ("bro", -1.2, -5.5, 4.0, 5.2), ("grandpa", 1.0, -6.5, 2.0, 4.0), ("mom", 3.2, -7.5, 4.5, 4.8), ("grandma", -5.5, -9, 2.5, 5.6), ("teacher", 5.2, -9.5, 3.5, 4.2)]
S("clouds", at(40), SK, [A(n, x, z, 6, "laugh", clips=[("armsUp", -1000)], talk=False, lift=[y0, rt, 0]) for n, x, z, y0, rt in CAST], cam([0, 13, -7], [0, 9, 22], push=0.02, rise=7),
  vfx=[cloud(-6, -10, kind="mid", pos=[-6, 20, -14], dark=0.0, size=7, rain=0.0), cloud(7, -12, kind="mid", pos=[7, 22, -16], dark=0.0, size=8, rain=0.0)])
# 46 Who makes you giggle?
S("you", at(46), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 48)], lift=[0.6, 0.3, 0])], med(0, -6, side=1.2, dist=12, ty=5.0, push=0.05), crowds=TOWN(3, walk=0.3))

story = {"audio": "audio/giggle_float.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
