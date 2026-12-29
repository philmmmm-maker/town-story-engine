"""Writes story.json for 'Patient Bunnies'. usage: python3 projects/patient_bunnies/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
BC = ["#f4f2ee", "#d8c2a8", "#a88a6a", "#e8e0d8"]
def BUNNY(x, z, f, s=1.0, col=0, drop=1.4):
    """a bunny facing the camera (+z) that hops down into place at frame f"""
    c = BC[col % len(BC)]
    def it(dx, dy, dz, shape, size, colr):
        d = dict(shape=shape, pos=[x + dx * s, dy * s + drop, z + dz * s], size=[v * s for v in size], color=colr, appear=f)
        if drop: d.update(vel=[0, -12, 0], start=f, floor=dy * s)
        return d
    return [it(0, 0.45, 0, "box", [0.9, 0.9, 0.9], c), it(0, 1.15, 0.1, "box", [0.7, 0.6, 0.6], c),
            it(-0.18, 1.75, 0.05, "box", [0.18, 0.7, 0.12], c), it(0.18, 1.75, 0.05, "box", [0.18, 0.7, 0.12], c),
            it(-0.18, 1.75, 0.12, "box", [0.1, 0.5, 0.04], "#f4a8c0"), it(0.18, 1.75, 0.12, "box", [0.1, 0.5, 0.04], "#f4a8c0"),
            it(-0.16, 1.22, 0.42, "ball", [0.12, 0.12, 0.12], "#111111"), it(0.16, 1.22, 0.42, "ball", [0.12, 0.12, 0.12], "#111111"),
            it(0, 1.06, 0.42, "box", [0.12, 0.08, 0.06], "#f06a8a"), it(-0.25, 0.06, 0.4, "box", [0.24, 0.12, 0.3], c), it(0.25, 0.06, 0.4, "box", [0.24, 0.12, 0.3], c)]
def FIELD(seed, f0, f1, n=70):
    r = random.Random(seed); out = []
    for i in range(n):
        x, z = r.uniform(-9, 9), r.uniform(-16, -3.5)
        if abs(x) < 1.8 and z > -9: continue
        out += BUNNY(x, z, r.randint(f0, f1), r.uniform(0.9, 1.4), r.randrange(4), r.uniform(1, 3))
    return out
def RAIN(seed, n=60):
    r = random.Random(seed)
    return [dict(shape="box", pos=[r.uniform(-6, 6), r.uniform(8, 30), r.uniform(-9, -3)], size=[0.05, 0.6, 0.05], color="#9ac8f0", vel=[0, -18, 0], opacity=0.7) for i in range(n)]
TOAST = [dict(shape="box", pos=[2.4, 2.6, -4.8], size=[1.4, 1.0, 0.9], color="#c0c4cc"), dict(shape="box", pos=[2.4, 3.2, -4.8], size=[0.5, 0.3, 0.7], color="#d8a060")]
UMB = [dict(shape="cyl", pos=[0, 6.3, -6], size=[3.2, 0.3, 3.2], color="#e8403a"), dict(shape="cyl", pos=[0.9, 4.8, -5.4], size=[0.08, 3.0, 0.08], color="#333333")]
HOP = lambda f, g=-5: SND(f, "pop_soft", g)
MANUAL_SFX.update({0: [HOP(fd(0, 10))], 14: [HOP(fd(14, 20))], 22: [HOP(fd(22, 29)), HOP(fd(22, 29) + 6, -7)], 31: [SND(fd(31, 37), "riser", -2)],
                   39: [SND(fd(39, 42), "whoosh_air", 0)] + [HOP(fd(39, 42) + 4 * i, -6 - i) for i in range(6)], 46: [SND(fd(46, 48), "pop_c", -3)]})
SK = "street"

# 0 HOOK
S("hook", at(0), SK, [A("ash", -0.6, -6, 6, "dotSmile")], cam([0, 3.8, -6], [1.6, 4.0, 6.5], push=0.1),
  vfx=[props(*BUNNY(2.1, -4.8, fd(0, 10), 1.2))], crowds=TOWN(2, walk=0.2))
# 14 My brother waited for his toast. One bunny.
S("toast", at(14), SK, [A("bro", -0.6, -6, 6, "deadpan")], cam([0, 3.8, -6], [1.6, 4.0, 6.5], push=0.05),
  vfx=[props(*TOAST, *BUNNY(2.2, -4.6, fd(14, 20), 1.2, 1))])
# 22 Mom waited for the rain to stop. Two bunnies.
S("rain", at(22), SK, [A("mom", 0, -6, 6, "deadpan")], cam([0, 4.0, -6], [1.8, 4.4, 7.5], push=0.05),
  vfx=[props(*UMB, *RAIN(1), *BUNNY(-2.3, -4.6, fd(22, 29), 1.2, 2), *BUNNY(2.3, -4.6, fd(22, 29) + 6, 1.2, 3))])
# 31 Then Grandpa waited in the longest line ever,
S("line", at(31), SK, [A("grandpa", 0, -6, 6, "deadpan"), A("teacher", 1.8, -9.5, 180, "deadpan", talk=False), A("mom", 3.6, -13, 180, "deadpan", talk=False),
                       A("bro", 5.4, -16.5, 180, "deadpan", talk=False), A("grandma", 7.2, -20, 180, "deadpan", talk=False)],
  cam([2.4, 4.2, -11], [-2.6, 5.0, 7.5], push=0.04))
# 39 and the whole street filled with bunnies.
S("field", at(39), SK, [A("grandpa", 0, -6, 6, "hollowShock", talk=False)], cam([0, 3.6, -8], [1.6, 8.0, 9.0], push=0.03),
  vfx=[props(*FIELD(1, 0, fd(39, 45)))], crowds=TOWN(4, walk=0.0, mood="stunned"))
# 46 Now he loves waiting in line.
S("loves", at(46), SK, [A("grandpa", 0, -6, 6, "laugh", talk=False)], cam([0, 4.4, -6], [1.6, 4.8, 8.0], push=0.05),
  vfx=[props(*BUNNY(-2.4, -4.8, -10, 1.2, 0, 0), *BUNNY(2.4, -4.8, -10, 1.2, 2, 0), *BUNNY(-3.8, -6.8, -10, 1.1, 1, 0), *BUNNY(3.8, -6.8, -10, 1.1, 3, 0))])
# 52 Can you wait patiently?
S("you", at(52), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 53)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05),
  vfx=[props(*BUNNY(2.2, -4.6, -10, 1.1, 0, 0))], crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/patient_bunnies.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
