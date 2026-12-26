"""Writes story.json for 'Grumpy Cactus'. usage: python3 projects/grumpy_cactus/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
CC = ["#3f9a4a", "#4fae52", "#378a44"]
def CACTUS(x, z, f, s=1.0, col=0, flower=False):
    """a cactus that grows up segment by segment from frame f (trunk, then arms, then a flower)"""
    c = CC[col % len(CC)]; seg = 0.9 * s; out = []
    for i in range(3):
        out.append(dict(shape="box", pos=[x, seg * (i + 0.5), z], size=[0.75 * s, seg, 0.75 * s], color=c, appear=f + 2 * i))
    out += [dict(shape="box", pos=[x - 0.6 * s, 1.35 * s, z], size=[0.5 * s, 0.35 * s, 0.4 * s], color=c, appear=f + 6),
            dict(shape="box", pos=[x - 0.75 * s, 1.85 * s, z], size=[0.35 * s, 0.75 * s, 0.35 * s], color=c, appear=f + 7),
            dict(shape="box", pos=[x + 0.6 * s, 1.75 * s, z], size=[0.5 * s, 0.35 * s, 0.4 * s], color=c, appear=f + 8),
            dict(shape="box", pos=[x + 0.75 * s, 2.2 * s, z], size=[0.35 * s, 0.6 * s, 0.35 * s], color=c, appear=f + 9)]
    for i in range(6):                                                    # spines: little white dots on the front
        out.append(dict(shape="box", pos=[x + (0.2 if i % 2 else -0.2) * s, (0.4 + 0.42 * i) * s, z + 0.4 * s], size=[0.06 * s, 0.06 * s, 0.14 * s], color="#f4f0dc", appear=f + 6))
    if flower: out.append(dict(shape="ball", pos=[x, 2.8 * s, z], size=[0.4 * s] * 3, color="#f06ab0", appear=f + 12))
    return out
def DESERT(seed, f0, f1, n=40):
    r = random.Random(seed)
    out = [dict(shape="cyl", pos=[0, 0.02, -10], size=[26, 0.04, 26], color="#e8c88a", appear=f0)]
    for i in range(n):
        x, z = r.uniform(-11, 11), r.uniform(-20, -3)
        if abs(x) < 2.2 and z > -9: continue
        out += CACTUS(x, z, r.randint(f0, f1), r.uniform(0.9, 1.8), r.randrange(3), r.random() < 0.25)
    return out
GROW = lambda f, g=-4: SND(f, "pop_c", g)
MANUAL_SFX.update({0: [GROW(fd(0, 9))], 13: [GROW(fd(13, 20))], 22: [GROW(fd(22, 27)), GROW(fd(22, 27) + 6, -6)],
                   29: [SND(fd(29, 34), "riser", -2)], 35: [SND(fd(35, 38), "whoosh_air", 0)] + [GROW(fd(35, 38) + 4 * i, -6 - i) for i in range(6)],
                   44: [SND(fd(44, 51), "pop_soft", 0)], 52: [SND(fd(52, 54), "pop_c", -4)]})
SK = "street"
BED = [dict(shape="box", pos=[2.6, 0.5, -4.6], size=[1.6, 0.4, 2.4], color="#f4f4ee"), dict(shape="box", pos=[2.6, 0.8, -5.4], size=[1.2, 0.3, 0.6], color="#9ac8f4")]
CAR = [dict(shape="box", pos=[-6.5, 1.0, -9], size=[3.4, 1.2, 1.8], color="#e8403a"), dict(shape="box", pos=[-6.5, 1.9, -9], size=[2.0, 0.8, 1.6], color="#9ad0f0"),
       dict(shape="box", pos=[6.5, 1.0, -9], size=[3.4, 1.2, 1.8], color="#3a8ae8"), dict(shape="box", pos=[6.5, 1.9, -9], size=[2.0, 0.8, 1.6], color="#9ad0f0")]

# 0 HOOK: a cactus grows next to grumpy Ash
S("hook", at(0), SK, [A("ash", -0.6, -6, 6, "angryFrown")], cam([0, 3.8, -6], [1.6, 4.2, 7.0], push=0.1),
  vfx=[props(*CACTUS(2.4, -5.0, fd(0, 8), 1.3))], crowds=TOWN(2, walk=0.2))
# 13 My brother didn't want to wake up. One cactus.
S("wake", at(13), SK, [A("bro", -0.6, -6, 6, "grittedAngry")], cam([0, 3.8, -6], [1.6, 4.2, 7.0], push=0.05),
  vfx=[props(*CACTUS(2.4, -5.0, fd(13, 20), 1.3, 1))])
# 22 Mom was stuck in traffic. Two cactuses.
S("traffic", at(22), SK, [A("mom", 0, -6, 6, "angryFrown")], cam([0, 3.8, -6], [1.8, 4.4, 8.0], push=0.05),
  vfx=[props(*CAR, *CACTUS(-2.6, -5.0, fd(22, 27), 1.3, 2), *CACTUS(2.6, -5.0, fd(22, 27) + 6, 1.3, 0))])
# 29 Then Grandpa was grumpy all day,
S("allday", at(29), SK, [A("grandpa", 0, -6, 6, "grittedAngry")], cam([0, 4.2, -6], [1.6, 4.6, 7.0], push=0.06),
  vfx=[props(*CACTUS(-2.6, -5.2, fd(29, 32), 1.3, 1), *CACTUS(2.6, -5.2, fd(29, 34), 1.3, 2))])
# 35 and he was standing in a giant cactus desert.
S("desert", at(35), SK, [A("grandpa", 0, -6, 6, "angryFrown", talk=False)], cam([0, 3.8, -8], [1.6, 8.0, 9.0], push=0.03),
  vfx=[props(*DESERT(1, 0, fd(35, 43)))], crowds=TOWN(4, walk=0.0, mood="stunned"))
# 44 So we gave him a big hug. Ouch.
S("hug", at(44), SK, [A("grandpa", 0, -6, 6, "angryFrown", faces=[(51, "scream")], talk=False), A("ash", -2.5, -6.3, 40, "bigHappy", clips=[HELD("reachForward")], faces=[(51, "scream")], talk=False),
                      A("bro", 2.5, -6.3, -40, "bigHappy", clips=[HELD("reachForward")], faces=[(51, "scream")], talk=False)],
  cam([0, 4.0, -5.6], [1.2, 4.8, 9.0], push=0.05), vfx=[props(*CACTUS(-5.4, -7.5, -10, 1.4, 0), *CACTUS(5.4, -7.5, -10, 1.4, 1))])
# 52 But he smiled.
S("smile", at(52), SK, [A("grandpa", 0, -6, 6, "bigHappy", talk=False)], cam([0, 4.6, -6], [1.2, 4.8, 6.0], push=0.05),
  vfx=[props(*CACTUS(-2.4, -5.4, -10, 1.2, 0, True), *CACTUS(2.4, -5.4, -10, 1.2, 1, True))])
# 55 Are you grumpy today?
S("you", at(55), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 56)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/grumpy_cactus.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
