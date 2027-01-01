"""Writes story.json for 'Honk Geese'. usage: python3 projects/honk_geese/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
def GOOSE(x, z, f, s=1.3, d=1, hat=False):
    """a small white goose seen from the side, head toward +x (d=1) or -x (d=-1)"""
    k = dict(appear=f)
    out = [dict(shape="ball", pos=[x, 0.75 * s, z], size=[1.0 * s, 0.6 * s, 0.6 * s], color="#f6f6f2", **k),
           dict(shape="box", pos=[x - d * 0.5 * s, 0.85 * s, z], size=[0.3 * s, 0.2 * s, 0.35 * s], color="#e4e4de", rotZ=d * 25, **k),
           dict(shape="cyl", pos=[x + d * 0.42 * s, 1.2 * s, z], size=[0.09 * s, 0.6 * s, 0.11 * s], color="#f6f6f2", rotZ=-d * 15, **k),
           dict(shape="ball", pos=[x + d * 0.5 * s, 1.55 * s, z], size=[0.3 * s] * 3, color="#f6f6f2", **k),
           dict(shape="cyl", pos=[x + d * 0.75 * s, 1.52 * s, z], size=[0.03 * s, 0.25 * s, 0.08 * s], color="#f49a20", rotZ=d * 90, **k),
           *[dict(shape="ball", pos=[x + d * 0.56 * s, 1.6 * s, z + dz * s], size=[0.06 * s] * 3, color="#1a1a1a", **k) for dz in (-0.14, 0.14)],
           *[dict(shape="cyl", pos=[x + dx * s, 0.22 * s, z], size=[0.04 * s, 0.45 * s, 0.04 * s], color="#f49a20", **k) for dx in (-0.12, 0.12)],
           *[dict(shape="box", pos=[x + dx * s + d * 0.08 * s, 0.02, z], size=[0.22 * s, 0.04, 0.18 * s], color="#f49a20", **k) for dx in (-0.12, 0.12)]]
    if hat:
        out += [dict(shape="cyl", pos=[x + d * 0.5 * s, 1.88 * s, z], size=[0.02 * s, 0.35 * s, 0.16 * s], color="#e84a4a", **k)]
    return out
def FLOCK(seed, f0, f1, n, x=(-12, 12), z=(-40, -2), avoid=None):
    r = random.Random(seed); out = []
    while n > 0:
        px, pz = r.uniform(*x), r.uniform(*z)
        if avoid and abs(px - avoid[0]) < 1.8 and abs(pz - avoid[1]) < 1.6: continue
        out += GOOSE(px, pz, r.randint(f0, f1), r.uniform(1.0, 1.6), r.choice((1, -1))); n -= 1
    return out
CAR = [dict(shape="box", pos=[0, 1.2, -4.6], size=[4.4, 1.2, 2.2], color="#3a8ee0"), dict(shape="box", pos=[-0.2, 2.2, -4.6], size=[2.4, 0.9, 2.0], color="#3a8ee0"),
       dict(shape="box", pos=[-0.2, 2.2, -3.58], size=[2.1, 0.7, 0.05], color="#bfe4ff", opacity=0.6)] + \
      [dict(shape="cyl", pos=[wx, 0.5, wz], size=[0.5, 0.35, 0.5], color="#222226", rotX=90) for wx in (-1.4, 1.4) for wz in (-3.5, -5.7)]
PARK = [dict(shape="box", pos=[0, 0.03, -12], size=[40, 0.06, 30], color="#6cbf4a")] + [p for x, z in ((-5, -10), (5.5, -11), (-8, -18), (7, -20), (-2, -24), (3, -16)) for p in (dict(shape="cyl", pos=[x, 1.2, z], size=[0.3, 2.4, 0.35], color="#7a5230"), dict(shape="ball", pos=[x, 3.4, z], size=[2.4, 2.2, 2.4], color="#3f9a3a"))] + \
       [dict(shape="cyl", pos=[x, 0.35, -8.5], size=[0.08, 0.7, 0.08], color="#8a6a40") for x in (-3, -1.5, 1.5, 3)] + [dict(shape="box", pos=[-2.25, 0.55, -8.5], size=[1.8, 0.12, 0.5], color="#b07a40"), dict(shape="box", pos=[2.25, 0.55, -8.5], size=[1.8, 0.12, 0.5], color="#b07a40")]
PARADE = [p for i in range(7) for p in GOOSE(-2.0 - 1.5 * i, -6.0 - 0.9 * i, -10, 1.2, 1, hat=True)]
MANUAL_SFX.update({0: [SND(fd(0, 11), "pop_c", -3)], 15: [SND(fd(15, 19), "pop_c", -3)],
                   22: [SND(fd(22, 27) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   34: [SND(fd(34, 36), "pop_c", -3)], 41: [SND(fd(41, 43) + 4 * i, "pop_soft", -6 - i * 0.2) for i in range(10)],
                   47: [SND(fd(47, 49), "bell_pop", -6)]})
MCAM = lambda push=0.05: cam([0.6, 3.0, -5.5], [1.4, 3.8, 9.5], push=push)

# 0 HOOK: a tiny goose waddles up next to Ash
S("hook", at(0), "street", [A("ash", -1.0, -6, 10, "hollowShock")], MCAM(0.06), vfx=[props(*GOOSE(2.0, -4.6, fd(0, 11), 1.4, -1))], crowds=TOWN(2, walk=0.2))
# 15 My brother said it once. One goose.
S("bro", at(15), "street", [A("bro", -1.0, -6, 10, "bigHappy")], MCAM(), vfx=[props(*GOOSE(2.0, -4.6, fd(15, 19), 1.4, -1))])
# 22 Mom drove to the store and said it nine times. Nine geese.
S("mom", at(22), "street", [A("mom", 3.6, -6.5, -20, "laugh")], cam([0.6, 3.2, -5.5], [1.4, 4.2, 11.5], push=0.04),
  vfx=[props(*CAR, *[p for i in range(9) for p in GOOSE(-4.2 + 1.05 * i, -2.4 + 0.7 * (i % 2), fd(22, 27) + 4 * i, 0.9, 1 if i < 5 else -1)])], crowds=TOWN(3, walk=0.2))
# 34 Then Grandpa honked it at the park,
S("park", at(34), "river", [A("grandpa", 0, -6, 0, "scream", clips=[HELD("armsUp")])], cam([0, 3.4, -6], [1.0, 4.6, 9.5], push=0.06, shake=IMPACT(fd(34, 36))),
  vfx=[props(*PARK, *GOOSE(-2.4, -4.6, fd(34, 37), 1.3, 1), *GOOSE(2.5, -4.8, fd(34, 38), 1.3, -1))])
# 41 and geese filled the whole town.
S("fill", at(41), "plaza", [A("grandpa", 0, -6, 0, "hollowShock", clips=[HELD("armsUp")], talk=False)], cam([0, 3.0, -12], [1.5, 6.5, 9.0], push=0.06, fov=58),
  vfx=[props(*FLOCK(4, fd(41, 42), fd(41, 46), 120, avoid=(0, -6)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 47 Now Grandpa leads a goose parade every Sunday.
S("parade", at(47), "street", [A("grandpa", 1.0, -5.0, 25, "bigHappy", clips=[("wave", 48)])], cam([-1.5, 3.2, -7], [2.5, 4.6, 9.0], push=0.04),
  vfx=[props(*PARADE)], crowds=TOWN(6, walk=0.0))
# 55 Did you say honk today?
S("you", at(55), "street", [A("ash", -1.0, -6, 8, "smug", clips=[("handUpQuick", 56)])], MCAM(0.05), vfx=[props(*GOOSE(2.0, -4.6, -10, 1.4, -1))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/honk_geese.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
