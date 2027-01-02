"""Writes story.json for 'Tick Clocks'. usage: python3 projects/tick_clocks/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
RIMS = ["#e05a4a", "#3a8ee0", "#f2c230", "#5cb85c", "#c070d0"]
def CLOCK(x, z, f, s=1.0, c=0, y=0.0, spin=0):
    """a tiny alarm clock facing the camera (+z): round face, two bells on top, little feet, spinning hands"""
    k = dict(appear=f); R = RIMS[c % len(RIMS)]
    return [dict(shape="cyl", pos=[x, y + 0.75 * s, z], size=[0.55 * s, 0.3 * s, 0.55 * s], color=R, rotX=90, **k),
            dict(shape="cyl", pos=[x, y + 0.75 * s, z + 0.16 * s], size=[0.45 * s, 0.03 * s, 0.45 * s], color="#fffaf0", rotX=90, **k),
            dict(shape="box", pos=[x, y + 0.9 * s, z + 0.19 * s], size=[0.05 * s, 0.3 * s, 0.02 * s], color="#1a1a1a", **k),
            dict(shape="box", pos=[x + 0.1 * s, y + 0.75 * s, z + 0.2 * s], size=[0.22 * s, 0.05 * s, 0.02 * s], color="#1a1a1a", spin=spin, **k),
            *[dict(shape="ball", pos=[x + dx * s, y + 1.32 * s, z], size=[0.25 * s, 0.2 * s, 0.25 * s], color=R, **k) for dx in (-0.3, 0.3)],
            *[dict(shape="box", pos=[x + dx * s, y + 0.15 * s, z], size=[0.1 * s, 0.25 * s, 0.1 * s], color="#2a2a2e", rotZ=dx * 60, **k) for dx in (-0.3, 0.3)]]
def PILE(seed, f0, f1, n, x=(-12, 12), z=(-40, -2), avoid=None):
    r = random.Random(seed); out = []
    while n > 0:
        px, pz = r.uniform(*x), r.uniform(*z)
        if avoid and abs(px - avoid[0]) < 1.8 and abs(pz - avoid[1]) < 1.6: continue
        out += CLOCK(px, pz, r.randint(f0, f1), r.uniform(1.0, 1.7), r.randint(0, 4)); n -= 1
    return out
CAKE = [dict(shape="cyl", pos=[0.9, 3.1, -4.4], size=[0.6, 0.55, 0.6], color="#f8d0e0"), dict(shape="cyl", pos=[0.9, 3.42, -4.4], size=[0.62, 0.1, 0.62], color="#ffffff"),
        dict(shape="cyl", pos=[0.9, 3.65, -4.4], size=[0.04, 0.35, 0.04], color="#f2c230"), dict(shape="ball", pos=[0.9, 3.87, -4.4], size=[0.08, 0.12, 0.08], color="#ff9a30", glow=1.5),
        dict(shape="cyl", pos=[0.9, 2.8, -4.4], size=[0.8, 0.05, 0.8], color="#e8e8ec")]
ROOF = [dict(shape="box", pos=[0, 1.2, -4.2], size=[9, 0.5, 5], color="#a8402a", rotX=28), dict(shape="box", pos=[2.6, 2.6, -6.5], size=[1.0, 2.4, 1.0], color="#8a5a4a")]
TOWER = [dict(shape="box", pos=[-3.6, 5.0, -12], size=[3.0, 10, 3.0], color="#c8a880"), dict(shape="cyl", pos=[-3.6, 7.8, -10.45], size=[1.2, 0.1, 1.2], color="#fffaf0", rotX=90),
         dict(shape="box", pos=[-3.6, 8.2, -10.35], size=[0.12, 0.8, 0.05], color="#1a1a1a"), dict(shape="box", pos=[-3.3, 7.8, -10.35], size=[0.6, 0.12, 0.05], color="#1a1a1a"),
         dict(shape="cyl", pos=[-3.6, 11.0, -12], size=[0.2, 2.2, 2.3], color="#6a3a2a")]
WATCH = [dict(shape="box", pos=[-1.15, 2.95, -5.0], size=[0.45, 0.2, 0.5], color="#2a2a2e"), dict(shape="cyl", pos=[-1.15, 3.07, -4.9], size=[0.2, 0.05, 0.2], color="#f2c230")]
MANUAL_SFX.update({0: [SND(fd(0, 12), "pop_c", -3)], 17: [SND(fd(17, 21), "pop_c", -3)],
                   24: [SND(fd(24, 28) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   35: [SND(fd(35, 37), "pop_c", -4)], 42: [SND(fd(42, 44) + 4 * i, "pop_soft", -6 - i * 0.2) for i in range(10)],
                   48: [SND(fd(48, 51), "bell_pop", -6)]})
MCAM = lambda push=0.05: cam([0.6, 3.0, -5.5], [1.4, 3.8, 9.5], push=push)

# 0 HOOK: a tiny clock pops up next to Ash
S("hook", at(0), "street", [A("ash", -1.0, -6, 10, "hollowShock")], MCAM(0.06), vfx=[props(*CLOCK(2.0, -4.6, fd(0, 12), 1.2, 0, spin=360))], crowds=TOWN(2, walk=0.2))
# 17 My brother said it once. One clock.
S("bro", at(17), "street", [A("bro", -1.0, -6, 10, "bigHappy")], MCAM(), vfx=[props(*CLOCK(2.0, -4.6, fd(17, 21), 1.2, 1, spin=360))])
# 24 Mom baked a cake and said it nine times. Nine clocks.
S("mom", at(24), "kitchen", [A("mom", 0, -6, 0, "laugh", clips=[HELD("presentPlate")])], cam([0, 3.4, -6], [1.2, 4.8, 10.5], push=0.04),
  vfx=[props(*CAKE, *[p for i in range(9) for p in CLOCK(-4.0 + 1.0 * i, -3.6 + 0.8 * (i % 2), fd(24, 28) + 4 * i, 0.7, i, spin=540)])])
# 35 Then Grandpa yelled it from the rooftop,
S("roof", at(35), "street", [A("grandpa", -0.6, -6.5, 10, "scream", clips=[HELD("armsUp")])], cam([0, 4.6, -6], [1.4, 1.6, 9.0], push=0.07, shake=RUMBLE(fd(35, 37), 30)), vfx=[props(*ROOF)])
# 42 and clocks filled the whole town.
S("fill", at(42), "plaza", [A("grandpa", 0, -6, 0, "hollowShock", clips=[HELD("armsUp")], talk=False)], cam([0, 3.0, -12], [1.5, 6.5, 9.0], push=0.06, fov=58),
  vfx=[props(*PILE(4, fd(42, 43), fd(42, 47), 110, avoid=(0, -6)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 48 Now Grandpa is never late, not even once.
S("late", at(48), "street", [A("grandpa", 0.6, -6, -10, "smug", clips=[HELD("presentPlate")])], cam([0, 3.6, -7], [-0.5, 5.0, 11.5], push=0.04),
  vfx=[props(*TOWER, *WATCH)], crowds=TOWN(4, walk=0.3))
# 56 Did you say tick tock today?
S("you", at(56), "street", [A("ash", -1.0, -6, 8, "smug", clips=[("handUpQuick", 57)])], MCAM(0.05), vfx=[props(*CLOCK(2.0, -4.6, -10, 1.2, 2, spin=360))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/tick_clocks.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
