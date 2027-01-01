"""Writes story.json for 'Roar Dinos'. usage: python3 projects/roar_dinos/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
def COW(x, z, f, s=1.0, d=1, c="#5cb85c"):
    """a small green dinosaur seen from the side, head toward +x (d=1) or -x (d=-1)"""
    k = dict(appear=f); L_ = "#3e8e3e"
    return [dict(shape="box", pos=[x, 1.1 * s, z], size=[1.2 * s, 0.9 * s, 0.7 * s], color=c, **k),
            dict(shape="box", pos=[x - d * 1.0 * s, 0.95 * s, z], size=[1.1 * s, 0.4 * s, 0.4 * s], color=c, rotZ=d * 15, **k),
            dict(shape="box", pos=[x - d * 1.6 * s, 0.75 * s, z], size=[0.6 * s, 0.22 * s, 0.24 * s], color=c, rotZ=d * 15, **k),
            dict(shape="box", pos=[x + d * 0.55 * s, 1.75 * s, z], size=[0.45 * s, 0.7 * s, 0.5 * s], color=c, **k),
            dict(shape="box", pos=[x + d * 0.85 * s, 2.15 * s, z], size=[0.85 * s, 0.45 * s, 0.56 * s], color=c, **k),
            dict(shape="box", pos=[x + d * 0.95 * s, 1.87 * s, z], size=[0.65 * s, 0.14 * s, 0.5 * s], color=L_, **k),
            *[dict(shape="box", pos=[x + d * (0.7 + 0.18 * i) * s, 1.97 * s, z + 0.26 * s], size=[0.07 * s, 0.1 * s, 0.03 * s], color="#ffffff", **k) for i in range(3)],
            dict(shape="ball", pos=[x + d * 0.95 * s, 2.28 * s, z + 0.29 * s], size=[0.08 * s] * 3, color="#1e1e22", **k),
            dict(shape="ball", pos=[x + d * 0.95 * s, 2.28 * s, z - 0.29 * s], size=[0.08 * s] * 3, color="#1e1e22", **k),
            *[dict(shape="box", pos=[x + lx * s, 0.35 * s, z + lz * s], size=[0.3 * s, 0.7 * s, 0.26 * s], color=L_, **k) for lx in (-0.25, 0.3) for lz in (-0.2, 0.2) if (lx < 0) == (lz < 0)],
            dict(shape="box", pos=[x + d * 0.85 * s, 1.35 * s, z + 0.2 * s], size=[0.3 * s, 0.1 * s, 0.1 * s], color=L_, rotZ=-d * 30, **k),
            *[dict(shape="box", pos=[x + d * dx * s, 1.62 * s, z], size=[0.2 * s, 0.22 * s, 0.1 * s], color="#f08a30", rotZ=45, **k) for dx in (-0.45, -0.1, 0.25)]]
COLS = ["#5cb85c", "#4aa0d8", "#e8a030", "#c070d0", "#e05a5a"]
def HERD(seed, f0, f1, n, x=(-12, 12), z=(-40, -2), avoid=None):
    r = random.Random(seed); out = []
    while n > 0:
        px, pz = r.uniform(*x), r.uniform(*z)
        if avoid and abs(px - avoid[0]) < 2.4 and abs(pz - avoid[1]) < 1.8: continue
        out += COW(px, pz, r.randint(f0, f1), r.uniform(0.9, 1.4), r.choice((1, -1)), r.choice(COLS)); n -= 1
    return out
BOOK = [dict(shape="box", pos=[0, 3.3, -4.5], size=[1.4, 1.0, 0.12], color="#3a8a3a"), dict(shape="box", pos=[0, 3.3, -4.43], size=[1.2, 0.85, 0.04], color="#fff6e0")]
ROOF = [dict(shape="box", pos=[0, 1.2, -4.2], size=[9, 0.5, 5], color="#a8402a", rotX=28), dict(shape="box", pos=[2.6, 2.6, -6.5], size=[1.0, 2.4, 1.0], color="#8a5a4a")]
MANUAL_SFX.update({0: [SND(fd(0, 11), "pop_c", -3)], 16: [SND(fd(16, 20), "pop_c", -3)],
                   23: [SND(fd(23, 28) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   35: [SND(fd(35, 37), "riser", -3)], 42: [SND(fd(42, 44) + 4 * i, "pop_soft", -6 - i * 0.2) for i in range(10)],
                   48: [SND(fd(48, 50), "pop_soft", -6)]})
MCAM = lambda push=0.05: cam([0.8, 3.0, -5.5], [1.4, 3.8, 10.0], push=push)

# 0 HOOK: a tiny dinosaur pops up next to Ash
S("hook", at(0), "street", [A("ash", -1.0, -6, 10, "hollowShock")], MCAM(0.06), vfx=[props(*COW(2.0, -4.6, fd(0, 11), 1.0, -1))], crowds=TOWN(2, walk=0.2))
# 16 My brother said it once. One dinosaur.
S("bro", at(16), "street", [A("bro", -1.0, -6, 10, "bigHappy")], MCAM(), vfx=[props(*COW(2.0, -4.6, fd(16, 20), 1.0, -1))])
# 23 Mom sang a dino song and said it nine times. Nine dinosaurs.
S("mom", at(23), "kitchen", [A("mom", 0, -7, 0, "laugh", clips=[("cheerLoop", 23)])], cam([0, 3.4, -6], [1.2, 5.0, 11.5], push=0.04),
  vfx=[props(*[p for i in range(9) for p in COW(-4.4 + 1.1 * i, -4.2 + 1.0 * (i % 2), fd(23, 28) + 4 * i, 0.55, 1 if i < 4 else -1, COLS[i % 5])])])
# 35 Then Grandpa roared it from the rooftop,
S("roof", at(35), "street", [A("grandpa", -0.6, -6.5, 10, "scream", clips=[HELD("armsUp")])], cam([0, 4.6, -6], [1.4, 1.6, 9.0], push=0.07, shake=RUMBLE(fd(35, 37), 30)), vfx=[props(*ROOF)])
# 42 and dinosaurs filled the whole town.
S("herd", at(42), "plaza", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("armsUp")], talk=False)], cam([0, 3.0, -12], [1.5, 6.5, 9.0], push=0.06, fov=58),
  vfx=[props(*HERD(4, fd(42, 43), fd(42, 47), 80, avoid=(0, -6)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 48 Now Grandpa walks his dinosaurs every single morning.
S("walk", at(48), "street", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("reachForward")])], cam([0, 3.2, -5], [1.0, 4.4, 11.0], push=0.04),
  vfx=[props(*COW(-3.0, -4.2, -10, 1.0, -1, COLS[1]), *COW(3.2, -4.4, -10, 1.0, 1, COLS[2]), *COW(-1.6, -2.6, -10, 0.8, -1), *COW(1.8, -2.4, -10, 0.8, 1, COLS[3]))], crowds=TOWN(6, walk=0.2))
# 56 Did you say roar today?
S("you", at(56), "street", [A("ash", -1.0, -6, 8, "smug", clips=[("handUpQuick", 57)])], MCAM(0.05), vfx=[props(*COW(2.0, -4.6, -10, 1.0, -1))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/roar_dinos.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
