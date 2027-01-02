"""Writes story.json for 'Baa Lambs'. usage: python3 projects/baa_lambs/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
WOOL = ["#f8f6f0", "#f2eee4", "#fbfaf6", "#e8e2d6"]
def LAMB(x, z, f, s=1.0, d=1, c=0):
    """a fluffy lamb seen from the side: a cloud of wool balls, dark face toward +x (d=1) or -x (d=-1), dark legs"""
    k = dict(appear=f); C = WOOL[c % len(WOOL)]
    return [*[dict(shape="ball", pos=[x + bx * s, by * s, z + bz * s], size=[0.55 * s] * 3, color=C, **k)
              for bx, by, bz in ((-0.3, 0.75, 0), (0.1, 0.8, 0), (0.4, 0.75, 0), (-0.1, 0.95, 0.15), (0.2, 0.95, -0.15), (0, 0.7, 0.2), (0, 0.7, -0.2))],
            *[dict(shape="box", pos=[x + lx * s, 0.2 * s, z + lz * s], size=[0.12 * s, 0.42 * s, 0.12 * s], color="#2a2426", **k) for lx in (-0.3, 0.3) for lz in (-0.15, 0.15)],
            dict(shape="box", pos=[x + d * 0.72 * s, 0.95 * s, z], size=[0.36 * s, 0.4 * s, 0.32 * s], color="#2a2426", **k),
            dict(shape="ball", pos=[x + d * 0.62 * s, 1.2 * s, z], size=[0.35 * s] * 3, color=C, **k),
            *[dict(shape="box", pos=[x + d * 0.62 * s, 1.0 * s, z + dz * s], size=[0.08 * s, 0.1 * s, 0.22 * s], color="#2a2426", rotX=dz * 200, **k) for dz in (-0.22, 0.22)],
            *[dict(shape="ball", pos=[x + d * 0.9 * s, 1.0 * s, z + dz * s], size=[0.07 * s] * 3, color="#ffffff", **k) for dz in (-0.08, 0.08)]]
def FLOCK(seed, f0, f1, n, x=(-12, 12), z=(-40, -2), avoid=None):
    r = random.Random(seed); out = []
    while n > 0:
        px, pz = r.uniform(*x), r.uniform(*z)
        if avoid and abs(px - avoid[0]) < 3.0 and pz > avoid[1] - 2.5: continue
        out += LAMB(px, pz, r.randint(f0, f1), r.uniform(1.0, 1.5), r.choice((1, -1)), r.randint(0, 3)); n -= 1
    return out
SCARF = [dict(shape="box", pos=[0, 3.2, -4.6], size=[1.6, 0.3, 0.1], color="#d83a5a"), dict(shape="box", pos=[0.6, 2.7, -4.6], size=[0.3, 1.0, 0.1], color="#d83a5a"),
         *[dict(shape="box", pos=[-0.6 + 0.4 * i, 3.2, -4.54], size=[0.08, 0.3, 0.02], color="#f4f0e8") for i in range(4)],
         dict(shape="cyl", pos=[-0.5, 3.5, -4.5], size=[0.03, 1.0, 0.03], color="#c8a070", rotZ=40), dict(shape="cyl", pos=[0.5, 3.5, -4.5], size=[0.03, 1.0, 0.03], color="#c8a070", rotZ=-40)]
RISERS = [dict(shape="box", pos=[0, 0.4 + 0.8 * i, -9 - 1.6 * i], size=[10, 0.8, 1.6], color="#8a5a3a") for i in range(3)]
NOTES = lambda f: [dict(shape="box", pos=[-1.5 + 1.0 * i, 5.6 + 0.4 * (i % 2), -6.0], size=[0.3, 0.3, 0.06], color="#2a2a30", appear=f + 5 * i) for i in range(4)]
CLOUD = [dict(shape="ball", pos=[bx, by, -6 + bz], size=[bs] * 3, color=WOOL[i % 4]) for i, (bx, by, bz, bs) in enumerate(
    [(-1.6, 0.8, 0.5, 1.8), (-0.4, 1.0, 0.9, 2.0), (0.9, 0.9, 0.7, 1.9), (1.9, 0.7, 0.3, 1.6), (-1.0, 0.6, 1.6, 1.5), (0.5, 0.6, 1.7, 1.6), (-2.3, 0.5, -0.4, 1.4), (2.5, 0.5, -0.5, 1.4)])]
ZZZ = [dict(shape="box", pos=[1.6 + 0.8 * i, 6.0 + 0.9 * i, -6], size=[0.7 - 0.1 * i] * 2 + [0.12], color="#9fc3ff") for i in range(3)]
MANUAL_SFX.update({0: [SND(fd(0, 7), "pop_c", -3)], 8: [SND(fd(8, 11), "pop_c", -3)], 17: [SND(fd(17, 22), "pop_c", -3)],
                   24: [SND(fd(24, 31) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   35: [SND(fd(35, 37), "bell_pop", -6)], 43: [SND(fd(43, 44) + 4 * i, "pop_soft", -6 - i * 0.2) for i in range(10)],
                   49: [SND(fd(49, 51), "pop_soft", -6)]})
MCAM = lambda push=0.05: cam([0.8, 3.0, -5.5], [1.4, 3.8, 10.0], push=push)

# 0 HOOK: a fluffy lamb pops up next to Ash
S("hook", at(0), "street", [A("ash", -1.3, -6, 10, "hollowShock")], MCAM(0.06), vfx=[props(*LAMB(1.6, -1.2, fd(0, 7), 1.5, -1))], crowds=TOWN(2, walk=0.2))
# 8 a fluffy little lamb pops up next to you (closer)
S("lamb", at(8), "street", [A("ash", -1.3, -6.5, 25, "bigHappy", talk=False)], cam([1.0, 2.2, -5.2], [2.6, 3.0, 3.8], push=0.04), vfx=[props(*LAMB(1.6, -4.8, fd(8, 11), 1.3, -1, 1))], crowds=TOWN(2, walk=0.2))
# 17 My brother said it once. One lamb.
S("bro", at(17), "street", [A("bro", -1.3, -6, 10, "bigHappy")], MCAM(), vfx=[props(*LAMB(1.6, -1.2, fd(17, 23), 1.5, -1, 2))])
# 24 Mom knitted a scarf and said it nine times.
S("mom", at(24), "kitchen", [A("mom", 0, -7, 0, "laugh", clips=[HELD("presentPlate")])], cam([0, 3.2, -6], [1.2, 4.8, 11.5], push=0.04),
  vfx=[props(*[dict(it, pos=[it["pos"][0], it["pos"][1], it["pos"][2] - 1.0]) for it in SCARF], *[p for i in range(9) for p in LAMB(-4.6 + 1.15 * i, -3.8 + 0.9 * (i % 2), fd(24, 31) + 4 * i, 0.75, 1 if i < 4 else -1, i)])])
# 33 Nine lambs. (wide)
S("nine", at(33), "kitchen", [A("mom", 0, -7, 0, "bigHappy", clips=[HELD("presentPlate")], talk=False)], cam([0, 2.4, -5], [-2.0, 6.0, 14.0], push=0.04),
  vfx=[props(*[dict(it, pos=[it["pos"][0], it["pos"][1], it["pos"][2] - 1.0]) for it in SCARF], *[p for i in range(9) for p in LAMB(-4.6 + 1.15 * i, -3.8 + 0.9 * (i % 2), -10, 0.75, 1 if i < 4 else -1, i)])])
# 35 Then Grandpa sang it in the school choir,
S("choir", at(35), "plaza", [A("grandpa", 0, -6.5, 0, "eyesClosedTalk", faces=[(38, "laugh")]),
                              A("ash", -3.4, -9.4, 10, "bigHappy", talk=False), A("bro", 3.4, -9.4, -10, "laugh", talk=False), A("mom", -1.6, -11.0, 0, "dotSmile", talk=False)],
  cam([0, 4.0, -8], [1.0, 5.0, 8.0], push=0.05), vfx=[props(*RISERS, *NOTES(fd(35, 37)))])
# 43 and lambs filled the whole town.
S("fill", at(43), "plaza", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("armsUp")], talk=False)], cam([0, 3.0, -12], [1.5, 6.5, 9.0], push=0.06, fov=58),
  vfx=[props(*FLOCK(4, fd(43, 44), fd(43, 48), 90, avoid=(0, -6)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 49 Now Grandpa naps on a cloud of wool every afternoon.
S("nap", at(49), "street", [A("grandpa", 0, -6.4, 0, "eyesClosedTalk")], cam([0, 3.6, -5.5], [1.0, 4.4, 10.0], push=0.04),
  vfx=[props(*CLOUD, *ZZZ, *LAMB(-3.4, -4.2, -10, 1.2, 1), *LAMB(3.6, -4.6, -10, 1.2, -1, 3))], crowds=TOWN(6, walk=0.2))
# 59 Did you say baa today?
S("you", at(59), "street", [A("ash", -1.3, -6, 8, "smug", clips=[("handUpQuick", 60)])], MCAM(0.05), vfx=[props(*LAMB(1.6, -1.2, -10, 1.5, -1))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/baa_lambs.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
