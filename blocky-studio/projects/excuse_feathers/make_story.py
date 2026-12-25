"""Writes story.json for 'Excuse Feathers'. usage: python3 projects/excuse_feathers/make_story.py (from the studio folder)"""
import os, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
def FEATHER(x, y, z, f, s=0.7, vel=(0.8, 0.5, 0.2), spin=(30, 90, 40), col="#f8f8f4"):
    k = dict(vel=list(vel), start=f, appear=f, spin=list(spin))
    return [dict(shape="box", pos=[x, y, z], size=[0.28 * s, 1.1 * s, 0.05 * s], color=col, rotZ=30, **k), dict(shape="box", pos=[x, y, z], size=[0.04 * s, 1.15 * s, 0.07 * s], color="#cfc8b8", rotZ=30, **k)]
def DRIFT(seed, n, f0, f1, x0, x1, y0, y1, z0, z1, s=0.7, vx=(-0.6, 0.6), vy=(-0.9, -0.3)):
    r = random.Random(seed); out = []
    for i in range(n): out += FEATHER(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(z0, z1), r.randint(f0, f1), s * r.uniform(0.8, 1.2), (r.uniform(*vx), r.uniform(*vy), r.uniform(-0.2, 0.2)), (r.uniform(-60, 60), r.uniform(-120, 120), r.uniform(-60, 60)))
    return out
def COAT(seed, f, x=0.0, z=-6.0, n=70):
    """feathers stuck all over a standing actor's body, from frame f"""
    r = random.Random(seed); out = []
    for i in range(n):
        px, py = r.uniform(-1.9, 1.9), r.uniform(1.2, 3.7)
        out += [dict(shape="box", pos=[x + px, py, z + 0.75], size=[0.3, 0.9, 0.05], color=r.choice(["#f8f8f4", "#ecebe2", "#fffdf6"]), rotZ=r.uniform(-40, 40), appear=f + r.randint(0, 12))]
    out += [dict(shape="box", pos=[x - 0.35 + 0.35 * i, 5.35 + 0.12 * (i == 1), z], size=[0.3, 0.5, 0.3], color="#d8282a", appear=f + 14) for i in range(3)]
    return out
PAPER = lambda x, y, z: [dict(shape="box", pos=[x, y, z], size=[1.1, 0.06, 1.4], color="#f4f4ee", rotX=60), dict(shape="box", pos=[x, y + 0.01, z + 0.02], size=[0.8, 0.07, 0.08], color="#4a6ad0", rotX=60)]
FL = lambda f, g=-6: SND(f, "whoosh_air", g)
MANUAL_SFX.update({0: [FL(fd(0, 10), -4)], 13: [FL(fd(13, 21))], 23: [FL(fd(23, 31) + 4 * i, -8) for i in range(3)],
                   33: [SND(fd(33, 38), "riser", -2)], 39: [SND(fd(39, 41), "pop_c", 0), SND(fd(39, 47), "pop_b", -2)], 48: [SND(fd(48, 51), "pop_soft", -4)]})
SK = "street"

# 0 HOOK: Ash makes an excuse, a feather floats out
S("hook", at(0), SK, [A("ash", 0, -6, 6, "neutralTalk", clips=[("shrugOut", 7)])], cam([0, 5.2, -6], [1.8, 5.2, 5], push=0.1, rise=1),
  vfx=[props(*FEATHER(0.9, 5.0, -5.2, fd(0, 10), 0.9, (0.6, 0.4, 0.2)))], crowds=TOWN(2, walk=0.2))
# 13 My brother said the dog ate his homework. One feather.
S("homework", at(13), SK, [A("bro", 0, -6, 6, "neutralTalk", clips=[HELD("presentPlate")])], cam([0, 4.6, -6], [1.6, 5.0, 3], push=0.05),
  vfx=[props(*PAPER(0.4, 3.0, -4.6), *FEATHER(0.9, 4.9, -5.2, fd(13, 21), 0.8, (0.6, 0.4, 0.2)))])
# 23 Mom said she was too tired to cook. Three feathers.
S("cook", at(23), SK, [A("mom", 0, -6, 6, "eyesClosedTalk", clips=[("shrugOut", 27)])], cam([0, 5.0, -6], [1.8, 5.4, 5], push=0.05),
  vfx=[props(*sum([FEATHER(0.9 + 0.3 * i, 5.0, -5.2, fd(23, 31) + 4 * i, 0.8, (0.4 + 0.3 * i, 0.3 + 0.2 * i, 0.2 * (i - 1))) for i in range(3)], []))])
# 33 Then Grandpa made so many excuses,
S("many", at(33), SK, [A("grandpa", 0, -6, 6, "neutralTalk", clips=[("shrugOut", 35)])], cam([0, 5.4, -6], [1.6, 5.6, 6], push=0.06),
  vfx=[props(*DRIFT(1, 30, fd(33, 35), fd(33, 39), 1.4, 3.5, 5.0, 8.5, -6, -4, 0.8, vx=(0.3, 1.2), vy=(0.2, 0.8)))])
# 39 he got covered in feathers like a big chicken.
S("chicken", at(39), SK, [A("grandpa", 0, -6, 6, "scream", clips=[("armsUp", 41)], talk=False)], cam([0, 4.0, -6], [1.2, 4.6, 5.5], push=0.04),
  vfx=[props(*COAT(2, fd(39, 41)), *DRIFT(3, 40, -10, 30, -5, 5, 6, 11, -8, -3, 0.8))], crowds=TOWN(4, walk=0.0, mood="stunned"))
# 48 So he finally told the truth.
S("truth", at(48), SK, [A("grandpa", 0, -6, 6, "bigHappy", clips=[("handUpQuick", 50)])], med(0, -6, side=1.2, dist=11, ty=4.6, push=0.05),
  vfx=[props(*DRIFT(4, 30, -10, -10, -4, 4, 1.5, 6, -7, -4, 0.8, vy=(-1.8, -1.2)))])
# 54 What excuse do you make?
S("you", at(54), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 56)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/excuse_feathers.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
