"""Writes story.json for 'Roar Dinos'. usage: python3 projects/roar_dinos/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
SKIN = [("#4aa84a", "#f2c230"), ("#e8702a", "#7a3a1a"), ("#3a8ad8", "#f4f0e8"), ("#a85ad8", "#f2c230"), ("#d8c23a", "#3a8a3a")]
def DINO(x, z, f, s=1.0, d=1, c=0):
    """a small dinosaur seen from the side, head toward +x (d=1) or -x (d=-1): body, tail, neck, head, back spikes"""
    k = dict(appear=f); C, P = SKIN[c % len(SKIN)]
    return [dict(shape="box", pos=[x, 0.9 * s, z], size=[1.2 * s, 0.8 * s, 0.7 * s], color=C, **k),
            dict(shape="box", pos=[x - d * 0.9 * s, 0.85 * s, z], size=[0.8 * s, 0.45 * s, 0.45 * s], color=C, rotZ=d * 12, **k),
            dict(shape="box", pos=[x - d * 1.45 * s, 0.7 * s, z], size=[0.6 * s, 0.25 * s, 0.25 * s], color=C, rotZ=d * 18, **k),
            dict(shape="box", pos=[x + d * 0.6 * s, 1.5 * s, z], size=[0.4 * s, 0.8 * s, 0.4 * s], color=C, rotZ=-d * 20, **k),
            dict(shape="box", pos=[x + d * 0.95 * s, 1.95 * s, z], size=[0.8 * s, 0.45 * s, 0.5 * s], color=C, **k),
            dict(shape="box", pos=[x + d * 1.2 * s, 1.78 * s, z], size=[0.35 * s, 0.08 * s, 0.42 * s], color="#8a2a2a", **k),
            *[dict(shape="ball", pos=[x + d * 1.0 * s, 2.08 * s, z + dz * s], size=[0.14 * s] * 3, color="#ffffff", **k) for dz in (-0.25, 0.25)],
            *[dict(shape="ball", pos=[x + d * 1.04 * s, 2.08 * s, z + dz * s], size=[0.07 * s] * 3, color="#151315", **k) for dz in (-0.31, 0.31)],
            *[dict(shape="box", pos=[x + lx * s, 0.3 * s, z + lz * s], size=[0.26 * s, 0.6 * s, 0.26 * s], color=C, **k) for lx in (-0.35, 0.35) for lz in (-0.22, 0.22)],
            *[dict(shape="box", pos=[x + dx * s, 1.38 * s, z], size=[0.2 * s, 0.2 * s, 0.08 * s], color=P, rotZ=45, **k) for dx in (-0.4, 0, 0.4)],
            dict(shape="box", pos=[x + d * 0.62 * s, 1.05 * s, z + 0.38 * s], size=[0.1 * s, 0.3 * s, 0.1 * s], color=C, rotZ=-d * 40, **k)]
def HERD(seed, f0, f1, n, x=(-12, 12), z=(-40, -2), avoid=None):
    r = random.Random(seed); out = []
    while n > 0:
        px, pz = r.uniform(*x), r.uniform(*z)
        if avoid and abs(px - avoid[0]) < 3.0 and pz > avoid[1] - 2.5: continue
        out += DINO(px, pz, r.randint(f0, f1), r.uniform(0.9, 1.5), r.choice((1, -1)), r.randint(0, 4)); n -= 1
    return out
BOOK = [dict(shape="box", pos=[0, 3.3, -5.5], size=[1.4, 1.0, 0.12], color="#3a8a3a"), dict(shape="box", pos=[0, 3.3, -5.43], size=[1.2, 0.85, 0.04], color="#fff6e0"),
        dict(shape="box", pos=[0, 3.3, -5.4], size=[0.5, 0.35, 0.02], color="#4aa84a")]
def BOLT(x, y, z, f, s=1.0):
    c = dict(color="#fff6a8", glow=3.0, appear=f)
    return [dict(shape="box", pos=[x, y, z], size=[0.25 * s, 2.0 * s, 0.25 * s], rotZ=25, **c), dict(shape="box", pos=[x + 0.3 * s, y - 1.7 * s, z], size=[0.25 * s, 2.0 * s, 0.25 * s], rotZ=-30, **c),
            dict(shape="box", pos=[x + 0.1 * s, y - 3.4 * s, z], size=[0.22 * s, 1.8 * s, 0.22 * s], rotZ=20, **c)]
MANUAL_SFX.update({0: [SND(fd(0, 7), "thud", -3)], 8: [SND(fd(8, 11), "thud", -4)], 16: [SND(fd(16, 21), "pop_c", -3)],
                   23: [SND(fd(23, 31) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   35: [SND(fd(35, 37), "thunder", 0)], 42: [SND(fd(42, 43) + 4 * i, "thud", -8 - i * 0.3) for i in range(10)],
                   48: [SND(fd(48, 50), "pop_soft", -6)]})
MCAM = lambda push=0.05: cam([0.8, 3.0, -5.5], [1.4, 3.8, 10.0], push=push)

# 0 HOOK: a tiny dinosaur pops up next to Ash
S("hook", at(0), "street", [A("ash", -1.3, -6, 10, "hollowShock")], MCAM(0.06), vfx=[props(*DINO(2.0, -3.4, fd(0, 7), 1.1, -1))], crowds=TOWN(2, walk=0.2))
# 8 a tiny dinosaur stomps up next to you (closer)
S("stomp", at(8), "street", [A("ash", -1.3, -6.5, 25, "bigHappy", talk=False)], cam([1.0, 2.4, -5.2], [2.6, 3.2, 3.8], push=0.04, shake=IMPACT(fd(8, 11))), vfx=[props(*DINO(1.9, -4.8, fd(8, 11), 1.0, -1, 1))], crowds=TOWN(2, walk=0.2))
# 16 My brother said it once. One dinosaur.
S("bro", at(16), "street", [A("bro", -1.3, -6, 10, "bigHappy")], MCAM(), vfx=[props(*DINO(2.0, -3.4, fd(16, 22), 1.1, -1, 2))])
# 23 Mom read a dino book and said it nine times.
S("mom", at(23), "kitchen", [A("mom", 0, -7, 0, "laugh", clips=[HELD("presentPlate")])], cam([0, 3.2, -6], [1.2, 4.8, 11.5], push=0.04),
  vfx=[props(*BOOK, *[p for i in range(9) for p in DINO(-4.6 + 1.15 * i, -3.8 + 0.9 * (i % 2), fd(23, 31) + 4 * i, 0.5, 1 if i < 4 else -1, i)])])
# 33 Nine dinosaurs. (wide)
S("nine", at(33), "kitchen", [A("mom", 0, -7, 0, "bigHappy", clips=[HELD("presentPlate")], talk=False)], cam([0, 2.4, -5], [-2.0, 6.0, 14.0], push=0.04),
  vfx=[props(*BOOK, *[p for i in range(9) for p in DINO(-4.6 + 1.15 * i, -3.8 + 0.9 * (i % 2), -10, 0.5, 1 if i < 4 else -1, i)])])
# 35 Then Grandpa roared it in a thunderstorm,
S("storm", at(35), "dusk", [A("grandpa", 0, -6.5, 0, "angryFrown", faces=[(37, "scream")], clips=[("armsUp", 37)])], cam([0, 3.8, -6], [1.4, 4.4, 10.0], push=0.06, shake=IMPACT(fd(35, 37))),
  vfx=[RAIN(), props(*BOLT(3.4, 10.5, -10, fd(35, 37), 1.2), *BOLT(-3.6, 11, -14, fd(35, 38), 1.0))])
# 42 and dinosaurs filled the whole town.
S("fill", at(42), "plaza", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("armsUp")], talk=False)], cam([0, 3.0, -12], [1.5, 6.5, 9.0], push=0.06, fov=58),
  vfx=[props(*HERD(4, fd(42, 43), fd(42, 47), 70, avoid=(0, -6)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 48 Now Grandpa walks a dinosaur on a leash every morning.
S("leash", at(48), "street", [A("grandpa", -1.2, -6, 20, "bigHappy", clips=[("walk", -1000)], path=[{"u": 0, "pos": [-1.2, -6.6]}, {"u": 1, "pos": [-1.2, -5.6]}])],
  cam([0.6, 2.8, -5.5], [1.6, 4.0, 10.0], push=0.03),
  vfx=[props(*DINO(2.2, -4.6, -10, 1.3, 1, 0), dict(shape="cyl", pos=[0.7, 2.6, -4.9], size=[0.03, 3.0, 0.03], color="#d83a3a", rotZ=-68))], crowds=TOWN(6, walk=0.2))
# 53 on a leash every morning. (closer on the dinosaur)
S("dino", at(53), "street", [A("grandpa", -1.2, -5.6, 20, "bigHappy", talk=False)], cam([1.8, 2.0, -4.8], [3.4, 2.8, 2.5], push=0.03),
  vfx=[props(*DINO(2.2, -4.6, -10, 1.3, 1, 0), dict(shape="cyl", pos=[0.7, 2.6, -4.9], size=[0.03, 3.0, 0.03], color="#d83a3a", rotZ=-68))], crowds=TOWN(6, walk=0.2))
# 58 Did you say roar today?
S("you", at(58), "street", [A("ash", -1.3, -6, 8, "smug", clips=[("handUpQuick", 59)])], MCAM(0.05), vfx=[props(*DINO(2.0, -3.4, -10, 1.1, -1))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/roar_dinos.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
