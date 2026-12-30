"""Writes story.json for 'Cool Snowmen'. usage: python3 projects/cool_snowmen/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
HATS = ["#2a2a33", "#d23a3a", "#2a7ad6", "#2aa860"]
def MAN(x, z, f, s=1.0, hat="#2a2a33"):
    """a little snowman standing on the ground, facing the camera (+z); pops in at frame f"""
    k = dict(appear=f, start=f)
    y0 = 0.45 * s; y1 = y0 + 0.62 * s; y2 = y1 + 0.5 * s
    out = [dict(shape="ball", pos=[x, y0, z], size=[1.0 * s] * 3, color="#f4f8ff", **k),
           dict(shape="ball", pos=[x, y1, z], size=[0.74 * s] * 3, color="#f4f8ff", **k),
           dict(shape="ball", pos=[x, y2, z], size=[0.52 * s] * 3, color="#f4f8ff", **k),
           dict(shape="box", pos=[x, y2 + 0.02 * s, z + 0.3 * s], size=[0.08 * s, 0.08 * s, 0.26 * s], color="#ff8a1a", **k),
           dict(shape="cyl", pos=[x, y2 + 0.3 * s, z], size=[0.36 * s, 0.26 * s, 0.36 * s], color=hat, **k),
           dict(shape="cyl", pos=[x, y2 + 0.18 * s, z], size=[0.56 * s, 0.04 * s, 0.56 * s], color=hat, **k)]
    out += [dict(shape="ball", pos=[x + dx * s, y2 + 0.1 * s, z + 0.23 * s], size=[0.07 * s] * 3, color="#111111", **k) for dx in (-0.1, 0.1)]
    out += [dict(shape="ball", pos=[x, y1 + dy * s, z + 0.36 * s], size=[0.07 * s] * 3, color="#111111", **k) for dy in (-0.12, 0.1)]
    return out
def ARMY(seed, f0, f1, n=40, zr=(-26, -2), xr=(-9, 9), skip=None):
    r = random.Random(seed); out = []
    for i in range(n):
        x, z = r.uniform(*xr), r.uniform(*zr)
        if skip and abs(x - skip[0]) < 1.6 and abs(z - skip[1]) < 1.6: continue
        out += MAN(x, z, r.randint(f0, f1), r.uniform(0.9, 1.4), r.choice(HATS))
    return out
MANUAL_SFX.update({0: [SND(fd(0, 10), "pop_c", -3)], 16: [SND(fd(16, 21), "pop_c", -3)],
                   23: [SND(fd(23, 29) + 5 * i, "pop_c", -5 - i) for i in range(4)],
                   31: [SND(fd(31, 35) + 8 * i, "pop_soft", -6) for i in range(5)], 42: [SND(fd(42, 46), "riser", -2), SND(fd(42, 49), "whoosh_air", -2)],
                   51: [SND(fd(51, 54), "pop_soft", -5)]})

# 0 HOOK: a tiny snowman pops up next to Ash
S("hook", at(0), "street", [A("ash", -0.8, -6, 10, "bigHappy", clips=[("pointUp", 9)])], cam([0.2, 3.4, -6], [1.2, 4.0, 9.5], push=0.06),
  vfx=[props(*MAN(1.4, -5.6, fd(0, 10), 1.1))], crowds=TOWN(2, walk=0.2))
# 16 My brother said it once. One snowman.
S("bro", at(16), "street", [A("bro", -0.8, -6, 10, "dotSmile")], cam([0.2, 3.4, -6], [1.2, 4.0, 9.5], push=0.04),
  vfx=[props(*MAN(1.4, -5.6, fd(16, 21), 1.1, "#d23a3a"))])
# 23 Mom said it about my drawing. Four snowmen.
S("mom", at(23), "street", [A("mom", 0, -7, 0, "laugh", clips=[HELD("presentPlate")])], cam([0, 3.4, -6], [1.2, 4.2, 10.5], push=0.04),
  vfx=[props(dict(shape="box", pos=[0, 3.5, -5.5], size=[1.0, 0.8, 0.05], color="#fffbe8"), dict(shape="ball", pos=[-0.15, 3.55, -5.45], size=[0.3, 0.3, 0.02], color="#ff6a3a"),
             *[p for i in range(4) for p in MAN([-2.9, -1.7, 1.7, 2.9][i], -5.4, fd(23, 29) + 5 * i, 0.9, HATS[i])])], crowds=TOWN(3, walk=0.2))
# 31 Then Grandpa said cool about every single thing at the fair,
S("grandpa", at(31), "plaza", [A("grandpa", 0, -6, 0, "bigHappy", clips=[("pointUp", 33)])], cam([0, 3.8, -6], [1.6, 4.4, 10.0], push=0.06),
  vfx=[props(*ARMY(1, fd(31, 34), fd(31, 41), 10, zr=(-9, -3), xr=(-5, 5), skip=(0, -6)))], crowds=TOWN(4, walk=0.4))
# 42 and the whole street turned into a snowman army.
S("army", at(42), "street", [A("grandpa", 0, -6, 0, "hollowShock", clips=[HELD("armsUp")], talk=False)], cam([0, 3.0, -8], [2.5, 7.5, 12.0], push=0.08),
  vfx=[props(*ARMY(2, -10, fd(42, 49), 70, skip=(0, -6)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 51 Now he says awesome instead.
S("awesome", at(51), "street", [A("grandpa", 0, -6, 0, "smug", clips=[("handUpQuick", 53)])], cam([0, 4.4, -6], [1.2, 4.6, 8.0], push=0.04),
  vfx=[props(*MAN(2.2, -6.4, -10, 1.0))])
# 56 Did you say cool today?
S("you", at(56), "street", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 57)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/cool_snowmen.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
