"""Writes story.json for 'Morning Suns'. usage: python3 projects/morning_suns/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
def SUN(x, y, z, f, s=1.0, vel=(0, 0, 0)):
    """a tiny smiling sun facing the camera (+z) that pops in at frame f"""
    k = dict(appear=f, start=f, vel=list(vel))
    out = [dict(shape="ball", pos=[x, y, z], size=[0.9 * s] * 3, color="#ffd23a", glow=1.6, **k)]
    for i in range(8):
        a = i * math.pi / 4
        out.append(dict(shape="box", pos=[x + math.cos(a) * 0.75 * s, y + math.sin(a) * 0.75 * s, z - 0.05], size=[0.42 * s, 0.12 * s, 0.1 * s], color="#ffb02a", glow=1.0, rotZ=math.degrees(a), **k))
    out += [dict(shape="ball", pos=[x + dx * s, y + 0.1 * s, z + 0.42 * s], size=[0.1 * s, 0.1 * s, 0.05 * s], color="#5a3a1a", **k) for dx in (-0.16, 0.16)]
    out.append(dict(shape="box", pos=[x, y - 0.14 * s, z + 0.43 * s], size=[0.26 * s, 0.06 * s, 0.04 * s], color="#5a3a1a", **k))
    return out
def SKYFULL(seed, f0, f1, n=40):
    r = random.Random(seed); out = []
    for i in range(n):
        x, y, z = r.uniform(-15, 15), r.uniform(6, 15), r.uniform(-34, -10)
        out += SUN(x, y, z, r.randint(f0, f1), r.uniform(1.0, 1.8))
    return out
SHADES = lambda x, y, z, f=0: [dict(shape="box", pos=[x + dx, y, z], size=[0.42, 0.26, 0.06], color="#111111", appear=f) for dx in (-0.25, 0.25)] + [dict(shape="box", pos=[x, y + 0.04, z], size=[0.2, 0.06, 0.06], color="#111111", appear=f)]
GLARE = [dict(shape="box", pos=[0, 6, -3], size=[40, 20, 0.1], color="#fff6c8", opacity=0.28)]
MANUAL_SFX.update({0: [SND(fd(0, 12), "pop_c", -3)], 17: [SND(fd(17, 22), "pop_c", -3)], 24: [SND(fd(24, 30) + 4 * i, "pop_c", -5 - i) for i in range(5)],
                   32: [SND(fd(32, 38), "riser", -2)], 43: [SND(fd(43, 48), "whoosh_air", -1)] + [SND(fd(43, 48) + 6 * i, "pop_soft", -6) for i in range(6)], 53: [SND(fd(53, 59), "pop_soft", -6)]})

# 0 HOOK: a tiny sun pops up over Ash
S("hook", at(0), "dusk", [A("ash", 0, -6, 6, "bigHappy")], cam([0, 5.2, -6], [1.2, 4.8, 8.0], push=0.1),
  vfx=[props(*SUN(0.2, 7.0, -6.2, fd(0, 12), 1.0))], crowds=TOWN(2, walk=0.2))
# 17 My brother said it once. One sun.
S("bro", at(17), "dusk", [A("bro", 0, -6, 6, "dotSmile")], cam([0, 5.2, -6], [1.2, 4.8, 8.0], push=0.05),
  vfx=[props(*SUN(0.2, 7.0, -6.2, fd(17, 22), 1.0))])
# 24 Mom said it to the neighbors. Five suns.
S("mom", at(24), "street", [A("mom", 0, -6, 6, "laugh")], cam([0, 5.6, -6], [1.4, 5.2, 9.5], push=0.05),
  vfx=[props(*[p for i in range(5) for p in SUN(-3.2 + 1.6 * i, 7.2 + 0.5 * (i % 2), -6.4, fd(24, 30) + 4 * i, 0.8)])], crowds=TOWN(3, walk=0.2))
# 32 Then Grandpa said good morning to every single person in town,
S("grandpa", at(32), "street", [A("grandpa", 0, -6, 6, "bigHappy", clips=[("wave", 34)])], cam([0, 4.4, -6], [1.6, 4.6, 9.0], push=0.06),
  vfx=[props(*SKYFULL(1, 0, fd(32, 42), 14))], crowds=TOWN(4, walk=0.3, cheer=0.3))
# 43 and the sky got so bright that everyone needed sunglasses.
S("bright", at(43), "street", [A("grandpa", 0, -6, 6, "hollowShock", talk=False)], cam([0, 5.4, -6], [1.2, 3.6, 7.0], push=0.03, fov=60),
  vfx=[props(*SKYFULL(2, -20, fd(43, 48), 60), *SHADES(0, 4.5, -5.4, fd(43, 51)))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 53 Now he says it in a whisper.
S("whisper", at(53), "street", [A("grandpa", 0, -6, 6, "dotSmile", talk=False)], cam([0, 4.6, -6], [1.2, 4.6, 7.5], push=0.04),
  vfx=[props(*SUN(0.2, 6.8, -6.2, fd(53, 59), 0.5))])
# 60 Did you say good morning today?
S("you", at(60), "street", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 61)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05),
  vfx=[props(*SUN(2.2, 6.6, -6.4, -10, 0.8))], crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/morning_suns.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
