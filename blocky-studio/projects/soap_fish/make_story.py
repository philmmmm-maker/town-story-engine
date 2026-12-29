"""Writes story.json for 'Soap Fish'. usage: python3 projects/soap_fish/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
FC = ["#7ad8ff", "#ff9ad0", "#9affc0", "#ffd27a", "#b8a0ff"]
def FISH(x, y, z, f, s=1.0, col=0, vel=(0.8, 0.3, 0), solid=False):
    """a see-through bubble fish seen side-on (swims toward +x), appearing at frame f"""
    c = FC[col % len(FC)]; d = -1 if vel[0] < 0 else 1
    def it(dx, dy, dz, shape, size, colr, **e):
        if solid: e.pop("opacity", None)
        return dict(shape=shape, pos=[x + d * dx * s, y + dy * s, z + dz * s], size=[v * s for v in size], color=colr, appear=f, start=f, vel=list(vel), **e)
    return [it(0, 0, 0, "ball", [1.0, 0.7, 0.5], c, opacity=0.75, glow=0.3), it(-0.62, 0, 0, "box", [0.3, 0.55, 0.08], c, rotZ=45, opacity=0.8),
            it(0.26, 0.12, 0.24, "ball", [0.16, 0.16, 0.06], "#ffffff"), it(0.28, 0.12, 0.27, "ball", [0.08, 0.08, 0.04], "#1a1a2a"),
            it(0, 0.36, 0, "box", [0.3, 0.2, 0.06], c, rotZ=20, opacity=0.8)]
def BUB(seed, x0, x1, y0, y1, z0, z1, f0, f1, n):
    r = random.Random(seed)
    return [dict(shape="ball", pos=[r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(z0, z1)], size=[r.uniform(0.12, 0.3)] * 3, color="#e8f8ff", opacity=0.55, glow=0.4,
                 appear=(a := r.randint(f0, f1)), start=a, vel=[0, r.uniform(0.6, 1.4), 0]) for _ in range(n)]
SINK = lambda x, z: [dict(shape="box", pos=[x, 1.4, z], size=[1.6, 2.8, 1.2], color="#e8e4dc"), dict(shape="box", pos=[x, 2.84, z], size=[1.4, 0.1, 1.0], color="#a8c8d8"),
                     dict(shape="box", pos=[x, 3.3, z - 0.45], size=[0.16, 0.8, 0.16], color="#b0b8c0"), dict(shape="box", pos=[x, 3.65, z - 0.25], size=[0.16, 0.14, 0.5], color="#b0b8c0")]
def SCHOOL(seed, f0, f1, n=60):
    r = random.Random(seed); out = []
    for i in range(n):
        x, y, z = r.uniform(-14, 14), r.uniform(1.5, 11), r.uniform(-20, -5)
        if abs(x) < 2 and z > -10 and y < 7: continue
        v = r.choice([-1, 1]) * r.uniform(0.8, 2.0)
        out += FISH(x, y, z, r.randint(f0, f1), r.uniform(1.3, 2.2), i, (v, r.uniform(-0.15, 0.15), 0), True)
    return out
WATER = [dict(shape="box", pos=[0, 8, -20], size=[44, 16, 30], color="#2a90e0", opacity=0.36)]
MANUAL_SFX.update({0: [SND(fd(0, 13), "pop_soft", -3)], 18: [SND(fd(18, 24), "pop_soft", -3)], 26: [SND(fd(26, 30)), SND(fd(26, 30) + 7, "pop_soft", -6)],
                   32: [SND(fd(32, 38), "riser", -2)], 40: [SND(fd(40, 44), "whoosh_air", -2)] + [SND(fd(40, 44) + 6 * i, "pop_c", -7 - i) for i in range(6)], 50: [SND(fd(50, 52), "pop_c", -4)]})
SK = "street"

# 0 HOOK: a bubble fish swims out of the sink
S("hook", at(0), SK, [A("ash", -1.0, -6, 15, "bigHappy")], cam([0.4, 3.6, -6], [1.4, 4.2, 7.5], push=0.1),
  vfx=[props(*SINK(1.6, -4.8), *FISH(1.6, 3.4, -4.6, fd(0, 12), 0.8, 0, (0.5, 0.6, 0)), *BUB(1, 1.2, 2.0, 3.0, 3.4, -5, -4.4, fd(0, 6), fd(0, 17), 10))], crowds=TOWN(2, walk=0.2))
# 18 My brother washed his hands once. One fish.
S("bro", at(18), SK, [A("bro", -1.0, -6, 15, "dotSmile")], cam([0.4, 3.6, -6], [1.4, 4.2, 7.5], push=0.05),
  vfx=[props(*SINK(1.6, -4.8), *FISH(1.6, 3.4, -4.6, fd(18, 24), 0.8, 1, (0.5, 0.6, 0)), *BUB(2, 1.2, 2.0, 3.0, 3.4, -5, -4.4, 0, fd(18, 24), 8))])
# 26 Mom washed hers twice. Two fish.
S("mom", at(26), SK, [A("mom", -1.0, -6, 15, "laugh")], cam([0.4, 3.8, -6], [1.4, 4.4, 8.0], push=0.05),
  vfx=[props(*SINK(1.6, -4.8), *FISH(1.6, 3.4, -4.6, fd(26, 30), 0.8, 2, (0.6, 0.7, 0)), *FISH(1.6, 3.4, -4.6, fd(26, 30) + 7, 0.8, 3, (-0.6, 0.7, 0)))])
# 32 Then Grandma washed her hands a hundred times,
S("hundred", at(32), SK, [A("grandma", -1.0, -6, 15, "eyesClosedTalk")], cam([0.4, 3.8, -6], [1.4, 4.4, 8.0], push=0.06),
  vfx=[props(*SINK(1.6, -4.8), *[p for i in range(8) for p in FISH(1.6, 3.4, -4.6, 6 + 8 * i, 0.7, i, ((-1) ** i * 0.9, 0.8, 0))], *BUB(3, 0.6, 2.6, 3.0, 5.0, -5.4, -4.2, 0, 60, 24))])
# 40 and the whole street turned into a giant fish tank.
S("tank", at(40), SK, [A("grandma", 0, -6, 6, "hollowShock", talk=False)], cam([0, 5.0, -14], [1.6, 4.0, 10.0], push=0.03, fov=60),
  vfx=[props(*WATER, *SCHOOL(4, 0, fd(40, 44), 70), *BUB(5, -14, 14, 0.5, 8, -28, -6, 0, 60, 60))], crowds=TOWN(4, walk=0.0, mood="stunned"))
# 50 Now she feeds them every morning.
S("feed", at(50), SK, [A("grandma", 0, -6, 6, "bigHappy", talk=False, clips=[("castForward", 51)])], cam([0, 4.4, -6], [1.6, 4.6, 8.5], push=0.04),
  vfx=[props(*WATER, *[p for i in range(6) for p in FISH(-3 + 1.2 * i, 5.0 + 0.5 * (i % 2), -4.2, -10, 0.8, i, (0.05 * (-1) ** i, 0.05, 0), True)])], crowds=TOWN(3, walk=0.0, cheer=0.4))
# 56 Did you wash your hands today?
S("you", at(56), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 57)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05),
  vfx=[props(*FISH(2.0, 5.6, -6.4, -10, 0.8, 4, (-0.2, 0.05, 0)))], crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/soap_fish.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
