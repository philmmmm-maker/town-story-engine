"""Writes story.json for 'Mmm Pancakes'. usage: python3 projects/mmm_pancakes/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
CAKE = ["#e0a24a", "#d2933c"]
PY, PZ = 3.3, -4.5          # the held plate's centre (actor at z -6, presentPlate)
def PLATE(x=0): return [dict(shape="cyl", pos=[x, PY, PZ], size=[0.8, 0.06, 0.8], color="#fafafa")]
def CAKES(x, frames, syrup=True):
    """pancakes dropping onto the plate one by one, each landing on the last"""
    out = []
    for i, f in enumerate(frames):
        y = PY + 0.1 + 0.13 * i
        out.append(dict(shape="cyl", pos=[x, y + 3.0, PZ], size=[0.62, 0.12, 0.62], color=CAKE[i % 2], appear=f, start=f, vel=[0, -9, 0], floor=y))
    if syrup and frames:
        y = PY + 0.1 + 0.13 * (len(frames) - 1) + 0.07
        out.append(dict(shape="cyl", pos=[x, y + 3.0, PZ], size=[0.5, 0.03, 0.5], color="#8a4a14", appear=frames[-1], start=frames[-1], vel=[0, -9, 0], floor=y))
    return out
def TOWER(x, z, f0, f1, n, r=1.7):
    out = []
    for i in range(n):
        f = f0 + int((f1 - f0) * i / n)
        out.append(dict(shape="cyl", pos=[x, 0.22 + 0.44 * i, z], size=[r, 0.4, r], color=CAKE[i % 2], appear=f))
    return out
CLOUDS = [dict(shape="ball", pos=[x, y, -9], size=[s * 1.8, s, s], color="#ffffff", glow=0.5) for x, y, s in ((-4.5, 19, 2.6), (2.0, 20, 3.0), (-0.5, 22, 2.2), (4.5, 18, 2.0))]
JAM = [dict(shape="ball", pos=[0.1 + dx, PY + 0.35, PZ + dz], size=[0.22] * 3, color="#3a4ad6") for dx, dz in ((-0.2, 0), (0.15, 0.1), (0, -0.15), (0.25, -0.1))]
MANUAL_SFX.update({0: [SND(fd(0, 10), "pop_c", -3)], 14: [SND(fd(14, 18), "pop_c", -3)],
                   21: [SND(fd(21, 26) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   32: [SND(fd(32, 34), "pop_soft", -4)], 38: [SND(fd(38, 41), "riser", -2)],
                   46: [SND(fd(46, 50), "pop_soft", -6)]})
PCAM = lambda push=0.05: cam([0, 3.8, -5.5], [1.0, 4.2, 8.0], push=push)

# 0 HOOK: a pancake lands on Ash's plate
S("hook", at(0), "kitchen", [A("ash", 0, -6, 0, "bigHappy", clips=[HELD("presentPlate")])], PCAM(0.06), vfx=[props(*PLATE(), *CAKES(0, [fd(0, 10)]))])
# 14 My brother said it once. One pancake.
S("bro", at(14), "kitchen", [A("bro", 0, -6, 0, "dotSmile", clips=[HELD("presentPlate")])], PCAM(), vfx=[props(*PLATE(), *CAKES(0, [fd(14, 18)]))])
# 21 Mom tasted the syrup and said it nine times. Nine pancakes.
S("mom", at(21), "kitchen", [A("mom", 0, -6, 0, "laugh", clips=[HELD("presentPlate")])], cam([-0.4, 4.2, -5.5], [1.0, 5.6, 8.5], push=0.04),
  vfx=[props(*PLATE(-1.1), *CAKES(-1.1, [fd(21, 26) + 4 * i for i in range(9)]))])
# 32 Then Grandpa tried the blueberry jam,
S("jam", at(32), "kitchen", [A("grandpa", 0, -6, 0, "hollowShock", clips=[HELD("presentPlate")])], PCAM(0.06),
  vfx=[props(*PLATE(), *CAKES(0, [-10], syrup=False), *JAM)])
# 38 and his pancakes piled up past the clouds.
S("tower", at(38), "plaza", [A("grandpa", 2.6, -5, -20, "hollowShock", clips=[HELD("armsUp")], talk=False)], cam([0, 15.0, -9], [2.5, 2.0, 12.0], push=0.05, fov=62),
  vfx=[props(*TOWER(-1.5, -9, fd(38, 40), fd(38, 45), 80), *CLOUDS)], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 46 Now the whole town eats breakfast at his house.
S("breakfast", at(46), "plaza", [A("grandpa", 1.8, -5, -15, "bigHappy", clips=[("wave", fd(46, 49))])], cam([0, 6.0, -8], [1.5, 4.4, 12.0], push=0.04, fov=55),
  vfx=[props(*TOWER(-2.2, -10, -40, -20, 40))], crowds=TOWN(6, walk=0.2, cheer=0.6))
# 55 Did you say mmm today?
S("you", at(55), "kitchen", [A("ash", 0, -6, 0, "smug", clips=[HELD("presentPlate")])], PCAM(0.05), vfx=[props(*PLATE(), *CAKES(0, [-10, -10, -10]))])

story = {"audio": "audio/mmm_pancakes.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
