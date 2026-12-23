"""Writes story.json for 'Hum Notes'. usage: python3 projects/hum_notes/make_story.py (from the studio folder)"""
import os, math, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
COLS = ["#ff5a7a", "#ffb02e", "#ffe84a", "#4ade80", "#4ac8ff", "#a78bfa"]
def NOTE(x, y, z, f, col="#ffe84a", s=1.0, vy=2.0, vx=0.0, vz=0.0):
    """a music note: round head, stem and a little flag, floating together"""
    v = [vx, vy, vz]; k = dict(color=col, glow=0.5, vel=v, start=f, appear=f)
    return [dict(shape="ball", pos=[x, y, z], size=[0.62 * s, 0.46 * s, 0.32 * s], **k),
            dict(shape="box", pos=[x + 0.26 * s, y + 0.5 * s, z], size=[0.1 * s, 1.0 * s, 0.1 * s], **k),
            dict(shape="box", pos=[x + 0.45 * s, y + 0.88 * s, z], size=[0.38 * s, 0.14 * s, 0.1 * s], rotZ=-25, **k)]
def HUM(x, z, f0, n=4, gap=8, s=1.0, seed=0, y=5.6, vy=2.0):
    """notes popping out of a head one after another, drifting a bit left/right"""
    r = random.Random(seed); out = []
    for i in range(n): out += NOTE(x + r.uniform(-0.3, 0.3), y, z, f0 + i * gap, r.choice(COLS), s, vy, r.uniform(-0.7, 0.7), r.uniform(-0.2, 0.2))
    return out
def CLOUD(seed, n, x0, x1, y0, y1, z0, z1, f0=0, f1=0, s=1.0):
    r = random.Random(seed); out = []
    for i in range(n): out += NOTE(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(z0, z1), r.randint(f0, f1), r.choice(COLS), s * r.uniform(0.8, 1.2), r.uniform(0.4, 1.0), r.uniform(-0.3, 0.3))
    return out
POPS = lambda f0, n, gap=8, t="pop_soft", g=-2: [SND(f0 + i * gap, t, g) for i in range(n)]
MANUAL_SFX.update({0: POPS(2, 4, 6, "pop_b"), 6: POPS(0, 3, 9), 13: POPS(4, 4, 8), 18: [SND(2, "whoosh_air")] + POPS(4, 3, 10),
                   24: POPS(2, 6, 4, "pop_c", 0), 29: [SND(fd(29, 31) + 6, "thud", 2)], 36: POPS(fd(36, 38) + 2, 2, 20, "pop_b"),
                   43: [SND(0, "whoosh_air"), SND(fd(43, 46), "ding")], 47: [SND(fd(47, 50), "crowd_cheer", -4)] + POPS(6, 6, 5), 52: [SND(fd(52, 56), "pop_b")]})

SK = "street"
# 0 In this town, when you hum,  HOOK: notes pop straight out of Ash's head
S("hook", at(0), SK, [A("ash", 0, -6, 6, "eyesClosedTalk", clips=[("armsUp", -1000)], talk=False)], cam([0, 6.5, -6], [1.4, 4.0, 9], push=0.12, rise=2),
  vfx=[props(*HUM(0, -6, 1, n=6, gap=5, seed=1, vy=3.0))], crowds=TOWN(2, walk=0.3))
# 6 music notes float out of your head.
S("rule", at(6), SK, [A("ash", 0, -6, 6, "dotSmile", talk=False)], cam([0, 7, -6], [1.5, 6.5, 8], push=0.03, rise=4), vfx=[props(*HUM(0, -6, 0, n=4, gap=9, seed=2, vy=2.2))], crowds=TOWN(3, walk=0.3))
# 13 Mom hums while she cooks.
S("cook", at(13), "kitchen", [A("mom", -4, -2.5, 20, "eyesClosedTalk", clips=[HELD("presentPlate")], talk=False)], cam([-3, 4.4, -2.5], [4, 5.0, 7], push=0.1),
  vfx=[props(*HUM(-4, -2.5, 4, n=4, gap=8, seed=3, vy=1.6))])
# 18 The kitchen fills up with notes.
S("fill", at(18), "kitchen", [A("mom", -4, -2.5, 20, "bigHappy", clips=[("armsUp", 20)], talk=False)], cam([-3, 5.5, -2.5], [5, 6.5, 10], push=0.04, fov=55),
  vfx=[props(*CLOUD(4, 22, -9, 3, 3.5, 9, -6, 0, 0, 30), *HUM(-4, -2.5, 0, n=4, gap=10, seed=5, vy=1.6))])
# 24 My brother hummed so loud,
S("loud", at(24), SK, [A("bro", 0, -6, 6, "scream", talk=False)], cam([0, 5.5, -6], [1.2, 4.2, 8], push=0.1, shake=RUMBLE(0, 30)),
  vfx=[props(*HUM(0, -6, 0, n=8, gap=4, s=1.3, seed=6, vy=5.0))], crowds=TOWN(4, walk=0.0, mood="stunned"))
# 29 the notes bonked him on the nose.
BF = fd(29, 31) + 6
S("bonk", at(29), SK, [A("bro", 0, -6, 6, "worried", faces=[(31, "hollowShock")], talk=False)], cam([0, 5.2, -6], [0.8, 4.6, 7], push=0.06, shake=IMPACT(BF)),
  vfx=[props(*NOTE(0.1, 12, -5.0, 0, "#ff5a7a", 1.4, vy=-(12 - 4.9) / (BF / 30)))])
# 36 Then Grandpa hummed a really low song.
S("low", at(36), SK, [A("grandpa", 0, -6, 6, "eyesClosedTalk", talk=False)], med(0, -6, side=1.2, dist=13, ty=4.6, push=0.05),
  vfx=[props(*HUM(0, -6, fd(36, 38), n=2, gap=20, s=2.0, seed=7, vy=1.0))], crowds=TOWN(5, walk=0.3))
# 43 His notes were huge!
S("huge", at(43), SK, [A("grandpa", 0, -6, 6, "smug", talk=False)], cam([0, 7.5, -6.5], [3, 4.6, 16], push=0.04, rise=2),
  vfx=[props(*NOTE(-1.5, 7.5, -6.5, 0, "#4ac8ff", 3.2, vy=0.8), *NOTE(2.5, 6.0, -7.5, 0, "#ffb02e", 2.6, vy=1.0), *NOTE(0.5, 5.8, -6, 6, "#a78bfa", 3.6, vy=1.3))])
# 47 The whole street hummed along.
S("street", at(47), SK, [], wide(0, -20, side=6, dist=24, h=11, ty=7, push=0.05),
  vfx=[props(*CLOUD(8, 34, -14, 14, 6, 14, -40, -10, 0, 30, s=1.4))], crowds=TOWN(7, cheer=0.6, walk=0.0, z0=-45, z1=-8))
# 52 What song would you hum?
S("you", at(52), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 54)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05),
  vfx=[props(*HUM(0, -6, 0, n=3, gap=12, seed=9, vy=1.8))], crowds=TOWN(3, walk=0.3))

story = {"audio": "audio/hum_notes.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
