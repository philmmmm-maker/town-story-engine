"""Writes story.json for 'Ahoy Boats'. usage: python3 projects/ahoy_boats/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
HULLS = ["#e05a4a", "#3a8ee0", "#f2c230", "#5cb85c", "#c070d0"]
def BOAT(x, z, f, s=1.0, c=0, y=0.0):
    """a tiny sailboat seen from the side: a hull, a mast and a white sail"""
    k = dict(appear=f); H = HULLS[c % len(HULLS)]
    return [dict(shape="box", pos=[x, y + 0.25 * s, z], size=[1.5 * s, 0.4 * s, 0.6 * s], color=H, **k),
            dict(shape="box", pos=[x + 0.85 * s, y + 0.35 * s, z], size=[0.4 * s, 0.3 * s, 0.45 * s], color=H, rotZ=35, **k),
            dict(shape="box", pos=[x, y + 0.47 * s, z], size=[1.5 * s, 0.06 * s, 0.62 * s], color="#f4f0e6", **k),
            dict(shape="cyl", pos=[x, y + 1.15 * s, z], size=[0.04 * s, 1.3 * s, 0.04 * s], color="#8a5a32", **k),
            dict(shape="box", pos=[x - 0.35 * s, y + 1.2 * s, z], size=[0.6 * s, 1.0 * s, 0.03 * s], color="#ffffff", **k),
            dict(shape="box", pos=[x + 0.1 * s, y + 1.86 * s, z], size=[0.25 * s, 0.14 * s, 0.03 * s], color="#e05a4a", **k)]
def FLEET(seed, f0, f1, n, x=(-12, 12), z=(-40, -2), avoid=None):
    r = random.Random(seed); out = []
    while n > 0:
        px, pz = r.uniform(*x), r.uniform(*z)
        if avoid and abs(px - avoid[0]) < 2.0 and abs(pz - avoid[1]) < 1.6: continue
        out += BOAT(px, pz, r.randint(f0, f1), r.uniform(1.0, 1.7), r.randint(0, 4)); n -= 1
    return out
ROD = [dict(shape="cyl", pos=[0.9, 3.9, -4.6], size=[0.04, 2.6, 0.05], color="#5a3a20", rotZ=-40), dict(shape="cyl", pos=[2.6, 2.5, -4.6], size=[0.01, 2.6, 0.01], color="#e8e8e8")]
WATERP = [dict(shape="box", pos=[0, 0.04, -3.0], size=[30, 0.08, 6], color="#4aa8e0", glow=0.2)]
ROOF = [dict(shape="box", pos=[0, 1.2, -4.2], size=[9, 0.5, 5], color="#a8402a", rotX=28), dict(shape="box", pos=[2.6, 2.6, -6.5], size=[1.0, 2.4, 1.0], color="#8a5a4a")]
SHIP = [dict(shape="box", pos=[0, 0.9, -9.5], size=[12, 1.8, 3.2], color="#8a4a2a"), dict(shape="box", pos=[0, 1.85, -9.5], size=[12.2, 0.15, 3.3], color="#f4f0e6"),
        dict(shape="box", pos=[6.6, 1.2, -9.5], size=[2.2, 1.4, 2.6], color="#8a4a2a", rotZ=30)] + \
       [p for x in (-3.5, 0.5, 4.0) for p in (dict(shape="cyl", pos=[x, 5.0, -9.5], size=[0.12, 6.5, 0.12], color="#6a4a2a"),
                                             dict(shape="box", pos=[x, 5.4, -9.4], size=[2.8, 3.0, 0.06], color="#ffffff"))] + \
       [dict(shape="box", pos=[0.5, 8.6, -9.5], size=[1.0, 0.5, 0.05], color="#e05a4a")] + \
       [dict(shape="ball", pos=[x, 1.0, -7.88], size=[0.35, 0.35, 0.05], color="#f2c230") for x in (-4.5, -2.5, -0.5, 1.5, 3.5)]
HAT = [dict(shape="box", pos=[0, 5.3, -6], size=[1.5, 0.45, 0.9], color="#1e2a4a"), dict(shape="box", pos=[0, 5.35, -5.54], size=[0.35, 0.25, 0.04], color="#f2c230")]
MANUAL_SFX.update({0: [SND(fd(0, 11), "pop_c", -3)], 15: [SND(fd(15, 19), "pop_c", -3)],
                   22: [SND(fd(22, 26) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   32: [SND(fd(32, 34), "pop_c", -4)], 39: [SND(fd(39, 41) + 4 * i, "pop_soft", -6 - i * 0.2) for i in range(10)],
                   45: [SND(fd(45, 49), "bell_pop", -6)]})
MCAM = lambda push=0.05: cam([0.6, 3.0, -5.5], [1.4, 3.8, 9.5], push=push)

# 0 HOOK: a tiny boat sails up next to Ash
S("hook", at(0), "street", [A("ash", -1.0, -6, 10, "hollowShock")], MCAM(0.06), vfx=[props(*BOAT(2.1, -4.6, fd(0, 11), 1.2, 0))], crowds=TOWN(2, walk=0.2))
# 15 My brother said it once. One boat.
S("bro", at(15), "street", [A("bro", -1.0, -6, 10, "bigHappy")], MCAM(), vfx=[props(*BOAT(2.1, -4.6, fd(15, 19), 1.2, 1))])
# 22 Mom went fishing and said it nine times. Nine boats.
S("mom", at(22), "river", [A("mom", -0.6, -6.5, 0, "laugh", clips=[HELD("reachForward")])], cam([0, 3.4, -6], [1.2, 4.8, 11.0], push=0.04),
  vfx=[props(*WATERP, *ROD, *[p for i in range(9) for p in BOAT(-4.4 + 1.1 * i, -2.0 + 0.9 * (i % 2), fd(22, 26) + 4 * i, 0.75, i)])])
# 32 Then Grandpa shouted it from the rooftop,
S("roof", at(32), "street", [A("grandpa", -0.6, -6.5, 10, "scream", clips=[HELD("armsUp")])], cam([0, 4.6, -6], [1.4, 1.6, 9.0], push=0.07, shake=RUMBLE(fd(32, 34), 30)), vfx=[props(*ROOF)])
# 39 and boats filled the whole town.
S("fill", at(39), "plaza", [A("grandpa", 0, -6, 0, "hollowShock", clips=[HELD("armsUp")], talk=False)], cam([0, 3.0, -12], [1.5, 6.5, 9.0], push=0.06, fov=58),
  vfx=[props(*FLEET(4, fd(39, 40), fd(39, 44), 100, avoid=(0, -6)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 45 Now Grandpa is the captain of the biggest ship in town.
S("ship", at(45), "street", [A("grandpa", 0, -6, 0, "bigHappy", clips=[("wave", fd(45, 47))])], cam([0, 3.6, -6], [0.5, 4.8, 12.5], push=0.04),
  vfx=[props(*SHIP, *HAT)], crowds=TOWN(4, walk=0.1))
# 56 Did you say ahoy today?
S("you", at(56), "street", [A("ash", -1.0, -6, 8, "smug", clips=[("handUpQuick", 57)])], MCAM(0.05), vfx=[props(*BOAT(2.1, -4.6, -10, 1.2, 2))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/ahoy_boats.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
