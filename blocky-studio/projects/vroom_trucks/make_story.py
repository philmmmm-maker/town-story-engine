"""Writes story.json for 'Vroom Trucks'. usage: python3 projects/vroom_trucks/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
PAINT = ["#e8402a", "#2a7ae8", "#f2c230", "#3aa84a", "#f07a1a"]
def TRUCK(x, z, f, s=1.0, d=1, c=0, vel=None, start=0, cargo=None):
    """a small toy truck seen from the side, cab toward +x (d=1) or -x (d=-1); vel = it drives"""
    k = dict(appear=f)
    if vel: k.update(vel=vel, start=start)
    C = PAINT[c % len(PAINT)]
    out = [dict(shape="box", pos=[x - d * 0.3 * s, 0.75 * s, z], size=[1.4 * s, 0.8 * s, 0.8 * s], color=cargo or "#d8d4cc", **k),
           dict(shape="box", pos=[x + d * 0.65 * s, 0.6 * s, z], size=[0.6 * s, 0.9 * s, 0.8 * s], color=C, **k),
           dict(shape="box", pos=[x + d * 0.96 * s, 0.75 * s, z], size=[0.04 * s, 0.34 * s, 0.6 * s], color="#9fd0ff", **k),
           dict(shape="box", pos=[x + d * 0.65 * s, 0.78 * s, z + 0.41 * s], size=[0.36 * s, 0.3 * s, 0.02 * s], color="#9fd0ff", **k),
           dict(shape="box", pos=[x, 0.32 * s, z], size=[2.0 * s, 0.14 * s, 0.7 * s], color="#2a2a30", **k),
           *[dict(shape="cyl", pos=[x + wx * s, 0.2 * s, z + wz * s], size=[0.2 * s, 0.14 * s, 0.2 * s], color="#1a1a1e", rotX=90, **k) for wx in (-0.6, 0.65) for wz in (-0.38, 0.38)],
           *[dict(shape="cyl", pos=[x + wx * s, 0.2 * s, z + 0.46 * s], size=[0.09 * s, 0.02 * s, 0.09 * s], color="#c8c8d0", rotX=90, **k) for wx in (-0.6, 0.65)]]
    return out
def FLEET(seed, f0, f1, n, x=(-12, 12), z=(-40, -2), avoid=None):
    r = random.Random(seed); out = []
    while n > 0:
        px, pz = r.uniform(*x), r.uniform(*z)
        if avoid and abs(px - avoid[0]) < 2.6 and abs(pz - avoid[1]) < 1.8: continue
        out += TRUCK(px, pz, r.randint(f0, f1), r.uniform(1.0, 1.5), r.choice((1, -1)), r.randint(0, 4)); n -= 1
    return out
CART = [dict(shape="box", pos=[0, 1.9, -4.4], size=[2.4, 1.2, 1.4], color="#b8bcc4", opacity=0.75), dict(shape="box", pos=[0, 1.3, -4.4], size=[2.2, 0.1, 1.2], color="#8a8e96"),
        dict(shape="box", pos=[0, 2.7, -5.2], size=[2.2, 0.12, 0.12], color="#d83a3a"), *[dict(shape="cyl", pos=[sx, 0.35, -4.4 + sz], size=[0.22, 0.12, 0.22], color="#1a1a1e", rotX=90) for sx in (-1, 1) for sz in (-0.6, 0.6)],
        *[dict(shape="box", pos=[sx, 0.85, -4.4 + sz], size=[0.08, 1.0, 0.08], color="#8a8e96") for sx in (-1, 1) for sz in (-0.6, 0.6)]]
MIC = [dict(shape="ball", pos=[0.55, 4.35, -5.7], size=[0.32] * 3, color="#2a2a30"), dict(shape="cyl", pos=[0.55, 3.9, -5.75], size=[0.07, 0.7, 0.05], color="#c8c8d0"),
       dict(shape="cyl", pos=[0.55, 1.9, -5.8], size=[0.05, 3.6, 0.05], color="#4a4a52"), dict(shape="cyl", pos=[0.55, 0.05, -5.8], size=[0.5, 0.1, 0.5], color="#2a2a30")]
LIGHTS = [dict(shape="ball", pos=[-3 + 1.5 * i, 8.5, -8], size=[0.35] * 3, color=PAINT[i % 5], glow=2.0) for i in range(5)]
LETTER = [dict(shape="box", pos=[0, 3.3, -4.5], size=[1.0, 0.65, 0.06], color="#f6f2ea"), dict(shape="box", pos=[0, 3.42, -4.46], size=[0.9, 0.06, 0.02], color="#c8402a", rotZ=20),
          dict(shape="box", pos=[0, 3.42, -4.46], size=[0.9, 0.06, 0.02], color="#c8402a", rotZ=-20)]
MAIL = [dict(shape="box", pos=[2.0 + dx, 1.6 + 0.1 * i, -5.0], size=[0.7, 0.06, 0.45], color="#f6f2ea", rotY=10 * i) for i, dx in enumerate((-0.3, 0, 0.3))]
MANUAL_SFX.update({0: [SND(fd(0, 7), "pop_c", -3)], 8: [SND(0, "whoosh_quick", -4)], 17: [SND(fd(17, 22), "pop_c", -3)],
                   24: [SND(fd(24, 32) + 4 * i, "pop_soft", -5 - i * 0.3) for i in range(9)],
                   36: [SND(fd(36, 38), "riser", -3)], 43: [SND(fd(43, 44) + 4 * i, "pop_soft", -6 - i * 0.2) for i in range(10)],
                   49: [SND(fd(49, 51), "pop_soft", -6)]})
MCAM = lambda push=0.05: cam([0.8, 3.0, -5.5], [1.4, 3.8, 10.0], push=push)

# 0 HOOK: a tiny truck pops up next to Ash
S("hook", at(0), "street", [A("ash", -1.2, -6, 10, "hollowShock")], MCAM(0.06), vfx=[props(*TRUCK(2.2, -3.8, fd(0, 7), 1.4, -1))], crowds=TOWN(2, walk=0.2))
# 8 a tiny toy truck zooms up next to you: it drives across
S("zoom", at(8), "street", [A("ash", -1.2, -6.5, 25, "bigHappy", talk=False)], cam([1.0, 2.2, -5.2], [2.6, 3.0, 3.8], push=0.04),
  vfx=[props(*TRUCK(-3.0, -4.6, -10, 1.3, 1, 1, vel=[2.8, 0, 0]))], crowds=TOWN(2, walk=0.2))
# 17 My brother said it once. One truck.
S("bro", at(17), "street", [A("bro", -1.2, -6, 10, "bigHappy")], MCAM(), vfx=[props(*TRUCK(2.2, -3.8, fd(17, 23), 1.4, -1, 2))])
# 24 Mom pushed her shopping cart and said it nine times.
S("mom", at(24), "kitchen", [A("mom", 0, -7, 0, "laugh", clips=[HELD("reachForward")])], cam([0, 3.0, -6], [1.2, 4.6, 11.5], push=0.04),
  vfx=[props(*CART, *[p for i in range(9) for p in TRUCK(-4.8 + 1.2 * i, -2.6 + 0.8 * (i % 2), fd(24, 32) + 4 * i, 0.55, 1 if i < 4 else -1, i)])])
# 34 Nine trucks. (wide)
S("nine", at(34), "kitchen", [A("mom", 0, -7, 0, "bigHappy", clips=[HELD("reachForward")], talk=False)], cam([0, 2.2, -5], [-2.0, 5.6, 14.0], push=0.04),
  vfx=[props(*CART, *[p for i in range(9) for p in TRUCK(-4.8 + 1.2 * i, -2.6 + 0.8 * (i % 2), -10, 0.55, 1 if i < 4 else -1, i)])])
# 36 Then Grandpa sang it at karaoke night,
S("sing", at(36), "night", [A("grandpa", -0.4, -6.5, 10, "eyesClosedTalk", faces=[(38, "laugh")], clips=[("armsUp", 39)])],
  cam([0.2, 3.8, -6], [1.4, 4.4, 9.5], push=0.06, shake=IMPACT(fd(36, 38))), vfx=[props(*MIC, *LIGHTS)])
# 43 and trucks filled the whole town.
S("fill", at(43), "plaza", [A("grandpa", 0, -6, 0, "bigHappy", clips=[HELD("armsUp")], talk=False)], cam([0, 3.0, -12], [1.5, 6.5, 9.0], push=0.06, fov=58),
  vfx=[props(*FLEET(4, fd(43, 44), fd(43, 48), 80, avoid=(0, -6)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 49 Now Grandpa delivers everyone's mail with a tiny truck.
S("mail", at(49), "street", [A("grandpa", -1.0, -6, 15, "bigHappy", clips=[HELD("presentPlate")])], cam([0.4, 3.2, -5.5], [1.4, 4.0, 10.0], push=0.04),
  vfx=[props(*[dict(it, pos=[it["pos"][0] - 1.0, it["pos"][1], it["pos"][2]]) for it in LETTER], *TRUCK(2.0, -5.0, -10, 1.6, -1, 0, cargo="#2a6ad8"), *MAIL)], crowds=TOWN(6, walk=0.2))
# 58 Did you say vroom today?
S("you", at(58), "street", [A("ash", -1.2, -6, 8, "smug", clips=[("handUpQuick", 59)])], MCAM(0.05), vfx=[props(*TRUCK(2.2, -3.8, -10, 1.4, -1))], crowds=TOWN(3, walk=0.1))

story = {"audio": "audio/vroom_trucks.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
