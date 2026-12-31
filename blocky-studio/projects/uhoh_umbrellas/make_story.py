"""Writes story.json for 'Uh Oh Umbrellas'. usage: python3 projects/uhoh_umbrellas/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
COLS = ["#ff5f7a", "#ffd23f", "#3fb6ff", "#7be04a", "#a05fff", "#ff8a3d"]
def UMB(x, y, z, f, c, s=1.0, **k):
    """an open umbrella: canopy (wide cone) whose rim sits at height y, a stick and a tip"""
    k = dict(appear=f, **k)
    return [dict(shape="cyl", pos=[x, y + 0.4 * s, z], size=[0.06 * s, 0.8 * s, 1.6 * s], color=c, **k),
            dict(shape="cyl", pos=[x, y - 0.4 * s, z], size=[0.05 * s, 1.6 * s, 0.05 * s], color="#3a3a3a", **k),
            dict(shape="ball", pos=[x, y + 0.85 * s, z], size=[0.16 * s] * 3, color="#3a3a3a", **k)]
OVER = 6.4
def SKYFULL(seed, f0, f1, n):
    r = random.Random(seed); out = []
    for i in range(n):
        f = r.randint(f0, f1)
        out += UMB(r.uniform(-14, 14), r.uniform(7, 20), r.uniform(-40, -8), f, r.choice(COLS), r.uniform(0.9, 1.5), start=f, vel=[r.uniform(-0.4, 0.4), r.uniform(0.3, 0.8), 0], rotZ=r.uniform(-15, 15))
    return out
def RAIN(seed, n, z0=-14, z1=-2):
    r = random.Random(seed)
    out = []
    for _ in range(n):
        f = r.randint(-30, 80)
        out.append(dict(shape="box", pos=[r.uniform(-7, 7), r.uniform(10, 16), r.uniform(z0, z1)], size=[0.06, 0.7, 0.06], color="#bfe0ff", opacity=0.9, appear=f, start=f, vel=[0, -16, 0], floor=-5))
    return out
PAINT = [dict(shape="cyl", pos=[1.6, 0.6, -4.6], size=[0.5, 1.0, 0.45], color="#d8d8d8", rotZ=80), dict(shape="cyl", pos=[0.6, 0.03, -4.4], size=[1.4, 0.04, 1.0], color="#3fb6ff")]
CAKE = [dict(shape="cyl", pos=[0.8, 0.25, -4.4], size=[0.9, 0.5, 0.9], color="#f7c6d9", rotZ=12), dict(shape="cyl", pos=[0.8, 0.03, -4.4], size=[1.5, 0.04, 1.2], color="#ffeef4")] + \
       [dict(shape="ball", pos=[0.8 + dx, 0.12, -4.4 + dz], size=[0.22] * 3, color="#e23a5a") for dx, dz in ((-1.0, 0.3), (1.1, 0.1), (0.4, 0.8), (-0.5, -0.5))]
MANUAL_SFX.update({0: [SND(fd(0, 11), "pop_c", -3)], 16: [SND(fd(16, 20), "pop_c", -3)],
                   23: [SND(fd(23, 28) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   34: [SND(fd(34, 36), "thud", -2)], 40: [SND(fd(40, 42), "whoosh_air", -1)] + [SND(fd(40, 42) + 5 * i, "pop_soft", -7) for i in range(6)],
                   47: [SND(fd(47, 52), "pop_soft", -6)]})
UCAM = lambda push=0.05: cam([0, 5.0, -6], [1.2, 5.0, 10.0], push=push)

# 0 HOOK: an umbrella pops open over Ash
S("hook", at(0), "street", [A("ash", 0, -6, 6, "hollowShock")], UCAM(0.06), vfx=[props(*UMB(0, OVER, -6, fd(0, 11), COLS[2]))], crowds=TOWN(2, walk=0.2))
# 16 My brother said it once. One umbrella.
S("bro", at(16), "street", [A("bro", 0, -6, 8, "nervous")], UCAM(), vfx=[props(*UMB(0, OVER, -6, fd(16, 20), COLS[0]))])
# 23 Mom spilled the paint and said it nine times. Nine umbrellas.
S("mom", at(23), "kitchen", [A("mom", -0.6, -6.5, 10, "scream", clips=[HELD("armsUp")])], cam([0, 5.4, -6], [1.4, 5.2, 12.5], push=0.03, fov=55),
  vfx=[props(*PAINT, *[p for i in range(9) for p in UMB(-0.6 + [0, -2.2, 2.2, -4.2, 4.2, -1.1, 1.1, -3.2, 3.2][i], OVER + [0, 0.4, 0.4, 0.9, 0.9, 1.9, 1.9, 2.4, 2.4][i], -7.0 - 0.1 * i, fd(23, 28) + 4 * i, COLS[i % 6], 0.9)])])
# 34 Then Grandpa dropped the birthday cake,
S("cake", at(34), "kitchen", [A("grandpa", -0.6, -6, 10, "hollowShock", clips=[HELD("armsUp")])], cam([0, 2.8, -5], [1.0, 4.2, 8.5], push=0.06), vfx=[props(*CAKE)])
# 40 and umbrellas floated over the whole town.
S("sky", at(40), "plaza", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("armsUp")], talk=False)], cam([0, 7.0, -10], [1.5, 3.4, 9.0], push=0.06, fov=58),
  vfx=[props(*UMB(0, OVER, -6, -10, COLS[1]), *SKYFULL(4, -30, fd(40, 46), 60))], crowds=TOWN(5, walk=0.0, cheer=0.7))
# 47 Now nobody in town ever gets wet.
S("dry", at(47), "street", [A("grandpa", -2.2, -6, 12, "laugh"), A("bro", 2.6, -6, -15, "bigHappy", talk=False)], cam([0.2, 4.8, -6], [1.2, 5.0, 12.5], push=0.04),
  vfx=[props(*UMB(-2.2, OVER, -6, -10, COLS[1]), *UMB(2.6, OVER, -6, -10, COLS[0]), *RAIN(7, 260))], crowds=TOWN(6, walk=0.3))
# 54 Did you say uh oh today?
S("you", at(54), "street", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 55)])], med(0, -6, side=1.2, dist=12, ty=5.0, push=0.05),
  vfx=[props(*UMB(0, OVER, -6, -10, COLS[2]))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/uhoh_umbrellas.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
