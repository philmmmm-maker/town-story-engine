"""Writes story.json for 'Hooray Hats'. usage: python3 projects/hooray_hats/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
COLS = ["#ff5fa2", "#ffd23f", "#3fd6ff", "#7be04a", "#a05fff", "#ff8a3d"]
def HAT(x, y, z, f, c, s=1.0, **k):
    """a party hat (cone + pompom) whose base sits at height y, popping in at frame f"""
    k = dict(appear=f, **k)
    return [dict(shape="cyl", pos=[x, y + 0.5 * s, z], size=[0.03 * s, 1.0 * s, 0.45 * s], color=c, **k),
            dict(shape="cyl", pos=[x, y + 0.08 * s, z], size=[0.47 * s, 0.12 * s, 0.47 * s], color="#ffffff", **k),
            dict(shape="ball", pos=[x, y + 1.02 * s, z], size=[0.26 * s] * 3, color="#ffffff", **k)]
HEAD = 5.15
def ONHEAD(x, z, f, c=0): return HAT(x, HEAD, z, f, COLS[c % 6])
def STACK(x, z, frames, gap=0.5):
    return [p for i, f in enumerate(frames) for p in HAT(x, HEAD + gap * i, z, f, COLS[i % 6])]
def HATRAIN(seed, f0, f1, n):
    r = random.Random(seed); out = []
    for i in range(n):
        f = r.randint(f0, f1)
        out += HAT(r.uniform(-14, 14), r.uniform(14, 24), r.uniform(-40, -4), f, r.choice(COLS), r.uniform(0.9, 1.4), start=f, vel=[0, -7, 0], floor=0.1, rotZ=r.uniform(-25, 25))
    return out
TV = [dict(shape="box", pos=[3.2, 3.0, -8.5], size=[3.0, 1.9, 0.2], color="#1a1a1e"), dict(shape="box", pos=[3.2, 3.0, -8.38], size=[2.7, 1.6, 0.04], color="#3fbf4f", glow=1.0),
      dict(shape="ball", pos=[3.4, 2.7, -8.33], size=[0.22] * 3, color="#ffffff", glow=0.6)]
CARD = [dict(shape="box", pos=[0, 3.3, -4.5], size=[1.5, 1.5, 0.08], color="#fff6e0")] + \
       [dict(shape="cyl", pos=[-0.45 + 0.45 * i, 3.75 - 0.45 * j, -4.44], size=[0.15, 0.04, 0.15], color="#e23a3a" if j == 1 or (i + j) % 3 == 0 else "#c9c2b0", rotX=90) for i in range(3) for j in range(3)]
BALLOONS = [p for i, (x, y, c) in enumerate([(-3.2, 6.2, 0), (-2.4, 7.0, 1), (2.6, 6.6, 2), (3.4, 7.4, 4)])
            for p in (dict(shape="ball", pos=[x, y, -7], size=[0.9, 1.1, 0.9], color=COLS[c]), dict(shape="cyl", pos=[x, y - 1.9, -7], size=[0.02, 2.6, 0.02], color="#eeeeee"))]
MANUAL_SFX.update({0: [SND(fd(0, 11), "pop_c", -3)], 15: [SND(fd(15, 19), "pop_c", -3)],
                   22: [SND(fd(22, 27) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   34: [SND(fd(34, 36), "riser", -4)], 39: [SND(fd(39, 42), "whoosh_air", -1)] + [SND(fd(39, 42) + 5 * i, "pop_soft", -7) for i in range(6)],
                   48: [SND(fd(48, 50), "pop_soft", -6)]})
HCAM = lambda push=0.05: cam([0, 4.4, -6], [1.2, 4.6, 9.0], push=push)

# 0 HOOK: a party hat pops onto Ash's head
S("hook", at(0), "street", [A("ash", 0, -6, 6, "bigHappy", clips=[("armsUp", fd(0, 7))])], HCAM(0.06), vfx=[props(*ONHEAD(0, -6, fd(0, 11), 0))], crowds=TOWN(2, walk=0.2))
# 15 My brother said it once. One hat.
S("bro", at(15), "street", [A("bro", 0, -6, 8, "dotSmile")], HCAM(), vfx=[props(*ONHEAD(0, -6, fd(15, 19), 2))])
# 22 Mom watched a soccer game and said it nine times. Nine hats.
S("mom", at(22), "kitchen", [A("mom", 0, -6, 0, "laugh", clips=[HELD("armsUp")])], cam([0.6, 6.2, -6], [1.4, 5.8, 10.0], push=0.03, fov=55),
  vfx=[props(*TV, *STACK(0, -6, [fd(22, 27) + 4 * i for i in range(9)]))])
# 34 Then Grandpa won at bingo,
S("bingo", at(34), "kitchen", [A("grandpa", 0, -6, 0, "laugh", clips=[HELD("presentPlate")])], cam([0, 3.8, -6], [1.0, 4.0, 8.0], push=0.06),
  vfx=[props(*CARD)])
# 39 and party hats rained down on the whole town.
S("rain", at(39), "plaza", [A("grandpa", 0, -6, 0, "hollowShock", clips=[HELD("armsUp")], talk=False)], cam([0, 6.0, -10], [1.5, 3.4, 9.0], push=0.06, fov=58),
  vfx=[props(*ONHEAD(0, -6, -10, 1), *HATRAIN(3, fd(39, 41), fd(39, 47), 70))], crowds=TOWN(5, walk=0.0, cheer=0.8))
# 48 Now Grandpa throws a party every Friday.
S("party", at(48), "dusk", [A("grandpa", -2.2, -6, 12, "bigHappy", clips=[("wave", fd(48, 50))]), A("bro", 2.6, -5.5, -25, "laugh", talk=False)], cam([0.2, 4.6, -6], [1.4, 4.8, 12.0], push=0.04),
  vfx=[props(*ONHEAD(-2.2, -6, -10, 1), *ONHEAD(2.6, -5.5, -10, 2), *BALLOONS)], crowds=TOWN(6, walk=0.1, cheer=0.6))
# 55 Did you say hooray today?
S("you", at(55), "street", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 56)])], med(0, -6, side=1.2, dist=12, ty=4.6, push=0.05),
  vfx=[props(*ONHEAD(0, -6, -10, 0))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/hooray_hats.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
