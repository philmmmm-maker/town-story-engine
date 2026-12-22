"""Writes story.json for 'Bored Snails'. usage: python3 projects/snails/make_story.py (from the studio folder)"""
import os, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

SHELLS = ["#c8742a", "#b05a24", "#d8902e", "#a8642c"]
def SNAIL(x, z, s=1.0, appear=None, vz=0.0, col=0, start=None):
    """a snail crawling toward +Z (the camera); vz = units per second"""
    mv = {} if not vz else dict(vel=[0, 0, vz], start=appear or 0 if start is None else start)
    ap = {} if appear is None else dict(appear=appear)
    k = dict(**ap, **mv)
    return [dict(shape="box", pos=[x, 0.16 * s, z], size=[0.55 * s, 0.32 * s, 1.5 * s], color="#c8c070", **k),
            dict(shape="ball", pos=[x, 0.72 * s, z - 0.2 * s], size=[0.5 * s, 1.0 * s, 1.0 * s], color=SHELLS[col % 4], **k),
            dict(shape="ball", pos=[x + 0.02 * s, 0.75 * s, z - 0.2 * s], size=[0.52 * s, 0.5 * s, 0.5 * s], color="#7a4420", **k),
            dict(shape="cyl", pos=[x - 0.14 * s, 0.55 * s, z + 0.65 * s], size=[0.05 * s, 0.5 * s], color="#c8c070", **k),
            dict(shape="cyl", pos=[x + 0.14 * s, 0.55 * s, z + 0.65 * s], size=[0.05 * s, 0.5 * s], color="#c8c070", **k),
            dict(shape="ball", pos=[x - 0.14 * s, 0.82 * s, z + 0.65 * s], size=[0.13 * s, 0.13 * s, 0.13 * s], color="#202020", **k),
            dict(shape="ball", pos=[x + 0.14 * s, 0.82 * s, z + 0.65 * s], size=[0.13 * s, 0.13 * s, 0.13 * s], color="#202020", **k)]
def HERD(x, z, n, w=6.0, d=8.0, seed=1, vz=0.0, appear=None, stagger=2, s=1.0):
    """n snails in a loose patch behind (x, z): w wide, d deep"""
    r = random.Random(seed); it = []
    for i in range(n):
        it += SNAIL(x + r.uniform(-w / 2, w / 2), z - r.uniform(0.8, d), s * r.uniform(0.85, 1.15), None if appear is None else appear + i * stagger, vz, i)
    return it
POPS = lambda f0, n, step: [{"type": ["pop", "pop_b", "pop_c"][i % 3], "at": (f0 + i * step) / 30, "gain": 0} for i in range(n)]
X, Z = 0.0, -6.0
MANUAL_SFX.update({9: POPS(2, 1, 1), 20: POPS(2, 1, 1), 28: POPS(2, 5, 3), 30: POPS(2, 10, 2), 37: [{"type": "crowd_cheer", "at": 0.2, "dur": "shot", "gain": -18}], 47: POPS(15, 1, 1)})

# 0 In this town, every time you say I'm bored,   HOOK: the brother trudges toward us with a herd of snails behind
S("hook", at(0), "street", [A("bro", X, -16, 0, "deadpan", clips=[("walk", -1000)], talk=False, path=[{"f": 0, "pos": [X, -16]}, {"f": 70, "pos": [X, -10]}])],
  cam([X, 1.5, -15], [X + 7, 9.0, -2], push=0.08), vfx=[props(*HERD(X, -16.5, 22, w=9, d=7, seed=2, vz=2.6, s=1.4))], crowds=SIDES(2, walk=0.0, mood="stunned"))
# 9 a snail starts following you.
S("rule", at(9), "street", [A("ash", X, Z, 8, "worried", talk=False)], med(X, Z + 1, side=1.5, dist=12, ty=3.2, push=0.06), vfx=[props(*SNAIL(-1.2, Z + 1.0, 1.2, 2, 0.5))], crowds=TOWN(3, walk=0.3))
# 14 My brother said it at breakfast.
S("breakfast", at(14), "kitchen", [A("bro", 0, -6, 10, "deadpan")], med(0, -6, side=1.5, dist=12, ty=5.0, push=0.06), vfx=[props(*DINNER(0, -3.8, dish=False))])
# 20 One snail.
S("one", at(20), "kitchen", [A("bro", 0, -6, 10, "blank", talk=False)], med(0, -5, side=1.5, dist=12, ty=3.0, push=0.05), vfx=[props(*SNAIL(1.6, -4.4, 1.2, 2, 0.3))])
# 22 He said it at the park.
S("park", at(22), "plaza", [A("bro", X, -4, 10, "deadpan", clips=[("handUpQuick", 24)])], med(X, -4, side=1.5, dist=12.5, ty=5.0, push=0.06))
# 28 Five snails.
S("five", at(28), "plaza", [A("bro", X, -4, 10, "blank", talk=False)], med(X, -3, side=1.5, dist=13, ty=3.2, push=0.05),
  vfx=[props(*SNAIL(-2.4, -2.6, 1.1, 2, 0.3, 0), *SNAIL(-1.2, -1.8, 1.1, 5, 0.3, 1), *SNAIL(1.2, -1.8, 1.1, 8, 0.3, 2), *SNAIL(2.4, -2.6, 1.1, 11, 0.3, 3), *SNAIL(0.2, -1.2, 1.1, 14, 0.3, 0))])
# 30 Then he said it all day long.
S("allday", at(30), "dusk", [A("bro", X, Z, 10, "deadpan", clips=[("handUpQuick", 31)])], med(X, Z + 1, side=-1.5, dist=13, ty=4.0, push=0.06),
  vfx=[props(*HERD(X, Z + 3.5, 10, w=7, d=6, seed=4, appear=2, stagger=2))])
# 37 Now a hundred snails follow him everywhere.
S("hundred", at(37), "street", [A("bro", X, -18, 0, "deadpan", clips=[("walk", -1000)], talk=False, path=[{"f": 0, "pos": [X, -18]}, {"f": 72, "pos": [X, -12]}])],
  cam([X, 3, -18], [X + 9, 12, 8], push=0.06), vfx=[props(*HERD(X, -19.5, 100, w=14, d=26, seed=5, vz=2.5, s=0.9))], crowds=SIDES(4, walk=0.0, mood="stunned"))
# 44 Very, very slowly.   (low, close on the snails creeping)
S("slowly", at(44), "street", [A("bro", X + 2.5, -6, -20, "blank", talk=False)], cam([X - 1, 1.4, -10], [X + 0.5, 2.0, -1], push=0.04), vfx=[props(*HERD(X - 1, -8.5, 14, w=6, d=7, seed=6, vz=0.25, s=1.3))])
# 47 Have you said I'm bored today?
S("you", at(47), "street", [A("ash", X, Z, 6, "smug", clips=[("handUpQuick", 48)])], med(X, Z + 1, side=1.2, dist=12, ty=3.8, push=0.05), vfx=[props(*SNAIL(1.4, Z + 1.2, 1.2, 15, 0.4))], crowds=TOWN(3, walk=0.3))

story = {"audio": "audio/snails.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
