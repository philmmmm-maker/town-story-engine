"""Writes story.json for 'Sigh Leaves'. usage: python3 projects/sigh_leaves/make_story.py (from the studio folder)"""
import os, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
LC = ["#e2852a", "#c9452a", "#e8b53a", "#9a5a2a", "#d06a22"]
def LEAF(x, y, z, f, s=0.6, vel=(1.4, 0.5, 0.2), col=None, spin=(80, 200, 60)):
    k = dict(vel=list(vel), start=f, appear=f, spin=list(spin))
    c = col or LC[int(abs(x * 7 + z * 3)) % len(LC)]
    return [dict(shape="box", pos=[x, y, z], size=[0.7 * s, 0.06 * s, 0.45 * s], color=c, **k), dict(shape="box", pos=[x, y, z], size=[0.5 * s, 0.07 * s, 0.08 * s], color="#6a3a1a", **k)]
def GUST(seed, n, f0, f1, x0, x1, y0, y1, z0, z1, s=0.6, vx=(3, 6), vy=(-0.8, 0.4)):
    r = random.Random(seed); out = []
    for i in range(n): out += LEAF(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(z0, z1), r.randint(f0, f1), s * r.uniform(0.8, 1.3), (r.uniform(*vx), r.uniform(*vy), r.uniform(-0.5, 0.5)), LC[r.randrange(5)])
    return out
def PILE(seed, n, x0, x1, z0, z1, h=1.6, s=1.0):
    r = random.Random(seed); out = []
    for i in range(n):
        x, z = r.uniform(x0, x1), r.uniform(z0, z1)
        cx, cz = (x0 + x1) / 2, (z0 + z1) / 2
        d = 1 - min(1, ((x - cx) / ((x1 - x0) / 2)) ** 2 + ((z - cz) / ((z1 - z0) / 2)) ** 2)
        out.append(dict(shape="box", pos=[x, r.uniform(0, h * d + 0.1), z], size=[0.8 * s, 0.08, 0.5 * s], color=LC[r.randrange(5)], rotY=r.uniform(0, 180), rotX=r.uniform(-30, 30)))
    return out
PAPER = lambda x, y, z: [dict(shape="box", pos=[x, y, z], size=[1.1, 0.06, 1.4], color="#f4f4ee", rotX=60), dict(shape="box", pos=[x, y + 0.01, z + 0.02], size=[0.8, 0.07, 0.08], color="#4a6ad0", rotX=60)]
DISHES = lambda x, y, z: [dict(shape="cyl", pos=[x, y + 0.13 * i, z], size=[0.7, 0.1], color="#f2f2f6" if i % 2 else "#dfe6ee") for i in range(6)]
WH = lambda f, g=-6: SND(f, "whoosh_air", g)
MANUAL_SFX.update({0: [WH(fd(0, 8), -4)], 11: [WH(fd(11, 17))], 19: [WH(fd(19, 24) + 4 * i, -8) for i in range(3)],
                   26: [SND(fd(26, 29), "riser", -2), WH(fd(26, 30), 2)], 31: [WH(0, 0)], 38: [SND(fd(38, 40), "pop_c", -2)], 44: [SND(fd(44, 46), "pop_b", -4)]})
SK = "street"

# 0 HOOK: Ash sighs, a leaf blows out
S("hook", at(0), SK, [A("ash", 0, -6, 6, "eyesClosedTalk", clips=[("shrugOut", 5)])], cam([0, 5.2, -6], [1.8, 5.2, 5], push=0.1, rise=1),
  vfx=[props(*LEAF(0.6, 5.0, -5.2, fd(0, 6), 0.9, (1.5, 0.4, 0.3)))], crowds=TOWN(2, walk=0.2))
# 11 My brother sighed at his homework. One leaf.
S("homework", at(11), SK, [A("bro", 0, -6, 6, "eyesClosedTalk", clips=[HELD("presentPlate")])], cam([0, 4.6, -6], [1.6, 5.0, 3], push=0.05),
  vfx=[props(*PAPER(0.4, 3.0, -4.6), *LEAF(0.7, 4.9, -5.2, fd(11, 13), 0.8, (1.4, 0.4, 0.2)))])
# 19 Mom sighed at the dishes. Three leaves.
S("dishes", at(19), SK, [A("mom", 0, -6, 6, "eyesClosedTalk", clips=[HELD("presentPlate")])], cam([0, 5.0, -6], [1.8, 5.4, 5], push=0.05),
  vfx=[props(*DISHES(0.4, 3.1, -4.6), *sum([LEAF(0.7, 5.0, -5.2, fd(19, 20) + 4 * i, 0.8, (1.2 + 0.4 * i, 0.3 + 0.3 * i, 0.2 * (i - 1))) for i in range(3)], []))])
# 26 Then Grandpa sighed so big,
S("big", at(26), SK, [A("grandpa", 0, -6, 6, "eyesClosedTalk", clips=[("castForward", 28)])], cam([0, 5.4, -6], [1.6, 5.6, 6], push=0.06),
  vfx=[props(*GUST(1, 40, fd(26, 28), fd(26, 30), 1.6, 3.2, 3.0, 6.0, -6, -4, 0.8))])
# 31 the whole street got buried in leaves.
S("buried", at(31), SK, [A("grandpa", 0, -6, 6, "scream", talk=False)], wide(0, -6, push=0.03),
  vfx=[props(*GUST(2, 120, -10, 30, -20, 10, 3, 16, -30, 2, 1.2, vx=(4, 8), vy=(-2, -0.5)), *PILE(3, 420, -14, 14, -26, 4, h=3.0, s=1.4))], crowds=TOWN(4, walk=0.0, mood="stunned"))
# 38 So we jumped in the pile.
S("jump", at(38), SK, [A("ash", -2.0, -6, 15, "laugh", clips=[("armsUp", 39)], lift=[0, 0.12, fd(38, 40)], talk=False), A("bro", 2.0, -6, -15, "laugh", clips=[("armsUp", 40)], lift=[0, 0.12, fd(38, 40) + 4], talk=False)],
  cam([0, 4.4, -6], [1.0, 5.2, 9], push=0.05), vfx=[props(*PILE(4, 220, -7, 7, -10, -2, h=2.0, s=1.1), *GUST(5, 30, fd(38, 42), fd(38, 43) + 6, -4, 4, 2, 4, -7, -4, 0.8, vx=(-1.5, 1.5), vy=(1.5, 3)))])
# 44 Even Grandpa laughed.
S("laugh", at(44), SK, [A("grandpa", 0, -6, 6, "laugh", clips=[("armsUp", 45)], talk=False)], close(0, -6, side=1.0, push=0.05),
  vfx=[props(*PILE(6, 160, -5, 5, -9, -3, h=1.8, s=1.0), *GUST(7, 12, -10, 20, -3, 3, 6, 9, -8, -5, 0.6, vx=(-0.5, 0.5), vy=(-1.2, -0.6)))])
# 47 What makes you sigh?
S("you", at(47), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 49)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/sigh_leaves.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
