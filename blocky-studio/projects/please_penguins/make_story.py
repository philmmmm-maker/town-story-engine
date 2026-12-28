"""Writes story.json for 'Please Penguins'. usage: python3 projects/please_penguins/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
def PENG(tx, z, f, fend, side=1, s=1.0, speed=2.2):
    """a penguin facing the camera that waddles in from the side (side=+1 from the right) and reaches x=tx at frame fend"""
    vx = -side * speed; x0 = tx - vx * max(1, fend - f) / 30
    k = dict(appear=f, start=f, vel=[vx, 0, 0])
    def it(dx, dy, dz, shape, size, c, **e):
        return dict(shape=shape, pos=[x0 + dx * s, dy * s, z + dz * s], size=[v * s for v in size], color=c, **k, **e)
    return [it(0, 0.75, 0, "box", [0.95, 1.5, 0.8], "#1e2228"), it(0, 0.7, 0.36, "box", [0.66, 1.15, 0.12], "#f4f4f0"),
            it(0, 1.75, 0, "box", [0.8, 0.6, 0.7], "#1e2228"), it(-0.18, 1.8, 0.36, "ball", [0.14, 0.14, 0.14], "#ffffff"), it(0.18, 1.8, 0.36, "ball", [0.14, 0.14, 0.14], "#ffffff"),
            it(-0.18, 1.8, 0.43, "ball", [0.07, 0.07, 0.07], "#111111"), it(0.18, 1.8, 0.43, "ball", [0.07, 0.07, 0.07], "#111111"),
            it(0, 1.6, 0.42, "box", [0.24, 0.12, 0.24], "#f5a623"), it(-0.25, 0.04, 0.3, "box", [0.32, 0.08, 0.4], "#f5a623"), it(0.25, 0.04, 0.3, "box", [0.32, 0.08, 0.4], "#f5a623"),
            it(-0.56, 0.9, 0, "box", [0.14, 0.9, 0.5], "#1e2228", rotZ=-15), it(0.56, 0.9, 0, "box", [0.14, 0.9, 0.5], "#1e2228", rotZ=15)]
def CROWD(seed, f0, fend, n=40):
    r = random.Random(seed); out = []
    for i in range(n):
        tx, z = r.uniform(-9, 9), r.uniform(-14, -3.5)
        if abs(tx) < 1.8 and z > -8.5: continue
        out += PENG(tx, z, f0 + r.randint(0, 8), fend + r.randint(-4, 6), 1 if tx > 0 else -1, r.uniform(0.9, 1.3), r.uniform(1.6, 2.6))
    return out
SQ = lambda f, g=-4: SND(f, "pop_c", g)
SK = "street"
PIZZA = [dict(shape="box", pos=[-1.3, 3.0, -4.6], size=[1.1, 0.08, 1.1], color="#f0c060", rotY=45, rotX=-60)]
BUS = [dict(shape="box", pos=[-7.5, 2.2, -11], size=[8, 4.2, 3], color="#f5c518"), dict(shape="box", pos=[-7.5, 3.0, -9.45], size=[7, 1.2, 0.1], color="#9ad0f0")]
HEARTS = lambda f: [dict(shape="box", pos=[x, 6.6 + 0.4 * i, -5.6], size=[0.5, 0.5, 0.2], color="#f06ab0", rotZ=45, appear=f + 6 * i, start=f + 6 * i, vel=[0, 0.8, 0]) for i, x in enumerate((-1.2, 0.2, 1.4))]
E = lambda a: fd(0, a)                                                   # frame of word a from story start; shots use story frames
SHOT_END = {0: 14, 14: 23, 23: 32, 32: 40, 40: 48, 48: 56}
MANUAL_SFX.update({0: [SQ(fd(0, 9))], 14: [SQ(fd(14, 21))], 23: [SQ(fd(23, 30)), SQ(fd(23, 30) + 8, -6)], 32: [SND(fd(32, 37), "pop_soft", -2)],
                   40: [SND(fd(40, 44), "whoosh_air", 0)] + [SQ(fd(40, 44) + 5 * i, -6 - i) for i in range(5)], 48: [SND(fd(48, 55), "pop_c", -2)]})
def rel(a, b): return fd(a, b)
# frames inside a shot are relative to the shot start in these projects (see earlier: FROG(..., fd(15, 20)))
# 0 HOOK
S("hook", at(0), SK, [A("ash", -0.6, -6, 6, "bigHappy")], cam([0, 3.8, -6], [1.6, 4.2, 7.0], push=0.1),
  vfx=[props(*PENG(2.2, -5.0, rel(0, 7), rel(0, 13), 1, 1.2))], crowds=TOWN(2, walk=0.2))
# 14 My brother said please for more pizza. One penguin.
S("pizza", at(14), SK, [A("bro", -0.6, -6, 6, "dotSmile", clips=[HELD("presentPlate")])], cam([0, 3.8, -6], [1.6, 4.2, 7.0], push=0.05),
  vfx=[props(*PIZZA, *PENG(2.2, -5.0, rel(14, 17), rel(14, 22), 1, 1.2))])
# 23 Mom said please to the bus driver. Two penguins.
S("bus", at(23), SK, [A("mom", 0, -6, 6, "dotSmile")], cam([0, 3.8, -6], [1.8, 4.4, 8.0], push=0.05),
  vfx=[props(*BUS, *PENG(2.4, -5.0, rel(23, 25), rel(23, 31), 1, 1.2), *PENG(-2.4, -5.0, rel(23, 26), rel(23, 31), -1, 1.2))])
# 32 Then Grandma said please to everybody all day,
S("everybody", at(32), SK, [A("grandma", 0, -6, 6, "dotSmile", clips=[("wave", 34)])], cam([0, 4.2, -6], [1.6, 4.6, 7.5], push=0.06), crowds=TOWN(4, walk=0.4))
# 40 and the whole street filled up with penguins.
S("street", at(40), SK, [A("grandma", 0, -6, 6, "hollowShock", talk=False)], cam([0, 3.8, -8], [1.6, 8.0, 9.0], push=0.03),
  vfx=[props(*CROWD(1, 0, rel(40, 44), 60))])
# 48 So now she has a lot of friends.
S("friends", at(48), SK, [A("grandma", 0, -6, 6, "laugh", talk=False)], cam([0, 4.4, -6], [1.6, 4.8, 9.0], push=0.05),
  vfx=[props(*PENG(-2.6, -5.4, -10, -9, 1, 1.2, 0.0001), *PENG(2.6, -5.4, -10, -9, 1, 1.2, 0.0001), *PENG(-4.4, -6.8, -10, -9, 1, 1.1, 0.0001), *PENG(4.4, -6.8, -10, -9, 1, 1.1, 0.0001), *HEARTS(rel(48, 53)))])
# 56 Do you say please?
S("you", at(56), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 57)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05),
  vfx=[props(*PENG(2.2, -4.8, -10, -9, 1, 1.1, 0.0001))], crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/please_penguins.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
