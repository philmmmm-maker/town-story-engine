"""Writes story.json for 'Wow Gems'. usage: python3 projects/wow_gems/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
GEMC = ["#3fe0ff", "#ff4f9a", "#7bff6a", "#ffd23f", "#b06aff", "#ff6a3f"]
def GEM(x, y, z, f, c, s=1.0, **k):
    """a shiny gem: a cube stood on its corner, slowly turning, with a white glint"""
    k = dict(appear=f, **k)
    k.setdefault("spin", [0, 90, 0])
    return [dict(shape="box", pos=[x, y, z], size=[0.55 * s] * 3, color=c, glow=0.9, rotX=45, rotZ=35, **k)]
def SHOOTING(f, x0=-16, y0=24, z=-40):
    return [dict(shape="ball", pos=[x0 - 1.2 * i, y0 + 0.4 * i, z], size=[0.9 - 0.08 * i] * 3, color="#fff6c8", glow=2.5, appear=f, start=f, vel=[22, -7, 0]) for i in range(8)]
def POUR(seed, f0, f1, n):
    r = random.Random(seed); out = []
    for i in range(n):
        f = r.randint(f0, f1); s = r.uniform(0.9, 1.5)
        out += GEM(r.uniform(-9, 11), r.uniform(12, 22), r.uniform(-40, -3), f, r.choice(GEMC), s, start=f, vel=[0, -10, 0], floor=0.3 * s, spin=[0, 0, 0])
    return out
CONE = [dict(shape="cyl", pos=[-1.2, 3.95, -3.9], size=[0.32, 0.95, 0.03], color="#d8a05a"), dict(shape="ball", pos=[-1.2, 4.55, -3.9], size=[0.62] * 3, color="#ff9ac8")]
MANUAL_SFX.update({0: [SND(fd(0, 11), "pop_c", -3)], 16: [SND(fd(16, 20), "pop_c", -3)],
                   23: [SND(fd(23, 28) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   34: [SND(fd(34, 38), "whoosh_air", -3)], 40: [SND(fd(40, 42), "riser", -3)] + [SND(fd(40, 42) + 4 * i, "pop_soft", -7) for i in range(8)],
                   47: [SND(fd(47, 49), "pop_soft", -6)]})
GCAM = lambda push=0.05: cam([0.4, 3.8, -6], [1.2, 4.2, 9.5], push=push)

# 0 HOOK: a shiny gem pops out of Ash's pocket
S("hook", at(0), "street", [A("ash", -0.4, -6, 8, "hollowShock")], GCAM(0.06), vfx=[props(*GEM(1.5, 3.4, -5.2, fd(0, 11), GEMC[0]))], crowds=TOWN(2, walk=0.2))
# 16 My brother said it once. One gem.
S("bro", at(16), "street", [A("bro", -0.4, -6, 8, "dotSmile")], GCAM(), vfx=[props(*GEM(1.5, 3.4, -5.2, fd(16, 20), GEMC[1]))])
# 23 Mom watched the fireworks and said it nine times. Nine gems.
S("mom", at(23), "night", [A("mom", 0, -6, 0, "laugh", clips=[HELD("armsUp")])], cam([0, 5.2, -6], [1.2, 4.6, 11.5], push=0.04),
  vfx=[props(*[p for i in range(9) for p in GEM(-3.2 + 0.8 * i, 6.4 + 0.5 * math.sin(i * 0.8), -6.2, fd(23, 28) + 4 * i, GEMC[i % 6], 0.8)],
             *[p for j, (x, f) in enumerate(((-8, -60), (7, -40), (-3, -20), (9, 0))) for p in [dict(shape="ball", pos=[x + 2.2 * math.cos(a), 18 + 2.2 * math.sin(a), -40], size=[0.6] * 3, color=GEMC[(j + 2) % 6], glow=2.0) for a in [k * 0.63 for k in range(10)]]])])
# 34 Then Grandpa saw a shooting star,
S("star", at(34), "night", [A("grandpa", 0, -6, 0, "hollowShock", clips=[("pointUp", fd(34, 36))])], cam([0, 6.5, -8], [1.4, 3.6, 9.0], push=0.05, fov=55),
  vfx=[props(*SHOOTING(fd(34, 37)))])
# 40 and gems poured down the whole street.
S("pour", at(40), "street", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("armsUp")], talk=False)], cam([0, 5.0, -10], [1.5, 4.0, 9.0], push=0.06, fov=58),
  vfx=[props(*POUR(5, fd(40, 41), fd(40, 46), 150))], crowds=TOWN(5, walk=0.0, cheer=0.8))
# 47 Now Grandpa buys ice cream for everyone.
S("icecream", at(47), "street", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("presentPlate")])], cam([0, 4.0, -5.5], [1.0, 4.3, 8.5], push=0.04),
  vfx=[props(*CONE, *[p for i, (x, z) in enumerate(((-2.4, -4.6), (2.6, -5.0), (-3.2, -7.0), (3.4, -7.5))) for p in GEM(x, 0.35, z, -10, GEMC[i], 1.1, spin=[0, 0, 0])])], crowds=TOWN(6, walk=0.2))
# 54 Did you say wow today?
S("you", at(54), "street", [A("ash", -0.4, -6, 6, "smug", clips=[("handUpQuick", 55)])], GCAM(0.05), vfx=[props(*GEM(1.5, 3.4, -5.2, -10, GEMC[3]))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/wow_gems.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
