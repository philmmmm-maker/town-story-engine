"""Writes story.json for 'Bedtime Fireflies'. usage: python3 projects/bedtime_fireflies/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
def FLY(x, y, z, f, s=1.0, seed=0):
    """a firefly: a glowing yellow light with a tiny dark body, drifting gently from frame f"""
    r = random.Random(seed); v = [r.uniform(-0.3, 0.3), r.uniform(-0.1, 0.25), 0]
    k = dict(appear=f, start=f, vel=v)
    return [dict(shape="ball", pos=[x, y, z], size=[0.4 * s] * 3, color="#fff27a", glow=2.2, **k),
            dict(shape="box", pos=[x, y + 0.24 * s, z], size=[0.16 * s, 0.2 * s, 0.16 * s], color="#2a2a2a", **k)]
def GLOW(seed, f0, f1, n=120):
    r = random.Random(seed); out = []
    for i in range(n):
        x, y, z = r.uniform(-14, 14), r.uniform(1.5, 12), r.uniform(-34, -4)
        if abs(x) < 1.8 and z > -9 and y < 6: continue
        out += FLY(x, y, z, r.randint(f0, f1), r.uniform(0.8, 1.4), i)
    return out
TWINK = lambda f, g=-6: SND(f, "pop_c", g)
MANUAL_SFX.update({0: [TWINK(fd(0, 13), -3)], 18: [TWINK(fd(18, 26))], 28: [TWINK(fd(28, 32)), TWINK(fd(28, 32) + 7, -8)], 34: [SND(fd(34, 40), "riser", -2)],
                   46: [SND(fd(46, 50), "whoosh_air", -2)] + [TWINK(fd(46, 50) + 5 * i, -6 - i) for i in range(6)], 55: [TWINK(fd(55, 59), -4)]})
SK = "night"

# 0 HOOK: a firefly lights up over Ash
S("hook", at(0), SK, [A("ash", -0.6, -6, 6, "eyesClosedTalk")], cam([0, 5.2, -6], [1.6, 4.6, 7.5], push=0.1),
  vfx=[props(*FLY(1.6, 7.2, -6.2, fd(0, 13), 1.2))], crowds=TOWN(2, walk=0.2, mood="calm"))
# 18 My brother went to bed on time once. One firefly.
S("bro", at(18), SK, [A("bro", -0.6, -6, 6, "eyesClosedTalk")], cam([0, 5.2, -6], [1.6, 4.6, 7.5], push=0.05),
  vfx=[props(*FLY(1.6, 7.2, -6.2, fd(18, 26), 1.2, 1))])
# 28 Mom did it twice. Two fireflies.
S("mom", at(28), SK, [A("mom", 0, -6, 6, "dotSmile")], cam([0, 5.2, -6], [1.8, 4.6, 8.0], push=0.05),
  vfx=[props(*FLY(-1.6, 7.2, -6.2, fd(28, 32), 1.2, 2), *FLY(1.8, 7.0, -6.4, fd(28, 32) + 7, 1.2, 3))])
# 34 Then Grandma went to bed early every night for a whole year,
S("year", at(34), SK, [A("grandma", 0, -6, 6, "eyesClosedTalk")], cam([0, 4.6, -6], [1.6, 4.8, 7.5], push=0.06),
  vfx=[props(*GLOW(7, 0, 60, 10))], crowds=TOWN(3, walk=0.0, mood="calm"))
# 46 and the whole street glowed like a birthday cake.
S("glow", at(46), SK, [A("grandma", 0, -6, 6, "hollowShock", talk=False)], cam([0, 5.0, -14], [2.0, 4.0, 10.0], push=0.03),
  vfx=[props(*GLOW(1, 0, fd(46, 50), 140))], crowds=TOWN(4, walk=0.0, mood="stunned"))
# 55 Now we never need street lights.
S("lights", at(55), SK, [A("ash", -2.2, -6, 20, "bigHappy", talk=False), A("grandma", 2.2, -6, -20, "laugh", talk=False)], cam([0, 5.0, -8], [0.8, 4.4, 9.0], push=0.04),
  vfx=[props(*GLOW(2, -30, -10, 80))], crowds=TOWN(5, walk=0.0, cheer=0.6))
# 61 Did you go to bed on time?
S("you", at(61), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 62)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05),
  vfx=[props(*FLY(2.2, 6.8, -6.4, -10, 1.1, 9))], crowds=TOWN(3, walk=0.2, mood="calm"))

story = {"audio": "audio/bedtime_fireflies.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
