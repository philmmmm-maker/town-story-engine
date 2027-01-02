"""Writes story.json for 'Tada Rabbits'. usage: python3 projects/tada_rabbits/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
FURS = ["#f6f6f2", "#d8c0a0", "#b0b0b8", "#f0d8d0"]
def HAT(x, z, f=-10, s=1.0):
    k = dict(appear=f)
    return [dict(shape="cyl", pos=[x, 0.05 * s, z], size=[0.75 * s, 0.1 * s, 0.75 * s], color="#1e1e22", **k),
            dict(shape="cyl", pos=[x, 0.55 * s, z], size=[0.45 * s, 1.0 * s, 0.45 * s], color="#1e1e22", **k),
            dict(shape="cyl", pos=[x, 0.25 * s, z], size=[0.46 * s, 0.18 * s, 0.46 * s], color="#c83030", **k)]
def RABBIT(x, z, f, s=1.0, y=0.0, c=0):
    """a tiny bunny facing the camera (+z): round body, head, two tall ears, pink nose"""
    k = dict(appear=f); C = FURS[c % len(FURS)]
    return [dict(shape="ball", pos=[x, y + 0.35 * s, z], size=[0.6 * s, 0.6 * s, 0.55 * s], color=C, **k),
            dict(shape="ball", pos=[x, y + 0.82 * s, z + 0.05 * s], size=[0.45 * s] * 3, color=C, **k),
            *[dict(shape="box", pos=[x + dx * s, y + 1.3 * s, z], size=[0.12 * s, 0.6 * s, 0.08 * s], color=C, rotZ=-dx * 40, **k) for dx in (-0.12, 0.12)],
            *[dict(shape="box", pos=[x + dx * s, y + 1.3 * s, z + 0.045 * s], size=[0.06 * s, 0.45 * s, 0.01], color="#f0a8b8", rotZ=-dx * 40, **k) for dx in (-0.12, 0.12)],
            *[dict(shape="ball", pos=[x + dx * s, y + 0.88 * s, z + 0.24 * s], size=[0.07 * s] * 3, color="#1a1a1a", **k) for dx in (-0.09, 0.09)],
            dict(shape="ball", pos=[x, y + 0.78 * s, z + 0.27 * s], size=[0.07 * s] * 3, color="#ff7a9a", **k)]
def HATBUN(x, z, f, s=1.0, c=0):
    return HAT(x, z, -10, s) + RABBIT(x, z, f, s * 0.9, 1.0 * s, c)
def CROWD(seed, f0, f1, n, x=(-12, 12), z=(-40, -2), avoid=None):
    r = random.Random(seed); out = []
    while n > 0:
        px, pz = r.uniform(*x), r.uniform(*z)
        if avoid and abs(px - avoid[0]) < 1.6 and abs(pz - avoid[1]) < 1.6: continue
        out += RABBIT(px, pz, r.randint(f0, f1), r.uniform(1.0, 1.7), 0.0, r.randint(0, 3)); n -= 1
    return out
CARDS = [dict(shape="box", pos=[0.7 + 0.18 * i, 3.4 + 0.05 * i, -4.4], size=[0.35, 0.5, 0.02], color="#ffffff", rotZ=-25 + 12 * i) for i in range(5)] + \
        [dict(shape="box", pos=[0.7 + 0.18 * i, 3.45 + 0.05 * i, -4.38], size=[0.1, 0.1, 0.01], color="#e03030" if i % 2 else "#1a1a1a", rotZ=-25 + 12 * i) for i in range(5)]
STAGE = [dict(shape="box", pos=[0, 0.4, -6.5], size=[9, 0.8, 4], color="#8a4a2a"), dict(shape="box", pos=[-4.8, 4, -8.2], size=[1.6, 8, 0.3], color="#b82030"),
         dict(shape="box", pos=[4.8, 4, -8.2], size=[1.6, 8, 0.3], color="#b82030"), dict(shape="box", pos=[0, 7.6, -8.2], size=[11, 1.0, 0.3], color="#b82030")] + \
        [dict(shape="ball", pos=[x, 7.0 + 0.3 * (i % 2), -7.6], size=[0.18] * 3, color="#f2c230", glow=1.6) for i, x in enumerate(range(-4, 5, 2))]
WAND = [dict(shape="cyl", pos=[-1.4, 3.6, -5.6], size=[0.06, 1.2, 0.06], color="#1e1e22", rotZ=35), dict(shape="cyl", pos=[-1.75, 4.1, -5.6], size=[0.065, 0.2, 0.065], color="#ffffff", rotZ=35)]
MANUAL_SFX.update({0: [SND(fd(0, 11), "pop_c", -3)], 16: [SND(fd(16, 20), "pop_c", -3)],
                   23: [SND(fd(23, 27) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   34: [SND(fd(34, 36), "pop_c", -4)], 41: [SND(fd(41, 43) + 4 * i, "pop_soft", -6 - i * 0.2) for i in range(10)],
                   47: [SND(fd(47, 52), "bell_pop", -6)]})
MCAM = lambda push=0.05: cam([0.6, 3.0, -5.5], [1.4, 3.8, 9.5], push=push)

# 0 HOOK: a tiny rabbit pops out of a hat next to Ash
S("hook", at(0), "street", [A("ash", -1.0, -6, 10, "hollowShock")], MCAM(0.06), vfx=[props(*HATBUN(2.0, -4.6, fd(0, 11), 1.1))], crowds=TOWN(2, walk=0.2))
# 16 My brother said it once. One rabbit.
S("bro", at(16), "street", [A("bro", -1.0, -6, 10, "bigHappy")], MCAM(), vfx=[props(*HATBUN(2.0, -4.6, fd(16, 20), 1.1, 1))])
# 23 Mom did card tricks and said it nine times. Nine rabbits.
S("mom", at(23), "kitchen", [A("mom", 0, -6, 0, "laugh", clips=[HELD("presentPlate")])], cam([0, 3.4, -6], [1.2, 4.8, 10.5], push=0.04),
  vfx=[props(*CARDS, *[p for i in range(9) for p in RABBIT(-4.0 + 1.0 * i, -3.6 + 0.8 * (i % 2), fd(23, 27) + 4 * i, 0.8, 0.0, i)])])
# 34 Then Grandpa shouted it at the plaza,
S("shout", at(34), "plaza", [A("grandpa", 0, -6, 0, "scream", clips=[HELD("armsUp")])], cam([0, 3.4, -6], [1.0, 4.6, 9.5], push=0.07, shake=IMPACT(fd(34, 36))),
  vfx=[props(*HATBUN(-2.4, -4.6, fd(34, 37), 1.1, 2), *HATBUN(2.5, -4.8, fd(34, 38), 1.1, 3))], crowds=TOWN(4, walk=0.2))
# 41 and rabbits filled the whole town.
S("fill", at(41), "plaza", [A("grandpa", 0, -6, 0, "hollowShock", clips=[HELD("armsUp")], talk=False)], cam([0, 3.0, -12], [1.5, 6.5, 9.0], push=0.06, fov=58),
  vfx=[props(*CROWD(4, fd(41, 42), fd(41, 46), 130, avoid=(0, -6)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 47 Now Grandpa puts on a magic show every Friday.
S("show", at(47), "plaza", [A("grandpa", 0, -6.5, 0, "bigHappy", clips=[HELD("armsUp")])], cam([0, 3.6, -6], [0.5, 4.6, 11.5], push=0.04),
  vfx=[props(*STAGE, *HATBUN(2.0, -5.0, fd(47, 52), 1.0, 0))], crowds=TOWN(6, walk=0.0, cheer=0.6, mood="cheer"))
# 56 Did you say ta-da today?
S("you", at(56), "street", [A("ash", -1.0, -6, 8, "smug", clips=[("handUpQuick", 57)])], MCAM(0.05), vfx=[props(*HATBUN(2.0, -4.6, -10, 1.1))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/tada_rabbits.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
