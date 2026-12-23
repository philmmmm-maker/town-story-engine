"""Writes story.json for 'Wish Lanterns'. usage: python3 projects/wish_lanterns/make_story.py (from the studio folder)"""
import os, math, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
GOLDS = ["#ffc84a", "#ffb02e", "#ffe08a", "#ff9a3a"]
def LANTERN(x, y, z, f, col="#ffc84a", s=1.0, vy=1.6, vx=0.0):
    """a paper sky lantern: glowing body with dark top and bottom rims, rising slowly"""
    k = dict(vel=[vx, vy, 0], start=f, appear=f)
    return [dict(shape="box", pos=[x, y, z], size=[0.9 * s, 1.2 * s, 0.9 * s], color=col, glow=1.4, **k),
            dict(shape="box", pos=[x, y + 0.64 * s, z], size=[1.0 * s, 0.1 * s, 1.0 * s], color="#5a3a20", **k),
            dict(shape="box", pos=[x, y - 0.64 * s, z], size=[0.8 * s, 0.1 * s, 0.8 * s], color="#5a3a20", **k)]
def FLOCK(seed, n, f0, f1, x0, x1, y0, y1, z0, z1, s=1.0, cols=GOLDS):
    r = random.Random(seed); out = []
    for i in range(n): out += LANTERN(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(z0, z1), r.randint(f0, f1), r.choice(cols), s * r.uniform(0.8, 1.2), r.uniform(0.6, 1.4), r.uniform(-0.3, 0.3))
    return out
WISH = lambda x, z, f, col, s=0.8, vy=1.8: LANTERN(x - 1.6, 3.8, z + 0.8, f, col, s, vy, -0.25)
CHIME = lambda f, g=-2: [SND(f, "ding", g), SND(f, "whoosh_air", g - 6)]
MANUAL_SFX.update({0: CHIME(10, 0), 10: [], 16: CHIME(2), 22: [], 28: CHIME(2), 31: [], 39: [SND(0, "riser", -4), SND(fd(39, 42), "crowd_cheer", -6)] + [SND(6 + 6 * i, "pop_soft", -8) for i in range(5)],
                   44: CHIME(fd(44, 47), -4)})

SK = "dusk"
# 0 In this town, every wish turns into a glowing lantern.  HOOK: Ash closes eyes, a lantern lifts from her hands
S("hook", at(0), SK, [A("ash", 0, -6, 6, "eyesClosedTalk", faces=[(4, "bigHappy")], clips=[("presentPlate", -1000)], talk=False)], cam([0, 5.6, -6], [1.4, 4.2, 9.5], push=0.12, rise=3),
  vfx=[props(*WISH(0, -6, 6, "#ffc84a", 1.0, 2.2))], crowds=TOWN(2, walk=0.3))
# 10 My brother wished for a puppy.
S("puppy", at(10), SK, [A("bro", 0, -6, 6, "eyesClosedTalk", clips=[HELD("presentPlate")], talk=False)], med(0, -6, side=1.2, dist=11, ty=4.4, push=0.08), crowds=TOWN(3, walk=0.3))
# 16 Up went a little blue lantern.
S("blue", at(16), SK, [A("bro", 0, -6, 6, "bigHappy", clips=[("pointUp", 17)], talk=False)], cam([0, 6.0, -6], [1.2, 5.0, 8.5], push=0.03, rise=3), vfx=[props(*WISH(0, -6, 0, "#4ac8ff", 0.8, 2.4))])
# 22 Mom wished for one quiet minute.
S("quiet", at(22), SK, [A("mom", 0, -6, 6, "eyesClosedTalk", clips=[HELD("presentPlate")], talk=False)], med(0, -6, side=-1.2, dist=11, ty=4.4, push=0.08), crowds=TOWN(4, walk=0.3))
# 28 Hers was purple.
S("purple", at(28), SK, [A("mom", 0, -6, 6, "dotSmile", talk=False)], cam([0, 6.0, -6], [-1.2, 5.0, 8.5], push=0.03, rise=3), vfx=[props(*WISH(0, -6, 0, "#a64aff", 0.8, 2.4))])
# 31 Then Grandpa wished that everyone would be happy.
S("grandpa", at(31), SK, [A("grandpa", 0, -6, 6, "eyesClosedTalk", clips=[HELD("presentPlate")], talk=False)], med(0, -6, side=1.2, dist=11, ty=4.4, push=0.08),
  vfx=[props(*WISH(0, -6, fd(31, 37), "#ffc84a", 1.0, 1.6))], crowds=TOWN(5, walk=0.0, mood="calm"))
# 39 The whole sky glowed gold.
S("gold", at(39), "night", [], cam([0, 10, -30], [2, 3, 6], push=0.02, fov=60, rise=5), vfx=[props(*FLOCK(6, 40, -20, 20, -18, 18, 2, 18, -45, -15, s=1.4))],
  crowds=TOWN(6, cheer=1.0, walk=0.0, z0=-40, z1=-10))
# 44 What would you wish for?
S("you", at(44), "night", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 46)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05),
  vfx=[props(*FLOCK(7, 10, -40, 0, -10, 10, 9, 16, -32, -22), *WISH(0, -6, fd(44, 47), "#ff7ab0", 0.8, 1.6))], crowds=TOWN(3, walk=0.3))

story = {"audio": "audio/wish_lanterns.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
