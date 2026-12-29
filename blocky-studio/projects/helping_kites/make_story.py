"""Writes story.json for 'Helping Kites'. usage: python3 projects/helping_kites/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
KC = [("#e8403a", "#f5d63a"), ("#3a8ae8", "#f4f4ee"), ("#4cc45a", "#f06ab0"), ("#9a5ae0", "#f5a623"), ("#f5a623", "#3a8ae8")]
def KITE(x, y, z, f, s=1.0, col=0, vel=(0.5, 2.6, 0), tilt=0):
    """a diamond kite facing the camera with a bow tail; it appears at frame f and drifts up"""
    a, b = KC[col % len(KC)]
    k = dict(appear=f, start=f, vel=list(vel))
    out = [dict(shape="box", pos=[x, y, z], size=[1.3 * s, 1.3 * s, 0.06], color=a, rotZ=45 + tilt, **k),
           dict(shape="box", pos=[x, y, z + 0.05], size=[0.08 * s, 1.84 * s, 0.04], color=b, rotZ=tilt, **k),
           dict(shape="box", pos=[x, y, z + 0.05], size=[1.84 * s, 0.08 * s, 0.04], color=b, rotZ=tilt, **k)]
    for i in range(4):
        out.append(dict(shape="box", pos=[x + 0.12 * s * (i % 2), y - (1.2 + 0.45 * i) * s, z], size=[0.3 * s, 0.16 * s, 0.05], color=b if i % 2 else a, rotZ=30 * (1 if i % 2 else -1), **k))
    return out
def SKY(seed, f0, f1, n=40):
    r = random.Random(seed)
    out = []
    for i in range(n):
        out += KITE(r.uniform(-14, 14), r.uniform(7, 22), r.uniform(-30, -10), r.randint(f0, f1), r.uniform(1.0, 2.0), r.randrange(5), (r.uniform(-0.4, 0.4), r.uniform(0.3, 0.8), 0), r.uniform(-12, 12))
    return out
WHOOSH = lambda f, g=-6: SND(f, "whoosh_air", g)
SK = "street"
BAGS = [dict(shape="box", pos=[-1.5, 2.4, -4.6], size=[0.9, 1.1, 0.6], color="#c8a878"), dict(shape="box", pos=[-1.5, 3.0, -4.6], size=[0.3, 0.4, 0.3], color="#e8403a"),
        dict(shape="box", pos=[-1.7, 3.0, -4.5], size=[0.25, 0.5, 0.25], color="#4cc45a")]
MANUAL_SFX.update({0: [WHOOSH(fd(0, 9), -2)], 15: [WHOOSH(fd(15, 22), -2)], 24: [WHOOSH(fd(24, 32), -2), WHOOSH(fd(24, 32) + 8, -4)],
                   34: [SND(fd(34, 40), "riser", -2)], 42: [SND(fd(42, 44), "whoosh_air", 0), SND(fd(42, 46), "pop_c", -3)], 49: [SND(fd(49, 53), "pop_soft", -2)]})

# 0 HOOK: a kite flies up beside Ash
S("hook", at(0), SK, [A("ash", -0.6, -6, 6, "bigHappy", clips=[("pointUp", 10)])], cam([0, 5.0, -6], [1.6, 4.4, 7.5], push=0.1),
  vfx=[props(*KITE(1.8, 3.6, -5.2, fd(0, 9), 1.0))], crowds=TOWN(2, walk=0.2))
# 15 My brother helped Mom carry the groceries. One kite.
S("groceries", at(15), SK, [A("bro", -1.6, -6, 15, "dotSmile", clips=[HELD("presentPlate")]), A("mom", 1.8, -6.4, -15, "bigHappy", talk=False)],
  cam([0, 4.6, -6], [0.8, 4.6, 9.0], push=0.05), vfx=[props(*BAGS, *KITE(-1.6, 6.2, -5.6, fd(15, 22), 1.0, 1))])
# 24 Mom helped a lost kid find his dad. Two kites.
S("lost", at(24), SK, [A("mom", -1.8, -6, 15, "dotSmile", clips=[("pointUp", 29)]), A("ash", 1.6, -6.2, -15, "laugh", talk=False)],
  cam([0, 4.6, -6], [0.8, 4.6, 9.0], push=0.05), vfx=[props(*KITE(-1.8, 6.4, -5.8, fd(24, 32), 1.0, 2), *KITE(1.4, 6.2, -6.0, fd(24, 32) + 8, 1.0, 3, (-0.5, 2.6, 0)))])
# 34 Then Grandma helped everybody on the whole street,
S("everybody", at(34), SK, [A("grandma", 0, -6, 6, "bigHappy", clips=[("wave", 36)])], cam([0, 4.2, -6], [1.6, 4.6, 7.5], push=0.06), crowds=TOWN(4, walk=0.4, cheer=0.3))
# 42 and the sky was full of kites.
S("sky", at(42), SK, [A("grandma", 0, -6, 6, "hollowShock", clips=[("pointUp", 43)], talk=False)], cam([0, 8.0, -14], [2.0, 3.6, 12.0], push=0.03),
  vfx=[props(*SKY(1, 0, fd(42, 46), 45))])
# 49 Now the whole town comes to watch.
S("watch", at(49), SK, [A("ash", -2.2, -6, 20, "bigHappy", clips=[("pointUp", 50)], talk=False), A("grandpa", 2.2, -6, -20, "laugh", talk=False)],
  cam([0, 5.0, -6], [0.8, 4.4, 9.0], push=0.04), vfx=[props(*SKY(2, -40, -10, 30))], crowds=TOWN(5, cheer=1.0, walk=0.0))
# 56 Who did you help today?
S("you", at(56), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 57)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05),
  vfx=[props(*KITE(2.4, 7.0, -6.5, -30, 0.9, 4, (0.2, 0.4, 0)))], crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/helping_kites.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
