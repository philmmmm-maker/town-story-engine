"""Writes story.json for 'Veggie Rockets'. usage: python3 projects/veggie_rockets/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
RC = ["#e8403a", "#3a8ae8", "#4cc45a", "#f5a623", "#9a5ae0"]
def ROCKET(x, z, f, s=1.0, col=0, speed=9.0, y=0.0):
    """a little rocket that sits at height y and blasts straight up from frame f, with a glowing flame under it"""
    c = RC[col % len(RC)]; k = dict(appear=f - 8, start=f, vel=[0, speed, 0])
    return [dict(shape="cyl", pos=[x, y + 1.0 * s, z], size=[0.6 * s, 1.6 * s, 0.6 * s], color="#f4f4f0", **k),
            dict(shape="cyl", pos=[x, y + 2.0 * s, z], size=[0.4 * s, 0.4 * s, 0.4 * s], color=c, **k),
            dict(shape="ball", pos=[x, y + 2.25 * s, z], size=[0.3 * s, 0.4 * s, 0.3 * s], color=c, **k),
            dict(shape="box", pos=[x - 0.38 * s, y + 0.4 * s, z], size=[0.2 * s, 0.6 * s, 0.1 * s], color=c, **k),
            dict(shape="box", pos=[x + 0.38 * s, y + 0.4 * s, z], size=[0.2 * s, 0.6 * s, 0.1 * s], color=c, **k),
            dict(shape="ball", pos=[x, y + 1.25 * s, z + 0.31 * s], size=[0.22 * s, 0.22 * s, 0.06 * s], color="#9ad0f0", **k),
            dict(shape="ball", pos=[x, y - 0.1 * s, z], size=[0.45 * s, 0.7 * s, 0.45 * s], color="#ffb020", glow=1.2, appear=f, start=f, vel=[0, speed, 0])]
def BURST(x, y, z, f, col=0, n=14, sp=5.0):
    c = RC[col % len(RC)]
    return [dict(shape="ball", pos=[x, y, z], size=[0.35] * 3, color=c, glow=1.0, appear=f, start=f,
                 vel=[sp * math.cos(2 * math.pi * i / n), sp * math.sin(2 * math.pi * i / n), 0]) for i in range(n)]
def SHOW(seed, f0, f1, n=14):
    r = random.Random(seed); out = []
    for i in range(n):
        f = r.randint(f0, f1)
        out += BURST(r.uniform(-12, 12), r.uniform(10, 22), r.uniform(-30, -16), f, r.randrange(5), 14, r.uniform(4, 7))
    for i in range(10):
        out += ROCKET(r.uniform(-8, 8), r.uniform(-16, -8), r.randint(f0 - 20, f0), r.uniform(0.9, 1.3), r.randrange(5), r.uniform(10, 14))
    return out
CARROT = [dict(shape="cyl", pos=[-1.4, 3.0, -4.6], size=[0.35, 1.1, 0.35], color="#f5862a", rotZ=-30), dict(shape="box", pos=[-1.1, 3.6, -4.6], size=[0.3, 0.4, 0.1], color="#4cc45a")]
BROC = [dict(shape="cyl", pos=[-1.4, 2.9, -4.6], size=[0.25, 0.7, 0.25], color="#8ad04a"), dict(shape="ball", pos=[-1.4, 3.45, -4.6], size=[0.8, 0.6, 0.8], color="#3a9a3a")]
SALAD = [dict(shape="cyl", pos=[0, 2.2, -4.4], size=[2.2, 0.6, 1.4], color="#f4f4ee")] + [dict(shape="ball", pos=[-0.7 + 0.35 * i, 2.6, -4.4], size=[0.5, 0.4, 0.5], color=["#4cc45a", "#e8403a", "#8ad04a", "#f5862a", "#3a9a3a"][i]) for i in range(5)]
ZOOM = lambda f, g=-3: SND(f, "whoosh_air", g)
MANUAL_SFX.update({0: [ZOOM(fd(0, 10), 0)], 15: [ZOOM(fd(15, 20))], 22: [ZOOM(fd(22, 26)), ZOOM(fd(22, 26) + 8, -5)], 28: [SND(fd(28, 33), "riser", -2)],
                   34: [ZOOM(0, 0)] + [SND(fd(34, 41) + 6 * i, "pop_c", -3 - i) for i in range(6)], 45: [SND(fd(45, 47), "pop_soft", -2)]})
SK = "street"

# 0 HOOK: a rocket blasts off behind Ash
S("hook", at(0), SK, [A("ash", -0.6, -6, 6, "bigHappy")], cam([0, 5.0, -6], [1.6, 4.4, 8.0], push=0.1),
  vfx=[props(*ROCKET(2.4, -7.5, fd(0, 10), 1.2))], crowds=TOWN(2, walk=0.2))
# 15 My brother ate one carrot. One rocket.
S("carrot", at(15), SK, [A("bro", -0.6, -6, 6, "dotSmile", clips=[HELD("presentPlate")])], cam([0, 5.0, -6], [1.6, 4.4, 8.0], push=0.05),
  vfx=[props(*CARROT, *ROCKET(2.4, -7.5, fd(15, 20), 1.2, 1))])
# 22 Mom ate some broccoli. Two rockets.
S("broccoli", at(22), SK, [A("mom", 0, -6, 6, "dotSmile", clips=[HELD("presentPlate")])], cam([0, 5.0, -6], [1.8, 4.4, 8.5], push=0.05),
  vfx=[props(*BROC, *ROCKET(-2.6, -7.5, fd(22, 26), 1.2, 2), *ROCKET(2.6, -7.5, fd(22, 26) + 8, 1.2, 3))])
# 28 Then Grandpa ate a giant salad,
S("salad", at(28), SK, [A("grandpa", 0, -6, 6, "laugh", clips=[HELD("presentPlate")])], cam([0, 4.4, -6], [1.6, 4.6, 7.5], push=0.06), vfx=[props(*SALAD)])
# 34 and so many rockets launched that the sky turned into fireworks.
S("fireworks", at(34), SK, [A("grandpa", 0, -6, 6, "hollowShock", clips=[("pointUp", 37)], talk=False)], cam([0, 7.4, -14], [2.4, 3.0, 13.0], push=0.03),
  vfx=[props(*SHOW(1, fd(34, 38), fd(34, 44) + 15, 16))])
# 45 Now everybody wants seconds.
S("seconds", at(45), SK, [A("ash", -2.2, -6, 20, "bigHappy", clips=[HELD("presentPlate")], talk=False), A("bro", 2.2, -6, -20, "laugh", clips=[HELD("presentPlate")], talk=False)],
  cam([0, 4.4, -6], [0.8, 4.6, 9.0], push=0.04), vfx=[props(*SHOW(2, -10, 40, 6))], crowds=TOWN(5, cheer=1.0, walk=0.0))
# 49 What's your favorite vegetable?
S("you", at(49), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 50)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/veggie_rockets.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
