"""Writes story.json for 'Choo Trains'. usage: python3 projects/choo_trains/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
def COW(x, z, f, s=1.0, d=1, c="#d8342c"):
    """a small toy steam train seen from the side, chimney toward +x (d=1) or -x (d=-1)"""
    k = dict(appear=f); K_ = "#22222a"
    return [dict(shape="box", pos=[x, 0.55 * s, z], size=[1.9 * s, 0.3 * s, 0.8 * s], color=K_, **k),
            dict(shape="cyl", pos=[x + d * 0.25 * s, 1.05 * s, z], size=[0.42 * s, 1.3 * s, 0.42 * s], color=c, rotZ=90, **k),
            dict(shape="cyl", pos=[x + d * 0.92 * s, 1.05 * s, z], size=[0.3 * s, 0.06 * s, 0.3 * s], color="#f2c230", rotZ=90, **k),
            dict(shape="cyl", pos=[x + d * 0.6 * s, 1.7 * s, z], size=[0.16 * s, 0.55 * s, 0.11 * s], color=K_, **k),
            dict(shape="box", pos=[x - d * 0.65 * s, 1.35 * s, z], size=[0.7 * s, 1.3 * s, 0.86 * s], color=c, **k),
            dict(shape="box", pos=[x - d * 0.65 * s, 2.05 * s, z], size=[0.9 * s, 0.12 * s, 1.0 * s], color=K_, **k),
            dict(shape="box", pos=[x - d * 0.65 * s, 1.55 * s, z + 0.44 * s], size=[0.4 * s, 0.4 * s, 0.02], color="#bfe4ff", **k),
            dict(shape="box", pos=[x + d * 1.05 * s, 0.45 * s, z], size=[0.3 * s, 0.3 * s, 0.7 * s], color="#f2c230", rotZ=d * 35, **k),
            *[dict(shape="cyl", pos=[x + wx * s, 0.35 * s, z + wz * s], size=[0.3 * s, 0.1 * s, 0.3 * s], color=K_, rotX=90, **k) for wx in (-0.6, 0.05, 0.6) for wz in (-0.42, 0.42)],
            *[dict(shape="ball", pos=[x + d * 0.6 * s, (2.15 + 0.35 * j) * s, z], size=[(0.18 + 0.08 * j) * s] * 3, color="#f4f4f4", **k) for j in range(2)]]
COLS = ["#d8342c", "#2a7ad8", "#2e9a4a", "#e8a030", "#8a4ac8"]
def HERD(seed, f0, f1, n, x=(-12, 12), z=(-40, -2), avoid=None):
    r = random.Random(seed); out = []
    while n > 0:
        px, pz = r.uniform(*x), r.uniform(*z)
        if avoid and abs(px - avoid[0]) < 2.4 and abs(pz - avoid[1]) < 1.8: continue
        out += COW(px, pz, r.randint(f0, f1), r.uniform(0.9, 1.4), r.choice((1, -1)), r.choice(COLS)); n -= 1
    return out
BOOK = [dict(shape="box", pos=[0, 3.3, -4.5], size=[1.4, 1.0, 0.12], color="#3a8a3a"), dict(shape="box", pos=[0, 3.3, -4.43], size=[1.2, 0.85, 0.04], color="#fff6e0")]
ROOF = [dict(shape="box", pos=[0, 1.2, -4.2], size=[9, 0.5, 5], color="#a8402a", rotX=28), dict(shape="box", pos=[2.6, 2.6, -6.5], size=[1.0, 2.4, 1.0], color="#8a5a4a")]
WHISTLE = [dict(shape="cyl", pos=[0.0, 4.35, -5.85], size=[0.14, 0.7, 0.14], color="#f2c230", rotX=90)]
MEGA = [dict(shape="cyl", pos=[1.35, 4.6, -5.9], size=[0.55, 1.3, 0.15], color="#f07a20", rotZ=90), dict(shape="cyl", pos=[2.02, 4.6, -5.9], size=[0.56, 0.05, 0.56], color="#ffffff", rotZ=90)]
def BIGTRAIN(z=-6):
    """a big engine with Grandpa standing in its open cab (he is at x 0): boiler to his right, cab walls round him"""
    R_, K_ = "#d8342c", "#22222a"
    return [dict(shape="box", pos=[2.2, 0.8, z], size=[7.5, 0.7, 3.0], color=K_),
            dict(shape="cyl", pos=[3.4, 2.4, z], size=[1.2, 4.2, 1.2], color=R_, rotZ=90), dict(shape="cyl", pos=[5.52, 2.4, z], size=[0.9, 0.1, 0.9], color="#f2c230", rotZ=90),
            dict(shape="cyl", pos=[4.6, 4.3, z], size=[0.4, 1.6, 0.3], color=K_),
            dict(shape="box", pos=[0, 1.7, z + 1.5], size=[2.6, 2.4, 0.2], color=R_), dict(shape="box", pos=[-1.3, 3.4, z], size=[0.2, 5.8, 3.0], color=R_),
            dict(shape="box", pos=[1.2, 3.4, z - 1.4], size=[0.3, 5.8, 0.3], color=R_), dict(shape="box", pos=[1.2, 3.4, z + 1.4], size=[0.3, 5.8, 0.3], color=R_),
            dict(shape="box", pos=[0, 6.4, z], size=[3.2, 0.3, 3.4], color=K_),
            *[dict(shape="cyl", pos=[wx, 0.9, z + 1.6], size=[0.8, 0.2, 0.8], color=K_, rotX=90) for wx in (-0.5, 2.2, 4.6)],
            dict(shape="box", pos=[6.2, 0.6, z], size=[0.6, 0.6, 2.4], color="#f2c230", rotZ=35),
            *[dict(shape="ball", pos=[4.6 + 0.5 * j, 5.6 + 0.6 * j, z], size=[0.4 + 0.15 * j] * 3, color="#f4f4f4") for j in range(3)]]
MANUAL_SFX.update({0: [SND(fd(0, 11), "pop_c", -3)], 16: [SND(fd(16, 20), "pop_c", -3)],
                   23: [SND(fd(23, 28) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   35: [SND(fd(35, 37), "riser", -3)], 42: [SND(fd(42, 44) + 4 * i, "pop_soft", -6 - i * 0.2) for i in range(10)],
                   48: [SND(fd(48, 50), "pop_soft", -6)]})
MCAM = lambda push=0.05: cam([0.8, 3.0, -5.5], [1.4, 3.8, 10.0], push=push)

# 0 HOOK: a tiny train pops up next to Ash
S("hook", at(0), "street", [A("ash", -1.0, -6, 10, "hollowShock")], MCAM(0.06), vfx=[props(*COW(2.0, -4.6, fd(0, 11), 1.0, -1))], crowds=TOWN(2, walk=0.2))
# 16 My brother said it once. One train.
S("bro", at(16), "street", [A("bro", -1.0, -6, 10, "bigHappy")], MCAM(), vfx=[props(*COW(2.0, -4.6, fd(16, 20), 1.0, -1))])
# 23 Mom blew a toy whistle and said it nine times. Nine trains.
S("mom", at(23), "kitchen", [A("mom", 0, -7, 0, "laugh")], cam([0, 3.4, -6], [1.2, 5.0, 11.5], push=0.04),
  vfx=[props(*WHISTLE, *[p for i in range(9) for p in COW(-4.4 + 1.1 * i, -4.2 + 1.0 * (i % 2), fd(23, 28) + 4 * i, 0.55, 1 if i < 4 else -1, COLS[i % 5])])])
# 35 Then Grandpa yelled it through a megaphone,
S("roof", at(35), "street", [A("grandpa", -0.6, -6.5, 10, "scream", clips=[HELD("reachForward")])], cam([0, 4.4, -6], [1.6, 3.2, 9.0], push=0.07, shake=RUMBLE(fd(35, 37), 30)), vfx=[props(*MEGA)], crowds=TOWN(4, walk=0.2))
# 42 and trains filled the whole town.
S("herd", at(42), "plaza", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("armsUp")], talk=False)], cam([0, 3.0, -12], [1.5, 6.5, 9.0], push=0.06, fov=58),
  vfx=[props(*HERD(4, fd(42, 43), fd(42, 47), 70, avoid=(0, -6)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 48 Now Grandpa drives a train every single morning.
S("drive", at(48), "street", [A("grandpa", 0, -6, 0, "bigHappy", clips=[("wave", 50)])], cam([1.6, 3.4, -6], [-2.0, 4.6, 12.0], push=0.04),
  vfx=[props(*BIGTRAIN())], crowds=TOWN(6, walk=0.2))
# 56 Did you say choo today?
S("you", at(56), "street", [A("ash", -1.0, -6, 8, "smug", clips=[("handUpQuick", 57)])], MCAM(0.05), vfx=[props(*COW(2.0, -4.6, -10, 1.0, -1))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/choo_trains.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
