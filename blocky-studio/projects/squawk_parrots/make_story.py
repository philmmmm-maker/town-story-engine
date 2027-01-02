"""Writes story.json for 'Squawk Parrots'. usage: python3 projects/squawk_parrots/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
FEATHERS = [("#e83a3a", "#2a7ae0"), ("#3ac04a", "#f2c230"), ("#2a9ae0", "#f2c230"), ("#f29a20", "#3ac04a")]
def PARROT(x, z, f, s=1.0, y=0.0, c=0):
    """a tiny parrot facing the camera (+z): round body, head, hooked yellow beak, coloured wings and a long tail"""
    k = dict(appear=f); B, Wg = FEATHERS[c % len(FEATHERS)]
    return [dict(shape="ball", pos=[x, y + 0.5 * s, z], size=[0.5 * s, 0.7 * s, 0.45 * s], color=B, **k),
            dict(shape="ball", pos=[x, y + 1.0 * s, z + 0.03 * s], size=[0.42 * s] * 3, color=B, **k),
            *[dict(shape="ball", pos=[x + dx * s, y + 1.05 * s, z + 0.2 * s], size=[0.14 * s] * 3, color="#ffffff", **k) for dx in (-0.1, 0.1)],
            *[dict(shape="ball", pos=[x + dx * s, y + 1.05 * s, z + 0.26 * s], size=[0.07 * s] * 3, color="#1a1a1a", **k) for dx in (-0.1, 0.1)],
            dict(shape="cyl", pos=[x, y + 0.9 * s, z + 0.26 * s], size=[0.02 * s, 0.22 * s, 0.1 * s], color="#f2c230", rotX=180, **k),
            *[dict(shape="box", pos=[x + dx * s, y + 0.5 * s, z], size=[0.1 * s, 0.5 * s, 0.35 * s], color=Wg, rotZ=-dx * 30, **k) for dx in (-0.26, 0.26)],
            dict(shape="box", pos=[x, y + 0.05 * s, z - 0.15 * s], size=[0.16 * s, 0.6 * s, 0.06 * s], color=Wg, rotX=-25, **k),
            *[dict(shape="box", pos=[x + dx * s, y + 0.12 * s, z + 0.05 * s], size=[0.08 * s, 0.24 * s, 0.08 * s], color="#5a5a5a", **k) for dx in (-0.1, 0.1)]]
def FLOCK(seed, f0, f1, n, x=(-12, 12), z=(-40, -2), y=(0, 6), avoid=None):
    r = random.Random(seed); out = []
    while n > 0:
        px, pz = r.uniform(*x), r.uniform(*z)
        if avoid and abs(px - avoid[0]) < 1.8 and abs(pz - avoid[1]) < 1.6: continue
        out += PARROT(px, pz, r.randint(f0, f1), r.uniform(1.0, 1.7), r.choice((0.0, 0.0, r.uniform(*y))), r.randint(0, 3)); n -= 1
    return out
PAPER = [dict(shape="box", pos=[0.0, 3.5, -4.5], size=[1.8, 1.2, 0.03], color="#f0eee6", rotX=-10), dict(shape="box", pos=[0.0, 3.85, -4.47], size=[1.4, 0.18, 0.01], color="#2a2a2e", rotX=-10)] + \
        [dict(shape="box", pos=[-0.35 + 0.7 * (i % 2), 3.55 - 0.15 * (i // 2), -4.47], size=[0.55, 0.05, 0.01], color="#8a8a8e", rotX=-10) for i in range(6)]
ROOF = [dict(shape="box", pos=[0, 1.2, -4.2], size=[9, 0.5, 5], color="#a8402a", rotX=28), dict(shape="box", pos=[2.6, 2.6, -6.5], size=[1.0, 2.4, 1.0], color="#8a5a4a")]
BRANCH = [dict(shape="box", pos=[0, 6.3, -5.8], size=[7, 0.22, 0.22], color="#7a5230"), dict(shape="cyl", pos=[-3.8, 3.2, -6.2], size=[0.3, 6.6, 0.35], color="#7a5230"),
          dict(shape="ball", pos=[-4.0, 7.2, -7.0], size=[3.2, 2.4, 2.4], color="#3f9a3a")]
SUN = [dict(shape="ball", pos=[5.5, 6.0, -30], size=[3.0] * 3, color="#ffd060", glow=2.0)]
NOTES = lambda f: [dict(shape="box", pos=[-2.0 + 1.4 * i, 7.2, -5.6], size=[0.18, 0.18, 0.05], color="#f2c230", glow=1.2, appear=f + 6 * i, start=f + 6 * i, vel=[0.2, 0.6, 0]) for i in range(5)]
MANUAL_SFX.update({0: [SND(fd(0, 11), "pop_c", -3)], 16: [SND(fd(16, 20), "pop_c", -3)],
                   23: [SND(fd(23, 27) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   34: [SND(fd(34, 36), "pop_c", -4)], 41: [SND(fd(41, 43) + 4 * i, "pop_soft", -6 - i * 0.2) for i in range(10)],
                   47: [SND(fd(47, 52), "bell_pop", -6)]})
MCAM = lambda push=0.05: cam([0.6, 3.0, -5.5], [1.4, 3.8, 9.5], push=push)

# 0 HOOK: a tiny parrot lands next to Ash
S("hook", at(0), "street", [A("ash", -1.0, -6, 10, "hollowShock")], MCAM(0.06), vfx=[props(*PARROT(2.0, -4.6, fd(0, 11), 1.3, 0.0, 0))], crowds=TOWN(2, walk=0.2))
# 16 My brother said it once. One parrot.
S("bro", at(16), "street", [A("bro", -1.0, -6, 10, "bigHappy")], MCAM(), vfx=[props(*PARROT(2.0, -4.6, fd(16, 20), 1.3, 0.0, 1))])
# 23 Mom read the newspaper and said it nine times. Nine parrots.
S("mom", at(23), "kitchen", [A("mom", 0, -6, 0, "laugh", clips=[HELD("presentPlate")])], cam([0, 3.4, -6], [1.2, 4.8, 10.5], push=0.04),
  vfx=[props(*PAPER, *[p for i in range(9) for p in PARROT(-4.0 + 1.0 * i, -3.6 + 0.8 * (i % 2), fd(23, 27) + 4 * i, 0.8, 0.0, i)])])
# 34 Then Grandpa yelled it from the rooftop,
S("roof", at(34), "street", [A("grandpa", -0.6, -6.5, 10, "scream", clips=[HELD("armsUp")])], cam([0, 4.6, -6], [1.4, 1.6, 9.0], push=0.07, shake=RUMBLE(fd(34, 36), 30)), vfx=[props(*ROOF)])
# 41 and parrots filled the whole town.
S("fill", at(41), "plaza", [A("grandpa", 0, -6, 0, "hollowShock", clips=[HELD("armsUp")], talk=False)], cam([0, 3.0, -12], [1.5, 6.5, 9.0], push=0.06, fov=58),
  vfx=[props(*FLOCK(4, fd(41, 42), fd(41, 46), 120, avoid=(0, -6)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 47 Now Grandpa wakes up to parrot songs every morning.
S("wake", at(47), "street", [A("grandpa", 1.0, -6.5, -10, "bigHappy", clips=[HELD("armsUp")])], cam([0, 3.8, -7], [0.3, 4.8, 11.5], push=0.04),
  vfx=[props(*SUN, *BRANCH, *[p for i in range(5) for p in PARROT(-2.6 + 1.3 * i, -5.8, -10, 0.9, 6.4, i)], *NOTES(fd(47, 52)))], crowds=TOWN(3, walk=0.2))
# 56 Did you say squawk today?
S("you", at(56), "street", [A("ash", -1.0, -6, 8, "smug", clips=[("handUpQuick", 57)])], MCAM(0.05), vfx=[props(*PARROT(2.0, -4.6, -10, 1.3, 0.0, 2))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/squawk_parrots.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
