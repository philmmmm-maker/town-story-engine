"""Writes story.json for 'Splash Whales'. usage: python3 projects/splash_whales/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
def COW(x, z, f, s=1.0, d=1, c="#3a78c8", y0=0.0):
    """a small blue whale seen from the side, head toward +x (d=1) or -x (d=-1), with a little water spout"""
    k = dict(appear=f); y = y0 + 0.6 * s
    return [dict(shape="box", pos=[x, y, z], size=[1.6 * s, 0.9 * s, 0.9 * s], color=c, **k),
            dict(shape="box", pos=[x + d * 0.1 * s, y - 0.35 * s, z], size=[1.3 * s, 0.22 * s, 0.92 * s], color="#dfe8f0", **k),
            dict(shape="box", pos=[x - d * 1.0 * s, y + 0.05 * s, z], size=[0.6 * s, 0.5 * s, 0.6 * s], color=c, **k),
            dict(shape="box", pos=[x - d * 1.4 * s, y + 0.35 * s, z], size=[0.3 * s, 0.14 * s, 0.9 * s], color=c, rotZ=d * 25, **k),
            *[dict(shape="ball", pos=[x + d * 0.5 * s, y + 0.12 * s, z + dz * s], size=[0.08 * s] * 3, color="#1e1e22", **k) for dz in (-0.46, 0.46)],
            dict(shape="box", pos=[x + d * 0.2 * s, y - 0.3 * s, z + 0.48 * s], size=[0.35 * s, 0.12 * s, 0.1 * s], color=c, rotZ=-d * 30, **k),
            *[dict(shape="ball", pos=[x + (d * 0.3 + dx) * s, y + (0.75 + 0.3 * j) * s, z], size=[(0.13 + 0.03 * j) * s] * 3, color="#bfe8ff", **k) for j, dx in enumerate((0, -0.15, 0.15))]]
COLS = ["#3a78c8", "#5a9ad8", "#2a5aa0", "#4a88b8", "#6a7ac8"]
def HERD(seed, f0, f1, n, x=(-12, 12), z=(-40, -2), avoid=None):
    r = random.Random(seed); out = []
    while n > 0:
        px, pz = r.uniform(*x), r.uniform(*z)
        if avoid and abs(px - avoid[0]) < 2.4 and abs(pz - avoid[1]) < 1.8: continue
        out += COW(px, pz, r.randint(f0, f1), r.uniform(0.9, 1.4), r.choice((1, -1)), r.choice(COLS)); n -= 1
    return out
BOOK = [dict(shape="box", pos=[0, 3.3, -4.5], size=[1.4, 1.0, 0.12], color="#3a8a3a"), dict(shape="box", pos=[0, 3.3, -4.43], size=[1.2, 0.85, 0.04], color="#fff6e0")]
ROOF = [dict(shape="box", pos=[0, 1.2, -4.2], size=[9, 0.5, 5], color="#a8402a", rotX=28), dict(shape="box", pos=[2.6, 2.6, -6.5], size=[1.0, 2.4, 1.0], color="#8a5a4a")]
PUDDLE = [dict(shape="cyl", pos=[0, 0.03, -6.6], size=[2.6, 0.05, 2.6], color="#5aa0e0")] + \
         [dict(shape="ball", pos=[1.4 * math.cos(a), 0.5 + 0.3 * (j % 3), -6.6 + 1.2 * math.sin(a)], size=[0.2 + 0.05 * (j % 2)] * 3, color="#bfe8ff") for j, a in enumerate([q * 0.8 for q in range(8)])]
def POOL(z=-6, y=2.1):
    """a pool round the actor: the water top hides the legs, so he stands waist deep"""
    return [dict(shape="box", pos=[0, y / 2, z + 1], size=[18, y, 12], color="#3a8ad8"), dict(shape="box", pos=[0, y + 0.1, z + 7.1], size=[18.4, 0.3, 0.6], color="#e8e0d0")]
SPLASH = [dict(shape="ball", pos=[1.6 * math.cos(a), 2.6 + 0.6 * (j % 3), -5.6 + 0.8 * math.sin(a)], size=[0.3 + 0.1 * (j % 2)] * 3, color="#bfe8ff") for j, a in enumerate([q * 0.7 for q in range(9)])]
MANUAL_SFX.update({0: [SND(fd(0, 11), "pop_c", -3)], 16: [SND(fd(16, 20), "pop_c", -3)],
                   23: [SND(fd(23, 24), "splash", -4)] + [SND(fd(23, 28) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   35: [SND(fd(35, 37), "splash", -1), SND(fd(35, 37), "riser", -6)], 42: [SND(fd(42, 44) + 4 * i, "pop_soft", -6 - i * 0.2) for i in range(10)],
                   48: [SND(fd(48, 50), "pop_soft", -6)]})
MCAM = lambda push=0.05: cam([0.8, 3.0, -5.5], [1.4, 3.8, 10.0], push=push)

# 0 HOOK: a tiny whale pops up next to Ash
S("hook", at(0), "street", [A("ash", -1.0, -6, 10, "hollowShock")], MCAM(0.06), vfx=[props(*COW(2.4, -4.4, fd(0, 11), 1.5, -1))], crowds=TOWN(2, walk=0.2))
# 16 My brother said it once. One whale.
S("bro", at(16), "street", [A("bro", -1.0, -6, 10, "bigHappy")], MCAM(), vfx=[props(*COW(2.4, -4.4, fd(16, 20), 1.5, -1))])
# 23 Mom jumped in a puddle and said it nine times. Nine whales.
S("mom", at(23), "street", [A("mom", 0, -7, 0, "laugh", clips=[HELD("armsUp")])], cam([0, 3.4, -6], [1.2, 5.0, 11.5], push=0.04),
  vfx=[props(*PUDDLE, *[p for i in range(9) for p in COW(-4.4 + 1.1 * i, -4.0 + 0.8 * (i % 2), fd(23, 28) + 4 * i, 0.55, 1 if i < 4 else -1, COLS[i % 5])])], crowds=TOWN(3, walk=0.2))
# 35 Then Grandpa jumped into the town pool,
S("roof", at(35), "street", [A("grandpa", -0.6, -6.5, 10, "scream", clips=[HELD("armsUp")])], cam([0, 4.0, -6], [1.4, 3.6, 9.0], push=0.07, shake=RUMBLE(fd(35, 37), 30)), vfx=[props(*POOL(-6.5), *[dict(it, appear=fd(35, 37)) for it in SPLASH])], crowds=TOWN(4, walk=0.2))
# 42 and whales filled the whole town.
S("herd", at(42), "plaza", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("armsUp")], talk=False)], cam([0, 3.0, -12], [1.5, 6.5, 9.0], push=0.06, fov=58),
  vfx=[props(*HERD(4, fd(42, 43), fd(42, 47), 80, avoid=(0, -6)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 48 Now Grandpa swims with whales every single morning.
S("swim", at(48), "street", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("armsUp")])], cam([0, 3.6, -5], [1.0, 4.4, 11.0], push=0.04),
  vfx=[props(*POOL(), *COW(-3.0, -4.0, -10, 1.5, 1, COLS[0], 1.6), *COW(3.2, -4.4, -10, 1.5, -1, COLS[1], 1.6))], crowds=TOWN(6, walk=0.2))
# 56 Did you say splash today?
S("you", at(56), "street", [A("ash", -1.0, -6, 8, "smug", clips=[("handUpQuick", 57)])], MCAM(0.05), vfx=[props(*COW(2.4, -4.4, -10, 1.5, -1))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/splash_whales.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
