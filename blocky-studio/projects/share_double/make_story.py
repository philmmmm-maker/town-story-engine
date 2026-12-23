"""Writes story.json for 'Share Doubles'. usage: python3 projects/share_double/make_story.py (from the studio folder)"""
import os, math, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_c", g=0: {"type": t, "at": f, "gain": g}
def APPLE(x, y, z, f=None):
    out = [dict(shape="ball", pos=[x, y, z], size=[0.9, 0.85, 0.9], color="#d8322e"), dict(shape="box", pos=[x, y + 0.5, z], size=[0.08, 0.25, 0.08], color="#5a3a20"),
           dict(shape="box", pos=[x + 0.15, y + 0.55, z], size=[0.25, 0.08, 0.15], color="#4ade80")]
    if f is not None:
        for p in out: p["appear"] = f
    return out
def COOKIE(x, y, z, f=None):
    out = [dict(shape="cyl", pos=[x, y, z], size=[0.62, 0.14, 0.62], color="#c88a4a", rotX=70)]
    for dx, dy in ((-0.13, 0.1), (0.13, -0.07), (0.03, 0.16), (-0.1, -0.13)): out.append(dict(shape="ball", pos=[x + dx, y + dy, z + 0.07], size=[0.1] * 3, color="#4a2a1a"))
    if f is not None:
        for p in out: p["appear"] = f
    return out
def UMBRELLA(x, z, col, f=None, h=6.6):
    out = [dict(shape="cyl", pos=[x, h, z], size=[3.0, 0.35, 3.0], color=col), dict(shape="cyl", pos=[x, h + 0.25, z], size=[1.6, 0.25, 1.6], color=col),
           dict(shape="box", pos=[x, h - 1.3, z], size=[0.1, 2.6, 0.1], color="#3a3a48")]
    if f is not None:
        for p in out: p["appear"] = f
    return out
def PIE(x, y, z, f=None, s=1.0):
    out = [dict(shape="cyl", pos=[x, y, z], size=[1.4 * s, 0.35 * s, 1.4 * s], color="#d8a050"), dict(shape="cyl", pos=[x, y + 0.2 * s, z], size=[1.2 * s, 0.1 * s, 1.2 * s], color="#e8c080"),
           dict(shape="box", pos=[x, y + 0.27 * s, z], size=[0.9 * s, 0.04 * s, 0.12 * s], color="#b06030"), dict(shape="box", pos=[x, y + 0.27 * s, z], size=[0.12 * s, 0.04 * s, 0.9 * s], color="#b06030")]
    if f is not None:
        for p in out: p["appear"] = f
    return out
F8 = fd(0, 8) + 2
PIEF = lambda i: 4 + 3 * i
MANUAL_SFX.update({0: [SND(F8, "pop_b", 0), SND(F8 + 2, "ding", -6)], 16: [SND(2, "pop_b", 2), SND(4, "ding", -4)], 22: [SND(0, "thunder", -12)], 29: [SND(2, "pop_b", 2), SND(4, "ding", -4)],
                   42: [SND(PIEF(i), "pop_c", -4) for i in range(10)] + [SND(fd(42, 43), "crowd_cheer", -6)], 44: []})

SK = "street"
# 0 In this town, when you share something, it doubles.  HOOK: Ash holds out an apple, pop, now there are two
S("hook", at(0), SK, [A("ash", 0, -6, 6, "bigHappy", faces=[(8, "hollowShock")], clips=[HELD("presentPlate")], talk=False)], cam([0, 4.6, -5], [1.2, 4.2, 7.5], push=0.12, shake=IMPACT(F8)),
  vfx=[props(*APPLE(-0.45, 3.9, -4.6), *APPLE(0.55, 3.9, -4.6, F8))], crowds=TOWN(2, walk=0.3))
# 9 My brother shared his cookie with me.
S("cookie", at(9), SK, [A("bro", -1.1, -6, 50, "dotSmile", clips=[HELD("presentPlate")]), A("ash", 1.2, -6, -50, "bigHappy", talk=False)], med(0, -6, side=0.8, dist=11, ty=4.2, push=0.06),
  vfx=[props(*COOKIE(-0.1, 3.3, -5.4))], crowds=TOWN(3, walk=0.3))
# 16 Pop!
S("pop1", at(16), SK, [A("bro", -1.1, -6, 50, "hollowShock", clips=[HELD("presentPlate")], talk=False), A("ash", 1.2, -6, -50, "hollowShock", talk=False)], cam([0, 4.4, -5.5], [0.6, 4.2, 6.5], push=0.06, shake=IMPACT(2)),
  vfx=[props(*COOKIE(-0.4, 3.3, -5.4), *COOKIE(0.5, 3.3, -5.4, 2))])
# 17 Now we both had one.
S("both", at(17), SK, [A("bro", -1.3, -6, 20, "bigHappy", clips=[HELD("presentPlate")], talk=False), A("ash", 1.3, -6, -20, "bigHappy", clips=[HELD("presentPlate")], talk=False)],
  med(0, -6, side=0, dist=11, ty=4.2, push=0.05), vfx=[props(*COOKIE(-1.2, 3.3, -5.0), *COOKIE(1.2, 3.3, -5.0))], crowds=TOWN(4, walk=0.3))
# 22 Mom shared her umbrella with a stranger.
RAIN = cloud(0, -6, kind="mid", pos=[0, 13, -6], dark=0.6, size=8, rain=1.0)
S("umbrella", at(22), SK, [A("mom", -1.3, -6, 30, "dotSmile", clips=[HELD("pointUp")]), A("teacher", 1.4, -6, -30, "worried", talk=False)], cam([0, 6, -6], [0, 5.2, 12.5], push=0.05),
  vfx=[props(*UMBRELLA(-0.6, -6, "#ff4a8a")), RAIN])
# 29 Pop!
S("pop2", at(29), SK, [A("mom", -1.3, -6, 30, "hollowShock", clips=[HELD("pointUp")], talk=False), A("teacher", 1.4, -6, -30, "hollowShock", talk=False)], cam([0, 6, -6], [0, 5.2, 12.5], push=0.04, shake=IMPACT(2)),
  vfx=[props(*UMBRELLA(-1.0, -6, "#ff4a8a"), *UMBRELLA(1.6, -6, "#4ac8ff", 2)), RAIN])
# 30 Two umbrellas.
S("two", at(30), SK, [A("mom", -1.3, -6, 30, "bigHappy", clips=[HELD("pointUp")], talk=False), A("teacher", 1.4, -6, -30, "bigHappy", clips=[HELD("pointUp")], talk=False)], cam([0, 7, -6], [2, 6.0, 14], push=0.03, rise=2),
  vfx=[props(*UMBRELLA(-1.0, -6, "#ff4a8a"), *UMBRELLA(1.6, -6, "#4ac8ff")), RAIN])
# 32 Then Grandma shared her apple pie with the whole street.
S("pie", at(32), SK, [A("grandma", 0, -6, 6, "bigHappy", clips=[HELD("presentPlate")])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.06), vfx=[props(*PIE(0, 3.2, -4.8))], crowds=TOWN(5, walk=0.0, mood="stunned", z0=-40, z1=-14))
# 42 Pies everywhere!
r = random.Random(4); PIES = []
for i in range(14): PIES += PIE(r.uniform(-9, 9), r.uniform(7.5, 11), r.uniform(-30, -12), PIEF(i % 10) + (i // 10) * 2, 1.6)
S("everywhere", at(42), SK, [A("grandma", 0, -6, 6, "laugh", clips=[("armsUp", -1000)], talk=False)], cam([0, 6, -14], [3, 6.5, 6], push=0.03, rise=2), vfx=[props(*PIES)], crowds=TOWN(6, cheer=1.0, walk=0.0, z0=-40, z1=-10))
# 44 What would you share?
S("you", at(44), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 46)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), crowds=TOWN(3, walk=0.3))

story = {"audio": "audio/share_double.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
