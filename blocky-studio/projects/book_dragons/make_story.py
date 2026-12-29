"""Writes story.json for 'Book Dragons'. usage: python3 projects/book_dragons/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
DC = ["#4cc46a", "#e8603a", "#4a8ae8", "#b05ae8"]
def DRAGON(x, y, z, f, s=1.0, col=0, vel=(0, 1.2, 0)):
    """a little dragon facing the camera (+z), appearing at frame f and flying along `vel`"""
    c = DC[col % len(DC)]
    def it(dx, dy, dz, shape, size, colr, **e):
        return dict(shape=shape, pos=[x + dx * s, y + dy * s, z + dz * s], size=[v * s for v in size], color=colr, appear=f, start=f, vel=list(vel), **e)
    return [it(0, 0, 0, "box", [0.8, 0.7, 0.7], c), it(0, -0.05, 0.36, "box", [0.5, 0.45, 0.04], "#f4e08a"),
            it(0, 0.7, 0.1, "box", [0.7, 0.6, 0.65], c), it(0, 0.6, 0.5, "box", [0.42, 0.28, 0.3], c),
            it(-0.18, 0.82, 0.44, "ball", [0.12, 0.12, 0.06], "#ffe94a", glow=1.0), it(0.18, 0.82, 0.44, "ball", [0.12, 0.12, 0.06], "#ffe94a", glow=1.0),
            it(-0.22, 1.1, 0.1, "box", [0.1, 0.25, 0.1], "#f4f0e0"), it(0.22, 1.1, 0.1, "box", [0.1, 0.25, 0.1], "#f4f0e0"),
            it(-0.75, 0.25, -0.1, "box", [0.8, 0.5, 0.06], c, rotZ=25), it(0.75, 0.25, -0.1, "box", [0.8, 0.5, 0.06], c, rotZ=-25),
            it(0, -0.45, -0.4, "box", [0.2, 0.2, 0.7], c)]
BOOK = lambda x, y, z, col="#c8403a": [dict(shape="box", pos=[x, y, z], size=[0.9, 0.2, 0.7], color=col), dict(shape="box", pos=[x + 0.04, y, z], size=[0.86, 0.16, 0.68], color="#f8f4e8")]
def SWARM(seed, f0, f1, n=40):
    r = random.Random(seed); out = []
    for i in range(n):
        x, y, z = r.uniform(-16, 12), r.uniform(5, 14), r.uniform(-34, -10)
        out += DRAGON(x, y, z, r.randint(f0, f1), r.uniform(0.9, 1.5), i, (r.uniform(1.5, 3.0), r.uniform(-0.2, 0.3), 0))
    return out
LIB = [dict(shape="box", pos=[6.5, 3.5, -14], size=[7, 7, 4], color="#d8c8a8"), dict(shape="box", pos=[6.5, 7.3, -14], size=[7.6, 0.6, 4.4], color="#a8885a")] + \
      [dict(shape="box", pos=[3.6 + 1.45 * i, 2.0, -11.9], size=[0.5, 4.0, 0.5], color="#f4f0e0") for i in range(5)] + \
      [b for i in range(7) for b in BOOK(2.6, 0.2 + 0.2 * i, -8.6, ["#c8403a", "#3a6ae8", "#4cc46a", "#e8a83a"][i % 4])]
MANUAL_SFX.update({0: [SND(fd(0, 11), "whoosh_air", -4)], 16: [SND(fd(16, 21), "whoosh_air", -4)], 23: [SND(fd(23, 26), "whoosh_air", -4)] + [SND(fd(23, 26) + 6 * i, "pop_soft", -6) for i in range(3)],
                   28: [SND(fd(28, 32), "riser", -2)], 36: [SND(fd(36, 38), "whoosh_air", -1)] + [SND(fd(36, 38) + 7 * i, "pop_c", -7) for i in range(5)], 43: [SND(fd(43, 45), "whoosh_air", -3)]})
SK = "street"

# 0 HOOK: a dragon flies out of Ash's book
S("hook", at(0), SK, [A("ash", -0.6, -6, 6, "bigHappy", clips=[HELD("presentPlate")])], cam([0, 3.8, -6], [1.6, 4.4, 7.5], push=0.1),
  vfx=[props(*BOOK(0.7, 3.25, -4.6), *DRAGON(1.0, 3.6, -4.6, fd(0, 11), 0.7, 0, (0.4, 1.0, 0)))], crowds=TOWN(2, walk=0.2))
# 16 My brother finished one book. One dragon.
S("bro", at(16), SK, [A("bro", -0.6, -6, 6, "dotSmile", clips=[HELD("presentPlate")])], cam([0, 3.8, -6], [1.6, 4.4, 7.5], push=0.05),
  vfx=[props(*BOOK(0.7, 3.25, -4.6, "#3a6ae8"), *DRAGON(1.0, 3.6, -4.6, fd(16, 21), 0.7, 1, (0.4, 1.0, 0)))])
# 23 Mom read three. Three dragons.
S("mom", at(23), SK, [A("mom", 0, -6, 6, "laugh")], cam([0, 4.4, -6], [1.8, 4.8, 8.5], push=0.05),
  vfx=[props(*DRAGON(-2.2, 4.4, -5, fd(23, 26), 0.8, 2, (0, 0.5, 0)), *DRAGON(0, 6.2, -5.4, fd(23, 26) + 6, 0.8, 0, (0, 0.4, 0)), *DRAGON(2.2, 4.4, -5, fd(23, 26) + 12, 0.8, 3, (0, 0.5, 0)))])
# 28 Then Grandpa read every book in the library,
S("library", at(28), SK, [A("grandpa", 0, -6, -10, "eyesClosedTalk", clips=[HELD("presentPlate")])], cam([2.0, 4.0, -7], [-2.5, 4.8, 8.5], push=0.06),
  vfx=[props(*LIB, *BOOK(0.0, 3.25, -4.6, "#4cc46a"))])
# 36 and the sky filled up with dragons.
S("sky", at(36), SK, [A("grandpa", 0, -6, 6, "hollowShock", talk=False)], cam([0, 6.0, -14], [1.6, 3.6, 9.0], push=0.03, fov=60),
  vfx=[props(*SWARM(3, 0, fd(36, 39) + 10, 36))], crowds=TOWN(4, walk=0.0, mood="stunned"))
# 43 Now he rides one to the store.
S("ride", at(43), SK, [A("grandpa", 1.4, -6, -15, "bigHappy", talk=False, clips=[("armsUp", 44)])], cam([-0.6, 4.4, -7], [0.6, 4.8, 12], push=0.04),
  vfx=[props(*DRAGON(-2.4, 2.2, -7.0, -10, 2.4, 0, (0, 0, 0)))], crowds=TOWN(3, walk=0.0, cheer=0.5))
# 50 Did you finish a book today?
S("you", at(50), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 51)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05),
  vfx=[props(*DRAGON(2.4, 5.6, -6.4, -10, 0.7, 3, (0, 0.15, 0)))], crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/book_dragons.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
