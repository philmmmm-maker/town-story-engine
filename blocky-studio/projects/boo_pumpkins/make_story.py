"""Writes story.json for 'Boo Pumpkins'. usage: python3 projects/boo_pumpkins/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
def PUMPKIN(x, z, f, s=1.0, face=True):
    """a round orange pumpkin sitting on the ground, with a stem and (optionally) a friendly carved face toward +z"""
    k = dict(appear=f)
    out = [dict(shape="ball", pos=[x, 0.55 * s, z], size=[1.4 * s, 1.1 * s, 1.3 * s], color="#f08a24", **k),
           dict(shape="cyl", pos=[x, 1.2 * s, z], size=[0.09 * s, 0.35 * s, 0.09 * s], color="#4a7a2a", **k)]
    if face:
        out += [dict(shape="box", pos=[x + dx * s, 0.7 * s, z + 0.62 * s], size=[0.2 * s, 0.2 * s, 0.06 * s], color="#2a1606", rotZ=45, **k) for dx in (-0.28, 0.28)]
        out += [dict(shape="box", pos=[x, 0.38 * s, z + 0.6 * s], size=[0.6 * s, 0.12 * s, 0.06 * s], color="#2a1606", **k)]
    return out
def PATCH(seed, f0, f1, n, x=(-13, 13), z=(-45, -3), avoid=None):
    r = random.Random(seed); out = []
    while n > 0:
        px, pz = r.uniform(*x), r.uniform(*z)
        if avoid and abs(px - avoid[0]) < 1.8 and abs(pz - avoid[1]) < 1.8: continue
        out += PUMPKIN(px, pz, r.randint(f0, f1), r.uniform(0.8, 1.5), face=r.random() < 0.5); n -= 1
    return out
CLOSET = [dict(shape="box", pos=[x, 3.3, -8.2], size=[0.4, 6.6, 0.5], color="#8a5a2a") for x in (-2.0, 2.0)] + \
         [dict(shape="box", pos=[0, 6.6, -8.2], size=[4.4, 0.4, 0.5], color="#8a5a2a"), dict(shape="box", pos=[3.4, 3.2, -7.0], size=[0.15, 6.2, 2.6], color="#b07a3a", rotY=-35)]
PIE = [dict(shape="cyl", pos=[0, 3.42, -4.5], size=[0.72, 0.2, 0.72], color="#c8873a"), dict(shape="cyl", pos=[0, 3.53, -4.5], size=[0.62, 0.04, 0.62], color="#e07a1a")]
PLATE = [dict(shape="cyl", pos=[0, 3.3, -4.5], size=[0.85, 0.06, 0.85], color="#fafafa")]
MANUAL_SFX.update({0: [SND(fd(0, 10), "pop_c", -3)], 15: [SND(fd(15, 19), "pop_c", -3)],
                   22: [SND(fd(22, 27) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   34: [SND(fd(34, 36), "whoosh_air", -2)], 41: [SND(fd(41, 43) + 4 * i, "pop_soft", -6 - i * 0.2) for i in range(10)],
                   47: [SND(fd(47, 51), "pop_soft", -6)]})
BCAM = lambda push=0.05: cam([0.6, 3.2, -5.5], [1.4, 4.0, 9.5], push=push)

# 0 HOOK: a pumpkin pops out of the ground next to Ash
S("hook", at(0), "street", [A("ash", -0.8, -6, 10, "hollowShock")], BCAM(0.06), vfx=[props(*PUMPKIN(1.8, -4.4, fd(0, 10)))], crowds=TOWN(2, walk=0.2))
# 15 My brother said it once. One pumpkin.
S("bro", at(15), "street", [A("bro", -0.8, -6, 10, "nervous")], BCAM(), vfx=[props(*PUMPKIN(1.8, -4.4, fd(15, 19)))])
# 22 Mom played hide and seek and said it nine times. Nine pumpkins.
S("mom", at(22), "kitchen", [A("mom", 0, -7, 0, "laugh", clips=[HELD("armsUp")])], cam([0, 3.6, -6], [1.2, 5.0, 10.5], push=0.04),
  vfx=[props(*[p for i in range(9) for p in PUMPKIN(-4.0 + 1.0 * i, -4.6 + 0.9 * (i % 2), fd(22, 27) + 4 * i, 0.75)])])
# 34 Then Grandpa jumped out of the closet,
S("closet", at(34), "kitchen", [A("grandpa", 0, -6.8, 0, "laugh", clips=[("armsUp", fd(34, 36))]), A("bro", 3.4, -4.8, -40, "hollowShock", talk=False)],
  cam([0.8, 3.8, -6], [1.2, 4.4, 9.5], push=0.06), vfx=[props(*CLOSET)])
# 41 and pumpkins covered the whole town.
S("patch", at(41), "plaza", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("armsUp")], talk=False)], cam([0, 3.0, -12], [1.5, 6.5, 9.0], push=0.06, fov=58),
  vfx=[props(*PATCH(4, fd(41, 42), fd(41, 46), 140, avoid=(0, -6)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 47 Now Grandpa makes pumpkin pie for everyone.
S("pie", at(47), "street", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("presentPlate")])], cam([0, 3.8, -5.5], [1.0, 4.2, 8.5], push=0.04),
  vfx=[props(*PLATE, *PIE, *PUMPKIN(-2.6, -5.2, -10, 1.0), *PUMPKIN(2.8, -6.4, -10, 1.2, False))], crowds=TOWN(6, walk=0.2))
# 54 Did you say boo today?
S("you", at(54), "street", [A("ash", -0.8, -6, 8, "smug", clips=[("handUpQuick", 55)])], BCAM(0.05), vfx=[props(*PUMPKIN(1.8, -4.4, -10))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/boo_pumpkins.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
