"""Writes story.json for 'Yikes Ghosts'. usage: python3 projects/yikes_ghosts/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
def GHOST(x, y, z, f, s=1.0, rise=0.5, drift=0.0):
    """a tiny friendly ghost facing the camera (+z), floating up from frame f"""
    k = dict(appear=f, start=f, vel=[drift, rise, 0])
    return [dict(shape="ball", pos=[x, y + 0.1 * s, z], size=[0.9 * s, 1.4 * s, 0.75 * s], color="#f6f8ff", glow=0.15, **k),
            *[dict(shape="ball", pos=[x + dx * s, y - 0.52 * s, z], size=[0.3 * s] * 3, color="#f6f8ff", glow=0.15, **k) for dx in (-0.26, 0, 0.26)],
            *[dict(shape="ball", pos=[x + dx * s, y + 0.3 * s, z + 0.34 * s], size=[0.13 * s, 0.17 * s, 0.06 * s], color="#1a1a2a", **k) for dx in (-0.15, 0.15)],
            dict(shape="ball", pos=[x, y + 0.05 * s, z + 0.36 * s], size=[0.12 * s, 0.1 * s, 0.05 * s], color="#1a1a2a", **k)]
def SKYFULL(seed, f0, f1, n):
    r = random.Random(seed); out = []
    for i in range(n):
        out += GHOST(r.uniform(-12, 12), r.uniform(4, 16), r.uniform(-30, -8), r.randint(f0, f1), r.uniform(1.0, 1.8), r.uniform(0.2, 0.8), r.uniform(-0.3, 0.3))
    return out
CAMPFIRE = lambda x, z: [props(*[dict(shape="cyl", pos=[x + dx, 0.15, z], size=[0.25, 1.2, 0.25], color="#5a3a1a", rotZ=r) for dx, r in ((-0.2, 70), (0.2, -70))])] + flames([(x, 0.5, z)], size=1.6, light=5)
TV = [dict(shape="box", pos=[0, 2.6, -2.8], size=[2.4, 1.5, 0.2], color="#1a1a1e"), dict(shape="box", pos=[0, 2.6, -2.68], size=[2.1, 1.25, 0.04], color="#6a8aff", glow=1.2)]
MANUAL_SFX.update({0: [SND(fd(0, 11), "pop_c", -3)], 14: [SND(fd(14, 19), "pop_c", -3)],
                   21: [SND(fd(21, 29) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   33: [SND(fd(33, 37), "riser", -4)], 42: [SND(fd(42, 45), "whoosh_air", -1)] + [SND(fd(42, 45) + 4 * i, "pop_soft", -7) for i in range(6)],
                   50: [SND(fd(50, 52), "pop_soft", -6)]})
GCAM = lambda push=0.05: cam([0, 4.6, -6], [1.2, 4.6, 9.0], push=push)

# 0 HOOK: a tiny ghost floats out of Ash
S("hook", at(0), "night", [A("ash", -0.6, -6, 8, "hollowShock")], GCAM(0.06), vfx=[props(*GHOST(1.0, 4.4, -5.5, fd(0, 11), 0.9))], crowds=TOWN(2, walk=0.1))
# 14 My brother said it once. One ghost.
S("bro", at(14), "night", [A("bro", -0.6, -6, 8, "nervous")], GCAM(), vfx=[props(*GHOST(1.0, 4.4, -5.5, fd(14, 19), 0.9))])
# 21 Mom watched a scary movie and said it nine times. Nine ghosts.
S("mom", at(21), "kitchen", [A("mom", 0, -6.5, 0, "scream", clips=[HELD("armsUp")])], cam([0, 4.2, -6], [1.6, 4.4, 9.5], push=0.04),
  vfx=[props(*[p for i in range(9) for p in GHOST(-3 + 0.75 * i, 5.4 + 0.6 * (i % 2), -6.4, fd(21, 29) + 4 * i, 0.7, 0.3)])])
# 33 Then Grandpa told a spooky story at the campfire,
S("campfire", at(33), "night", [A("grandpa", -1.2, -6, 15, "smug", clips=[("handUpQuick", 36)]), A("bro", 2.4, -5.5, -30, "worried", talk=False)],
  cam([0.4, 3.2, -6], [1.6, 4.0, 8.5], push=0.06), vfx=CAMPFIRE(0.6, -4.6) + [props(*SKYFULL(1, fd(33, 37), fd(33, 41), 4))])
# 42 and the whole sky filled up with ghosts.
S("sky", at(42), "night", [A("grandpa", 0, -6, 0, "hollowShock", clips=[HELD("armsUp")], talk=False)], cam([0, 7.0, -10], [1.5, 3.0, 9.0], push=0.06, fov=58),
  vfx=CAMPFIRE(1.6, -4.6) + [props(*SKYFULL(2, -20, fd(42, 49), 70))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 50 Now the ghosts come to him for bedtime stories.
S("bedtime", at(50), "night", [A("grandpa", -1.2, -6, 15, "bigHappy", clips=[HELD("presentPlate")])], cam([0, 3.8, -6], [1.2, 4.2, 9.0], push=0.04),
  vfx=[props(dict(shape="box", pos=[-0.6, 3.3, -4.9], size=[0.9, 0.7, 0.12], color="#c83a3a"), dict(shape="box", pos=[-0.6, 3.3, -4.83], size=[0.8, 0.6, 0.04], color="#fff6e0"),
             *[p for i in range(4) for p in GHOST([1.2, 2.2, 1.6, 2.8][i], [1.2, 1.4, 2.6, 2.4][i], [-4.8, -5.4, -5.8, -4.6][i], -10, 0.75, 0.0)])])
# 59 Did you say yikes today?
S("you", at(59), "night", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 60)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05),
  vfx=[props(*GHOST(2.2, 5.6, -6.4, -10, 0.7, 0.1))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/yikes_ghosts.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
