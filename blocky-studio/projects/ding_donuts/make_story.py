"""Writes story.json for 'Ding Donuts'. usage: python3 projects/ding_donuts/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
def COW(x, z, f, s=1.0, d=1, c="#f48cb8"):
    """a small donut standing up like a wheel, facing the camera: dough ring, frosting, a hole and sprinkles"""
    k = dict(appear=f); y = 0.55 * s
    SP = ["#ffffff", "#ffd84a", "#4ab8ff", "#7ad85a", "#ff6a5a"]
    return [dict(shape="cyl", pos=[x, y, z], size=[0.55 * s, 0.32 * s, 0.55 * s], color="#d89a52", rotX=90, **k),
            dict(shape="cyl", pos=[x, y, z + 0.13 * s], size=[0.5 * s, 0.1 * s, 0.5 * s], color=c, rotX=90, **k),
            dict(shape="cyl", pos=[x, y, z + 0.17 * s], size=[0.17 * s, 0.1 * s, 0.17 * s], color="#8a5a2a", rotX=90, **k),
            *[dict(shape="box", pos=[x + math.cos(a) * 0.34 * s, y + math.sin(a) * 0.34 * s, z + 0.19 * s], size=[0.1 * s, 0.035 * s, 0.03 * s], color=SP[j % 5], rotZ=math.degrees(a) * 2.3, **k)
              for j, a in enumerate([q * 0.9 for q in range(7)])]]
COLS = ["#f48cb8", "#7a4a2a", "#f6f2ea", "#ffd84a", "#9ad0ff"]
def HERD(seed, f0, f1, n, x=(-12, 12), z=(-40, -2), avoid=None):
    r = random.Random(seed); out = []
    while n > 0:
        px, pz = r.uniform(*x), r.uniform(*z)
        if avoid and abs(px - avoid[0]) < 2.4 and abs(pz - avoid[1]) < 1.8: continue
        out += COW(px, pz, r.randint(f0, f1), r.uniform(0.9, 1.4), r.choice((1, -1)), r.choice(COLS)); n -= 1
    return out
BOOK = [dict(shape="box", pos=[0, 3.3, -4.5], size=[1.4, 1.0, 0.12], color="#3a8a3a"), dict(shape="box", pos=[0, 3.3, -4.43], size=[1.2, 0.85, 0.04], color="#fff6e0")]
ROOF = [dict(shape="box", pos=[0, 1.2, -4.2], size=[9, 0.5, 5], color="#a8402a", rotX=28), dict(shape="box", pos=[2.6, 2.6, -6.5], size=[1.0, 2.4, 1.0], color="#8a5a4a")]
HANDBELL = [dict(shape="cyl", pos=[0, 3.4, -5.5], size=[0.2, 0.7, 0.55], color="#f2c230"), dict(shape="cyl", pos=[0, 4.0, -5.5], size=[0.07, 0.5, 0.07], color="#7a4a2a"),
            dict(shape="ball", pos=[0, 3.0, -5.5], size=[0.12] * 3, color="#c89a20")]
TOWER = [dict(shape="cyl", pos=[0, 8.9, -6.6], size=[0.7, 2.4, 1.9], color="#f2c230"), dict(shape="ball", pos=[0, 7.6, -6.6], size=[0.4] * 3, color="#c89a20"),
         dict(shape="box", pos=[0, 10.4, -6.6], size=[5.4, 0.5, 0.6], color="#6a4a32"), dict(shape="box", pos=[-2.5, 5.2, -7.2], size=[0.5, 10.4, 0.5], color="#6a4a32"),
         dict(shape="box", pos=[2.5, 5.2, -7.2], size=[0.5, 10.4, 0.5], color="#6a4a32"), dict(shape="cyl", pos=[0.2, 7.0, -6.2], size=[0.05, 2.6, 0.05], color="#e8d8b0")]
TRAY = [dict(shape="cyl", pos=[0, 3.3, -4.5], size=[1.2, 0.1, 1.2], color="#f6f6f6")] + [p for i, dx in enumerate((-0.6, 0, 0.6)) for p in COW(dx, -4.4, -10, 0.6, 1, COLS[i])]
TRAY = TRAY[:1] + [dict(p, pos=[p["pos"][0], p["pos"][1] + 3.35, p["pos"][2]]) for p in TRAY[1:]]
MANUAL_SFX.update({0: [SND(fd(0, 11), "pop_c", -3)], 16: [SND(fd(16, 20), "pop_c", -3)],
                   23: [SND(fd(23, 24), "ding", -4)] + [SND(fd(23, 28) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)], 35: [SND(fd(35, 37), "ding", -1), SND(fd(35, 37), "riser", -5)], 42: [SND(fd(42, 44) + 4 * i, "pop_soft", -6 - i * 0.2) for i in range(10)],
                   48: [SND(fd(48, 50), "pop_soft", -6)]})
MCAM = lambda push=0.05: cam([0.8, 3.0, -5.5], [1.4, 3.8, 10.0], push=push)

# 0 HOOK: a tiny donut pops up next to Ash
S("hook", at(0), "street", [A("ash", -1.0, -6, 10, "hollowShock")], MCAM(0.06), vfx=[props(*COW(2.3, -4.6, fd(0, 11), 1.6, -1))], crowds=TOWN(2, walk=0.2))
# 16 My brother said it once. One donut.
S("bro", at(16), "street", [A("bro", -1.0, -6, 10, "bigHappy")], MCAM(), vfx=[props(*COW(2.3, -4.6, fd(16, 20), 1.6, -1))])
# 23 Mom rang a shiny bell and said it nine times. Nine donuts.
S("mom", at(23), "kitchen", [A("mom", 0, -7, 0, "laugh", clips=[HELD("presentPlate")])], cam([0, 3.4, -6], [1.2, 5.0, 11.5], push=0.04),
  vfx=[props(*[dict(it, pos=[it["pos"][0], it["pos"][1], it["pos"][2] - 1.0]) for it in HANDBELL], *[p for i in range(9) for p in COW(-4.4 + 1.1 * i, -4.0 + 0.8 * (i % 2), fd(23, 28) + 4 * i, 0.6, 1, COLS[i % 5])])])
# 35 Then Grandpa rang the giant tower bell,
S("roof", at(35), "street", [A("grandpa", -0.6, -6.5, 10, "scream", clips=[HELD("armsUp")])], cam([0, 6.2, -6], [1.6, 2.6, 11.0], push=0.06, shake=RUMBLE(fd(35, 37), 30)), vfx=[props(*TOWER)], crowds=TOWN(4, walk=0.2))
# 42 and donuts filled the whole town.
S("herd", at(42), "plaza", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("armsUp")], talk=False)], cam([0, 3.0, -12], [1.5, 6.5, 9.0], push=0.06, fov=58),
  vfx=[props(*HERD(4, fd(42, 43), fd(42, 47), 120, avoid=(0, -6)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 48 Now Grandpa shares donuts with everyone every morning.
S("share", at(48), "street", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("presentPlate")])], cam([0, 3.8, -5.5], [1.0, 4.2, 9.0], push=0.04),
  vfx=[props(*TRAY)], crowds=TOWN(6, walk=0.2))
# 56 Did you say ding today?
S("you", at(56), "street", [A("ash", -1.0, -6, 8, "smug", clips=[("handUpQuick", 57)])], MCAM(0.05), vfx=[props(*COW(2.3, -4.6, -10, 1.6, -1))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/ding_donuts.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
