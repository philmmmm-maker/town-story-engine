"""Writes story.json for 'Thank-You Butterflies'. usage: python3 projects/thank_butterflies/make_story.py (from the studio folder)"""
import os, math, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
COLS = ["#ff9a2e", "#4ac8ff", "#ff5ab0", "#ffe84a", "#a78bfa", "#4ade80"]
def FLY(x, y, z, f, col="#ff9a2e", s=1.0, v=(1.2, 1.6, 0.4)):
    """a butterfly: dark body, two big upper wings and two small lower wings in a V, flying together"""
    k = dict(vel=list(v), start=f, appear=f)
    out = [dict(shape="box", pos=[x, y, z], size=[0.12 * s, 0.6 * s, 0.12 * s], color="#2a2030", **k)]
    for sd in (-1, 1):
        out.append(dict(shape="box", pos=[x + sd * 0.33 * s, y + 0.12 * s, z], size=[0.56 * s, 0.5 * s, 0.05 * s], color=col, glow=0.4, rotY=sd * 28, rotZ=sd * 12, **k))
        out.append(dict(shape="box", pos=[x + sd * 0.25 * s, y - 0.22 * s, z], size=[0.36 * s, 0.32 * s, 0.05 * s], color=col, glow=0.4, rotY=sd * 28, rotZ=-sd * 15, **k))
    return out
def CLOUD(seed, n, f0, f1, x0, x1, y0, y1, z0, z1, s=1.0):
    r = random.Random(seed); out = []
    for i in range(n): out += FLY(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(z0, z1), r.randint(f0, f1), r.choice(COLS), s * r.uniform(0.8, 1.2), (r.uniform(-1.2, 1.2), r.uniform(0.2, 1.0), r.uniform(-0.5, 0.5)))
    return out
OUT = lambda x, z, f, col, s=1.0, v=(1.4, 1.4, 0.6): FLY(x + 1.0, 5.6, z + 0.6, f, col, s, v)
FLUT = lambda f, g=-2: [SND(f, "pop_soft", g), SND(f + 1, "whoosh_air", g - 6)]
MANUAL_SFX.update({0: FLUT(fd(0, 7) + 4, 0), 13: [], 18: FLUT(2), 21: [], 27: [SND(4, "thud", -8)], 29: [SND(fd(29, 32) + 3 + 3 * i, "pop_soft", -4) for i in range(10)],
                   36: [SND(0, "whoosh_air", -2), SND(fd(36, 39), "crowd_cheer", -6)], 44: FLUT(fd(44, 47) + 2)})

SK = "street"
# 0 In this town, every time you say thank you, a butterfly flies out.  HOOK: Ash says thanks, a butterfly pops out
S("hook", at(0), SK, [A("ash", 0, -6, 6, "bigHappy", faces=[(4, "neutralTalk")], clips=[("wave", 1)])], cam([0, 5.4, -6], [1.4, 4.4, 9.5], push=0.12, rise=2),
  vfx=[props(*OUT(0, -6, fd(0, 7) + 4, "#ff9a2e", 1.3), *OUT(0, -6, fd(0, 7) + 14, "#4ac8ff", 1.0, (-1.4, 1.6, 0.5)))], crowds=TOWN(2, walk=0.3))
# 13 Mom thanked the bus driver.
S("bus", at(13), SK, [A("mom", 0, -6, 6, "bigHappy", clips=[("wave", 14)])], med(0, -6, side=-1.2, dist=11, ty=4.4, push=0.08), crowds=TOWN(3, walk=0.3))
# 18 One orange butterfly!
S("orange", at(18), SK, [A("mom", 0, -6, 6, "laugh", talk=False)], cam([0, 5.8, -6], [-1.0, 4.8, 7.5], push=0.03, rise=2), vfx=[props(*OUT(0, -6, 0, "#ff9a2e", 1.4, (1.0, 1.0, 0.4)))])
# 21 My brother forgot to say it.
S("forgot", at(21), SK, [A("bro", 0, -6, 6, "smug", clips=[("shrugOut", 23)])], med(0, -6, side=1.2, dist=11, ty=4.4, push=0.08), crowds=TOWN(4, walk=0.3))
# 27 No butterfly.
S("none", at(27), SK, [A("bro", 0, -6, 6, "blank", talk=False)], cam([0, 5.2, -6], [0.8, 4.8, 7], push=0.03))
# 29 So he said thank you ten times.
S("ten", at(29), SK, [A("bro", 0, -6, 6, "neutralTalk", faces=[(35, "bigHappy")])], cam([0, 6.0, -6], [1.2, 4.8, 9], push=0.04, rise=2),
  vfx=[props(*[p for i in range(10) for p in OUT(0, -6, fd(29, 32) + 3 + 3 * i, COLS[i % 6], 0.9, (random.Random(i).uniform(-2, 2), 1.4, 0.5))])])
# 36 The whole street turned into a butterfly garden.
S("garden", at(36), SK, [], wide(0, -18, side=6, dist=22, h=12, ty=6, push=0.05), vfx=[props(*CLOUD(6, 45, -30, 20, -14, 14, 2, 12, -36, -6, s=1.4))], crowds=TOWN(6, cheer=0.8, walk=0.0, z0=-40, z1=-14))
# 44 Who will you thank today?
S("you", at(44), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 46)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05),
  vfx=[props(*CLOUD(7, 8, -40, 0, -8, 8, 7, 12, -20, -10), *OUT(0, -6, fd(44, 47) + 2, "#ff5ab0", 1.0))], crowds=TOWN(3, walk=0.3))

story = {"audio": "audio/thank_butterflies.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
