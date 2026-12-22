"""Writes story.json for 'Big Broccoli'. usage: python3 projects/broccoli/make_story.py (from the studio folder)"""
import os, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

GREENS = ["#2f7a2a", "#3a8a32", "#2a6a26", "#46963a"]
def BROC(x, y, z, s=1.0, appear=None):
    """a broccoli of size s standing on height y"""
    k = {} if appear is None else dict(appear=appear)
    it = [dict(shape="cyl", pos=[x, y + 0.45 * s, z], size=[0.22 * s, 0.9 * s, 0.32 * s], color="#9ac86a", **k)]
    for i, (dx, dy, dz, r) in enumerate([(0, 1.25, 0, 0.55), (-0.42, 1.05, 0.1, 0.42), (0.42, 1.05, -0.05, 0.42), (0.05, 1.05, 0.42, 0.42), (-0.05, 1.05, -0.42, 0.42), (0.3, 1.35, 0.3, 0.35), (-0.3, 1.35, -0.25, 0.35)]):
        it.append(dict(shape="ball", pos=[x + dx * s, y + dy * s, z + dz * s], size=[2 * r * s] * 3, color=GREENS[i % 4], **k))
    return it
PLATE = [dict(shape="cyl", pos=[1.8, 3.0, -3.6], size=[1.0, 0.08], color="#f6f2ea")]
POT = [dict(shape="cyl", pos=[2.6, 1.4, -5.5], size=[1.6, 2.8, 1.4], color="#5a5a62"), dict(shape="cyl", pos=[2.6, 2.75, -5.5], size=[1.45, 0.1], color="#6aa83a"),
       dict(shape="box", pos=[1.0, 2.4, -5.5], size=[0.5, 0.2, 0.3], color="#3a3a40"), dict(shape="box", pos=[4.2, 2.4, -5.5], size=[0.5, 0.2, 0.3], color="#3a3a40")]
POP = lambda *fs, g=2: [{"type": "pop", "at": f / 30, "gain": g} for f in fs]
T = lambda *items: [props(*DINNER(0, -3.6, dish=False), *PLATE, *items)]
MANUAL_SFX.update({0: POP(4, 14, 24), 9: POP(25), 17: POP(2, g=4), 23: POP(6, g=6), 34: [{"type": "riser", "at": 0.0, "gain": -4}], 41: [{"type": "crowd_cheer", "at": 0.3, "dur": "shot", "gain": -10}]})

# 0 In this town, every time you complain about dinner,   HOOK: the broccoli on his plate pops bigger and bigger
S("hook", at(0), "kitchen", [A("bro", -2.0, -6, 5, "hollowShock", clips=[("armsUp", 24)], talk=False)], med(0.0, -5, side=-1, dist=14, ty=4.6, push=0.15, shake=IMPACT(24)),
  vfx=T(*BROC(1.8, 3.05, -3.6, 0.6), *BROC(1.8, 3.05, -3.6, 1.1, 14), *BROC(1.8, 3.05, -3.6, 1.9, 24)))
# 9 your broccoli gets bigger.
S("rule", at(9), "kitchen", [A("ash", 0, -6.5, 5, "worried", talk=False)], cam([1.3, 3.6, -3.6], [2.4, 5.2, 3.5], push=0.06), vfx=T(*BROC(1.8, 3.05, -3.6, 0.6), *BROC(1.8, 3.05, -3.6, 1.0, 25)))
# 13 My brother said yuck.
S("yuck", at(13), "kitchen", [A("bro", -2.0, -6, 5, "disgust")], med(0.2, -5, side=1.5, dist=11, ty=4.6, push=0.08), vfx=T(*BROC(1.8, 3.05, -3.6, 0.6)))
# 17 It doubled.
S("double", at(17), "kitchen", [A("bro", -2.0, -6, 5, "hollowShock", talk=False)], med(0.2, -5, side=-1.5, dist=12, ty=4.6, push=0.05, shake=IMPACT(2)), vfx=T(*BROC(1.8, 3.05, -3.6, 0.6), *BROC(1.8, 3.05, -3.6, 1.2, 2)))
# 19 He said it's gross.
S("gross", at(19), "kitchen", [A("bro", -2.0, -6, 5, "disgust", clips=[("pointUp", 20)])], med(0.2, -5, side=1.5, dist=12, ty=4.8, push=0.06), vfx=T(*BROC(1.8, 3.05, -3.6, 1.2)))
# 23 It got even bigger.
S("bigger", at(23), "kitchen", [A("bro", -2.0, -6, 5, "hollowShock", talk=False)], med(0.2, -5, side=1.5, dist=14, ty=5.4, push=0.05, shake=IMPACT(6)), vfx=T(*BROC(1.8, 3.05, -3.6, 1.2), *BROC(1.8, 3.05, -3.6, 2.3, 6)))
# 27 Then he said I'm not eating this.
S("noteat", at(27), "kitchen", [A("bro", -2.2, -6, 15, "angryTalk", clips=[("armsUp", 30)])], med(-0.8, -5, side=-1.5, dist=14, ty=5.4, push=0.06), vfx=T(*BROC(1.8, 3.05, -3.6, 2.3)))
# 34 The broccoli was taller than the house.
S("house", at(34), "street", [A("bro", -3, -6, 20, "hollowShock", clips=[("armsUp", 2)], talk=False)], cam([2, 9, -16], [-6, 6, 14], push=0.06, shake=RUMBLE(0, 40)),
  vfx=[props(*BROC(5, 0, -18, 12, 0))], crowds=SIDES(4, walk=0.0, mood="stunned"))
# 41 Grandma made soup for the whole town.
S("soup", at(41), "plaza", [A("grandma", -0.8, -5, 15, "bigHappy", clips=[("presentPlate", 43)])], med(0.8, -5, side=1.5, dist=14, ty=4.0, push=0.06),
  vfx=[props(*POT), STEAM((2.6, 3.0, -5.5), 12, 6)], crowds=[crowd((-14, 14, -26, -12), 60, cheer=0.6, seed=7, mood="cheer")])
# 48 What food do you complain about?
S("you", at(48), "street", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 49)])], med(0, -6, side=1.2, dist=12, ty=4.8, push=0.05), vfx=[props(*BROC(1.8, 0, -5.0, 1.2, 20))], crowds=TOWN(3, walk=0.3))

story = {"audio": "audio/broccoli.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
