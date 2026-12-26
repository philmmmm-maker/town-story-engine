"""Writes story.json for 'Forget Frogs'. usage: python3 projects/forget_frogs/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
GC = ["#4cb84a", "#6ccf4a", "#3a9a5a", "#8ad04a"]
def FROG(x, y, z, f, s=1.0, col=0, drop=1.6):
    """a squat frog facing the camera (+z), sitting at height y; it hops down from `drop` above at frame f"""
    c = GC[col % len(GC)]
    def it(dx, dy, dz, shape, size, colr):
        d = dict(shape=shape, pos=[x + dx * s, y + dy * s + drop, z + dz * s], size=[v * s for v in size], color=colr, appear=f)
        if drop: d.update(vel=[0, -12, 0], start=f, floor=y + dy * s)
        return d
    return [it(0, 0.32, 0, "box", [1.1, 0.64, 0.9], c), it(0, 0.3, 0.46, "box", [0.8, 0.08, 0.05], "#2a5a2a"),
            it(-0.28, 0.72, 0.22, "ball", [0.34, 0.34, 0.34], c), it(0.28, 0.72, 0.22, "ball", [0.34, 0.34, 0.34], c),
            it(-0.28, 0.76, 0.36, "ball", [0.2, 0.2, 0.2], "#ffffff"), it(0.28, 0.76, 0.36, "ball", [0.2, 0.2, 0.2], "#ffffff"),
            it(-0.28, 0.77, 0.44, "ball", [0.1, 0.1, 0.1], "#111111"), it(0.28, 0.77, 0.44, "ball", [0.1, 0.1, 0.1], "#111111"),
            it(-0.6, 0.12, 0.2, "box", [0.3, 0.24, 0.5], c), it(0.6, 0.12, 0.2, "box", [0.3, 0.24, 0.5], c)]
def POND(seed, f0, f1, n=60):
    r = random.Random(seed)
    out = [dict(shape="cyl", pos=[0, 0.03, -9], size=[14, 0.05, 14], color="#3a8ac8", appear=f0, opacity=0.85)]
    for i in range(10):
        out.append(dict(shape="cyl", pos=[r.uniform(-9, 9), 0.08, r.uniform(-16, -3)], size=[1.4, 0.04, 1.4], color="#2f9a3a", appear=f0 + 3 * i))
    for i in range(n):
        x, z = r.uniform(-9, 9), r.uniform(-16, -4)
        if abs(x) < 1.8 and z > -8: continue
        out += FROG(x, 0.1, z, r.randint(f0, f1), r.uniform(0.9, 1.4), r.randrange(4), r.uniform(1, 3))
    return out
RIB = lambda f, g=-4: SND(f, "pop_c", g)
MANUAL_SFX.update({0: [RIB(fd(0, 9))], 15: [RIB(fd(15, 20))], 22: [RIB(fd(22, 26)), RIB(fd(22, 26) + 6, -6)],
                   28: [SND(fd(28, 33), "riser", -2)], 34: [SND(fd(34, 37), "whoosh_air", 0)] + [RIB(fd(34, 38) + 5 * i, -6 - i) for i in range(5)], 43: [SND(fd(43, 46), "pop_soft", -4)]})
SK = "street"
HW = [dict(shape="box", pos=[-2.2, 0.05, -4.8], size=[1.0, 0.06, 1.3], color="#f4f4ee", rotY=20)]
KEYS = [dict(shape="cyl", pos=[2.4, 0.05, -4.6], size=[0.5, 0.06, 0.5], color="#d8c040"), dict(shape="box", pos=[2.8, 0.05, -4.6], size=[0.6, 0.06, 0.16], color="#c0c0c8")]
CAKE = [dict(shape="cyl", pos=[2.2, 0.6, -4.6], size=[1.4, 1.2, 1.4], color="#f6c8d8"), dict(shape="cyl", pos=[2.2, 1.35, -4.6], size=[0.12, 0.4, 0.12], color="#f4f4ee"),
        dict(shape="ball", pos=[2.2, 1.65, -4.6], size=[0.16, 0.24, 0.16], color="#ffb020", glow=0.8)]
PAD = [dict(shape="box", pos=[1.3, 3.2, -4.6], size=[0.9, 1.2, 0.1], color="#f5e27a")]

# 0 HOOK: a frog hops out next to Ash
S("hook", at(0), SK, [A("ash", -0.6, -6, 6, "hollowShock", faces=[(10, "laugh")])], cam([0, 3.8, -6], [1.6, 4.0, 6.5], push=0.1),
  vfx=[props(*FROG(1.9, 0, -4.8, fd(0, 9), 1.2))], crowds=TOWN(2, walk=0.2))
# 15 My brother forgot his homework. One frog.
S("homework", at(15), SK, [A("bro", -0.6, -6, 6, "hollowShock")], cam([0, 3.8, -6], [1.6, 4.0, 6.0], push=0.05),
  vfx=[props(*HW, *FROG(2.0, 0, -4.8, fd(15, 20), 1.2, 1))])
# 22 Mom forgot her keys. Two frogs.
S("keys", at(22), SK, [A("mom", 0, -6, 6, "hollowShock")], cam([0, 3.8, -6], [1.8, 4.2, 7], push=0.05),
  vfx=[props(*KEYS, *FROG(-2.2, 0, -4.8, fd(22, 26), 1.2, 2), *FROG(2.0, 0, -3.8, fd(22, 26) + 6, 1.1, 3))])
# 28 Then Grandpa forgot his own birthday,
S("birthday", at(28), SK, [A("grandpa", -0.6, -6, 6, "deadpan")], cam([0, 4.2, -6], [1.6, 4.6, 6.5], push=0.06), vfx=[props(*CAKE)])
# 34 and the whole street turned into a frog pond.
S("pond", at(34), SK, [A("grandpa", 0, -6, 6, "hollowShock", talk=False)], cam([0, 3.6, -8], [1.6, 8.0, 9.0], push=0.03),
  vfx=[props(*POND(1, fd(34, 37), fd(34, 42)))], crowds=TOWN(4, walk=0.0, mood="stunned"))
# 43 So now we write everything down.
S("write", at(43), SK, [A("grandpa", 0, -6, 6, "dotSmile", clips=[HELD("presentPlate")])], cam([0, 4.4, -6], [1.4, 4.8, 6.5], push=0.05), vfx=[props(*PAD)])
# 49 Did you forget something today?
S("you", at(49), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 50)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05),
  vfx=[props(*FROG(2.0, 0, -4.6, -10, 1.1, 0, 0))], crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/forget_frogs.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
