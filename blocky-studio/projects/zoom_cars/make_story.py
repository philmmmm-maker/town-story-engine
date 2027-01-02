"""Writes story.json for 'Zoom Cars'. usage: python3 projects/zoom_cars/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
def COW(x, z, f, s=1.0, d=1, c="#e03a3a", v=0):
    """a small toy car seen from the side, front toward +x (d=1) or -x (d=-1); v = drives forward at v units a second"""
    k = dict(appear=f, **(dict(start=f, vel=[d * v, 0, 0]) if v else {})); K_ = "#22222a"
    return [dict(shape="box", pos=[x, 0.6 * s, z], size=[1.8 * s, 0.5 * s, 0.9 * s], color=c, **k),
            dict(shape="box", pos=[x - d * 0.15 * s, 1.1 * s, z], size=[1.0 * s, 0.5 * s, 0.8 * s], color=c, **k),
            dict(shape="box", pos=[x - d * 0.15 * s, 1.12 * s, z + 0.41 * s], size=[0.8 * s, 0.34 * s, 0.02], color="#bfe4ff", **k),
            dict(shape="box", pos=[x - d * 0.15 * s, 1.12 * s, z - 0.41 * s], size=[0.8 * s, 0.34 * s, 0.02], color="#bfe4ff", **k),
            *[dict(shape="box", pos=[x + d * 0.91 * s, 0.68 * s, z + dz * s], size=[0.02, 0.14 * s, 0.18 * s], color="#fff2a0", **k) for dz in (-0.28, 0.28)],
            *[dict(shape="cyl", pos=[x + wx * s, 0.3 * s, z + wz * s], size=[0.28 * s, 0.14 * s, 0.28 * s], color=K_, rotX=90, **k) for wx in (-0.55, 0.55) for wz in (-0.45, 0.45)],
            *[dict(shape="cyl", pos=[x + wx * s, 0.3 * s, z + 0.53 * s], size=[0.12 * s, 0.02, 0.12 * s], color="#d0d0d8", rotX=90, **k) for wx in (-0.55, 0.55)]]
COLS = ["#e03a3a", "#2a7ad8", "#f2c230", "#2e9a4a", "#f07a20"]
def HERD(seed, f0, f1, n, x=(-12, 12), z=(-40, -2), avoid=None):
    r = random.Random(seed); out = []
    while n > 0:
        px, pz = r.uniform(*x), r.uniform(*z)
        if avoid and abs(px - avoid[0]) < 2.4 and abs(pz - avoid[1]) < 1.8: continue
        out += COW(px, pz, r.randint(f0, f1), r.uniform(0.9, 1.4), r.choice((1, -1)), r.choice(COLS), r.uniform(1.0, 3.0)); n -= 1
    return out
BOOK = [dict(shape="box", pos=[0, 3.3, -4.5], size=[1.4, 1.0, 0.12], color="#3a8a3a"), dict(shape="box", pos=[0, 3.3, -4.43], size=[1.2, 0.85, 0.04], color="#fff6e0")]
ROOF = [dict(shape="box", pos=[0, 1.2, -4.2], size=[9, 0.5, 5], color="#a8402a", rotX=28), dict(shape="box", pos=[2.6, 2.6, -6.5], size=[1.0, 2.4, 1.0], color="#8a5a4a")]
PAD = [dict(shape="box", pos=[0, 3.3, -5.5], size=[1.0, 0.5, 0.2], color="#2a2a32"), dict(shape="ball", pos=[-0.3, 3.35, -5.38], size=[0.12] * 3, color="#e03a3a"),
       dict(shape="ball", pos=[0.3, 3.35, -5.38], size=[0.12] * 3, color="#2a7ad8"), dict(shape="box", pos=[0, 6.6, -9.6], size=[4.0, 2.4, 0.15], color="#1a1a22"),
       dict(shape="box", pos=[0, 6.6, -9.5], size=[3.6, 2.0, 0.05], color="#3a8ad8"), dict(shape="box", pos=[0, 6.0, -9.45], size=[3.6, 0.3, 0.02], color="#5a5a62")]
FLAG = [dict(shape="cyl", pos=[2.4, 3.2, -6.6], size=[0.08, 6.4, 0.08], color="#d0d0d8")] + \
       [dict(shape="box", pos=[2.75 + 0.35 * i, 5.9 - 0.35 * j, -6.6], size=[0.35, 0.35, 0.04], color="#111111" if (i + j) % 2 else "#f6f6f6") for i in range(4) for j in range(3)] + \
       [dict(shape="box", pos=[-6 + 0.8 * i, 0.03, -4.0 - 0.8 * j], size=[0.8, 0.04, 0.8], color="#111111" if (i + j) % 2 else "#f6f6f6") for i in range(16) for j in range(2)] + \
       [dict(shape="cyl", pos=[-3.0, 0.25 + 0.5 * j, -7.0], size=[0.6, 0.45, 0.6], color="#22222a") for j in range(3)]
WASH = [dict(shape="cyl", pos=[1.5, 0.6, -4.6], size=[0.55, 1.2, 0.45], color="#3a8ad8"), dict(shape="cyl", pos=[1.5, 1.22, -4.6], size=[0.5, 0.06, 0.5], color="#ffffff"),
        dict(shape="box", pos=[0, 3.3, -4.5], size=[0.8, 0.5, 0.5], color="#f2c230")] + \
       [dict(shape="ball", pos=[-2.6 + 0.35 * (j % 5), 1.6 + 0.25 * (j % 3), -4.2 - 0.2 * (j % 2)], size=[0.22 + 0.06 * (j % 3)] * 3, color="#ffffff") for j in range(10)]
MANUAL_SFX.update({0: [SND(fd(0, 11), "pop_c", -3)], 16: [SND(fd(16, 20), "pop_c", -3)],
                   23: [SND(fd(23, 28) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   35: [SND(fd(35, 37), "whoosh_quick", -2), SND(fd(35, 37), "riser", -5)], 42: [SND(fd(42, 44) + 4 * i, "pop_soft", -6 - i * 0.2) for i in range(10)],
                   48: [SND(fd(48, 50), "pop_soft", -6)]})
MCAM = lambda push=0.05: cam([0.8, 3.0, -5.5], [1.4, 3.8, 10.0], push=push)

# 0 HOOK: a tiny car pops up next to Ash
S("hook", at(0), "street", [A("ash", -1.0, -6, 10, "hollowShock")], MCAM(0.06), vfx=[props(*COW(2.4, -4.4, fd(0, 11), 1.5, -1))], crowds=TOWN(2, walk=0.2))
# 16 My brother said it once. One car.
S("bro", at(16), "street", [A("bro", -1.0, -6, 10, "bigHappy")], MCAM(), vfx=[props(*COW(2.4, -4.4, fd(16, 20), 1.5, -1))])
# 23 Mom played a race game and said it nine times. Nine cars.
S("mom", at(23), "kitchen", [A("mom", 0, -7, 0, "laugh", clips=[HELD("presentPlate")])], cam([0, 3.4, -6], [1.2, 5.0, 11.5], push=0.04),
  vfx=[props(*PAD, *[p for i in range(9) for p in COW(-4.4 + 1.1 * i, -4.2 + 1.0 * (i % 2), fd(23, 28) + 4 * i, 0.55, 1 if i < 4 else -1, COLS[i % 5])])])
# 35 Then Grandpa yelled it from the racetrack,
S("roof", at(35), "street", [A("grandpa", -0.6, -6.5, 10, "scream", clips=[HELD("armsUp")])], cam([0.8, 4.4, -6], [1.6, 2.4, 10.0], push=0.07, shake=RUMBLE(fd(35, 37), 30)), vfx=[props(*FLAG)], crowds=TOWN(4, walk=0.2))
# 42 and cars filled the whole town.
S("herd", at(42), "plaza", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("armsUp")], talk=False)], cam([0, 3.0, -12], [1.5, 6.5, 9.0], push=0.06, fov=58),
  vfx=[props(*HERD(4, fd(42, 43), fd(42, 47), 70, avoid=(0, -6)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 48 Now Grandpa washes all the cars every morning.
S("wash", at(48), "street", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("presentPlate")])], cam([0, 3.4, -5.5], [1.0, 4.2, 11.0], push=0.04),
  vfx=[props(*WASH, *COW(-2.0, -4.0, -10, 1.6, 1, COLS[1]), *COW(3.6, -4.6, -10, 1.3, -1, COLS[2]))], crowds=TOWN(6, walk=0.2))
# 56 Did you say zoom today?
S("you", at(56), "street", [A("ash", -1.0, -6, 8, "smug", clips=[("handUpQuick", 57)])], MCAM(0.05), vfx=[props(*COW(2.4, -4.4, -10, 1.5, -1))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/zoom_cars.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
