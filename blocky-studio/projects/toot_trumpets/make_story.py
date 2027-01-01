"""Writes story.json for 'Toot Trumpets'. usage: python3 projects/toot_trumpets/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
GOLD, DARK = "#f2c230", "#b8860b"
def HORN(x, y, z, f, s=1.0, d=1, **mv):
    """a small golden trumpet lying sideways, bell toward +x (d=1) or -x (d=-1); y = centre of the tube"""
    k = dict(appear=f, **mv)
    return [dict(shape="cyl", pos=[x, y, z], size=[0.08 * s, 1.4 * s, 0.08 * s], color=GOLD, glow=0.15, rotZ=90, **k),
            dict(shape="cyl", pos=[x + d * 0.95 * s, y, z], size=[(0.34 if d > 0 else 0.08) * s, 0.55 * s, (0.08 if d > 0 else 0.34) * s], color=GOLD, glow=0.15, rotZ=-90, **k),
            dict(shape="cyl", pos=[x - d * 0.2 * s, y - 0.2 * s, z], size=[0.06 * s, 1.0 * s, 0.06 * s], color=GOLD, glow=0.15, rotZ=90, **k),
            *[dict(shape="cyl", pos=[x + dx * s, y + 0.16 * s, z], size=[0.05 * s, 0.28 * s, 0.05 * s], color=DARK, **k) for dx in (-0.15, 0, 0.15)],
            dict(shape="cyl", pos=[x - d * 0.78 * s, y, z], size=[0.07 * s, 0.16 * s, 0.07 * s], color=DARK, rotZ=90, **k)]
def BRASS(seed, f0, f1, n, x=(-12, 12), z=(-40, -2), y=(0.5, 8), avoid=None):
    r = random.Random(seed); out = []
    while n > 0:
        px, pz = r.uniform(*x), r.uniform(*z)
        if avoid and abs(px - avoid[0]) < 3.0 and pz > avoid[1] - 2.5: continue
        f = r.randint(f0, f1); out += HORN(px, r.uniform(*y), pz, f, r.uniform(1.0, 1.8), r.choice((1, -1)), spin=[0, r.uniform(-40, 40), 0], start=f); n -= 1
    return out
def CONFETTI(f, n=90, seed=5):
    r = random.Random(seed); c = ["#e8402a", "#2a7ae8", "#f2c230", "#3aa84a", "#f07ad0"]
    return [dict(shape="box", pos=[r.uniform(-7, 8), r.uniform(7, 14), r.uniform(-16, -3)], size=[0.18, 0.18, 0.03], color=r.choice(c), appear=f, start=f,
                 vel=[r.uniform(-0.5, 0.5), -r.uniform(1.5, 3), 0], spin=[r.uniform(90, 300), r.uniform(90, 300), 0]) for _ in range(n)]
FLAGS = [dict(shape="box", pos=[-6 + 2.4 * i, 7.5 - 0.5 * abs(i - 3), -12], size=[1.0, 1.2, 0.05], color=["#e8402a", "#2a7ae8", "#f2c230", "#3aa84a"][i % 4], rotZ=180) for i in range(7)] + \
        [dict(shape="cyl", pos=[0, 8.0, -12.05], size=[0.03, 15, 0.03], color="#3a3a40", rotZ=90)]
NOTES = lambda f: [dict(shape="box", pos=[1.2 + 0.6 * i, 4.2 + 0.5 * i, -5.6], size=[0.22, 0.22, 0.05], color="#2a2a30", appear=f + 6 * i) for i in range(3)]
MANUAL_SFX.update({0: [SND(fd(0, 7), "pop_c", -3)], 8: [SND(fd(8, 11), "pop_c", -3)], 17: [SND(fd(17, 22), "pop_c", -3)],
                   24: [SND(fd(24, 32) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   36: [SND(fd(36, 38), "crowd_cheer", -8)], 44: [SND(fd(44, 45) + 4 * i, "pop_soft", -6 - i * 0.2) for i in range(10)],
                   50: [SND(fd(50, 52), "bell_pop", -8)]})
MCAM = lambda push=0.05: cam([0.8, 3.0, -5.5], [1.4, 3.8, 10.0], push=push)

# 0 HOOK: a golden trumpet pops up next to Ash
S("hook", at(0), "street", [A("ash", -1.2, -6, 10, "hollowShock")], MCAM(0.06), vfx=[props(*HORN(1.6, 3.2, -3.6, fd(0, 7), 1.4, 1))], crowds=TOWN(2, walk=0.2))
# 8 a tiny golden trumpet pops up next to you (closer)
S("horn", at(8), "street", [A("ash", -1.2, -6.5, 25, "bigHappy", talk=False)], cam([1.0, 3.0, -5.2], [2.6, 3.4, 3.8], push=0.04), vfx=[props(*HORN(1.4, 3.0, -4.6, fd(8, 11), 1.2, 1))], crowds=TOWN(2, walk=0.2))
# 17 My brother said it once. One trumpet.
S("bro", at(17), "street", [A("bro", -1.2, -6, 10, "bigHappy")], MCAM(), vfx=[props(*HORN(1.6, 3.2, -3.6, fd(17, 23), 1.4, 1))])
# 24 Mom hummed her favorite song and said it nine times.
S("mom", at(24), "kitchen", [A("mom", 0, -7, 0, "eyesClosedTalk", faces=[(29, "laugh")], clips=[("handUpQuick", 30)])], cam([0, 3.4, -6], [1.2, 4.8, 11.5], push=0.04),
  vfx=[props(*NOTES(fd(24, 25)), *[p for i in range(9) for p in HORN(-4.6 + 1.15 * i, 1.0 + 1.2 * (i % 2), -4.0, fd(24, 32) + 4 * i, 0.7, 1 if i < 4 else -1)])])
# 34 Nine trumpets. (wide)
S("nine", at(34), "kitchen", [A("mom", 0, -7, 0, "bigHappy", talk=False)], cam([0, 2.6, -5], [-2.0, 6.0, 14.0], push=0.04),
  vfx=[props(*[p for i in range(9) for p in HORN(-4.6 + 1.15 * i, 1.0 + 1.2 * (i % 2), -4.0, -10, 0.7, 1 if i < 4 else -1)])])
# 36 Then Grandpa shouted it at the big parade,
S("parade", at(36), "street", [A("grandpa", 0, -6.5, 0, "smug", faces=[(38, "scream")], clips=[("armsUp", 38)])], cam([0, 3.6, -6], [1.4, 4.4, 10.0], push=0.06, shake=IMPACT(fd(36, 38))),
  vfx=[props(*FLAGS, *CONFETTI(-10))], crowds=TOWN(3, cheer=1.0, walk=0.0))
# 44 and trumpets filled the whole town.
S("fill", at(44), "plaza", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("armsUp")], talk=False)], cam([0, 3.6, -12], [1.5, 6.5, 9.0], push=0.06, fov=58),
  vfx=[props(*BRASS(4, fd(44, 45), fd(44, 49), 90, avoid=(0, -6)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 50 Now Grandpa leads a marching band every Sunday. (they march toward us, trumpets up)
DUR = (W[58]["t"] - W[50]["t"]); V = [0, 0, 3.5 / DUR]
BAND = [("grandpa", 0.0, -12.0, 1), ("mom", -2.8, -15.0, -1), ("bro", 2.8, -15.0, 1)]
S("band", at(50), "street", [A(c, x, z, None, "bigHappy", clips=[("walk", -1000)], path=[{"u": 0, "pos": [x, z]}, {"u": 1, "pos": [x, z + 3.5]}], **({} if i else {}), talk=(i == 0)) for i, (c, x, z, d) in enumerate(BAND)],
  cam([0, 3.6, -11], [1.2, 5.0, 6.0], push=0.02),
  vfx=[props(*[p for c, x, z, d in BAND for p in HORN(x + d * 0.75, 4.15, z + 0.9, -10, 1.0, d, vel=V, start=0)], *FLAGS)], crowds=SIDES(6, mood="cheer", walk=0.0, z1=-18))
# 58 Did you say toot today?
S("you", at(58), "street", [A("ash", -1.2, -6, 8, "smug", clips=[("handUpQuick", 59)])], MCAM(0.05), vfx=[props(*HORN(1.6, 3.2, -3.6, -10, 1.4, 1))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/toot_trumpets.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
