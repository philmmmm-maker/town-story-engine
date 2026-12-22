"""Writes story.json for 'Cheer Fireworks'. usage: python3 projects/cheer_fireworks/make_story.py (from the studio folder)"""
import os, math, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_c", g=0: {"type": t, "at": f, "gain": g}
COLS = ["#ff4a4a", "#ffb02e", "#ffe84a", "#4aff7a", "#4ac8ff", "#a64aff", "#ff4ad2"]
def FIREWORK(x, z, f, h=16, col=None, n=26, spd=9, rise=12, size=0.75, seed=0):
    """a spark rises from the ground for `rise` frames, then bursts into a ring of sparks at height h"""
    r = random.Random(seed + int(x * 7) + f); col = col or r.choice(COLS); fb = f + rise; v = (h - 1) / (rise / 30)
    out = [dict(shape="ball", pos=[x, 1, z], size=[0.35, 0.9, 0.35], color="#fff6c8", glow=2.0, vel=[0, v, 0], start=f, appear=f)]
    for i in range(n):
        a = r.uniform(0, 2 * math.pi); e = r.uniform(-1.2, 1.2); s = spd * r.uniform(0.75, 1.1)
        out.append(dict(shape="ball", pos=[x, h, z], size=[size] * 3, color=col, glow=1.6, vel=[s * math.cos(a) * math.cos(e), s * math.sin(e) - 1.5, s * math.sin(a) * math.cos(e)], start=fb, appear=fb))
    return out
def SHOW(seed, n, f0, f1, x0=-14, x1=14, z0=-50, z1=-25, h0=14, h1=24):
    r = random.Random(seed); out = []
    for i in range(n): out += FIREWORK(r.uniform(x0, x1), r.uniform(z0, z1), r.randint(f0, f1), r.uniform(h0, h1), spd=r.uniform(7, 11), seed=seed + i)
    return out
KEYS = lambda x, y, z: [dict(shape="ball", pos=[x, y, z], size=[0.45, 0.45, 0.1], color="#d8b040"), dict(shape="box", pos=[x + 0.35, y - 0.05, z], size=[0.6, 0.12, 0.1], color="#d8b040"),
                        dict(shape="box", pos=[x + 0.2, y - 0.3, z], size=[0.12, 0.5, 0.1], color="#c8c8d0")]
BALL = lambda x, z, f: [dict(shape="ball", pos=[x, 0.6, z], size=[1.1] * 3, color="#f4f2ee", vel=[9, 3, -22], spin=[400, 0, 0], start=f)]
BOOM = lambda f, g=2: [SND(f, "thud", g), SND(f + 1, "pop_c", g)]
MANUAL_SFX.update({0: [SND(1, "whoosh_quick")] + BOOM(13), 7: [SND(2, "whoosh_quick")], 11: [SND(fd(11, 13) + 4, "thud", -2)], 16: [SND(0, "whoosh_quick")] + BOOM(12, 3),
                   17: [SND(fd(17, 21), "ding")], 22: [SND(0, "whoosh_quick")] + BOOM(12, 3) + BOOM(fd(22, 23) + 10, 3),
                   24: [SND(fd(24, 28), "crowd_cheer")], 31: BOOM(4) + BOOM(10) + BOOM(16) + BOOM(24), 45: [SND(0, "crowd_cheer", -2)] + BOOM(fd(45, 46) + 12, 4)})

SK = "dusk"
# 0 In this town, every time you cheer,  HOOK: brother cheers, a firework bursts right above him
S("hook", at(0), SK, [A("bro", 0, -6, 6, "bigHappy", clips=[("armsUp", -1000)], talk=False)], cam([0, 7.5, -10], [1.5, 4.0, 8], push=0.12, shake=IMPACT(13)),
  vfx=[props(*FIREWORK(-1, -14, 1, h=13, spd=8, col="#ffb02e", rise=12), *FIREWORK(3, -22, 8, h=16, col="#4ac8ff"))], crowds=TOWN(2, walk=0.3))
# 7 a firework shoots up.
S("rule", at(7), SK, [], cam([0, 6, -14], [2, 2.5, 2], push=0.02, rise=6), vfx=[props(*FIREWORK(0, -14, 2, h=14, rise=16, col="#ff4ad2"))], crowds=TOWN(3, walk=0.0, mood="stunned"))
# 11 My brother scored a goal.
S("goal", at(11), SK, [A("bro", -1.0, -6, 30, "bigHappy", clips=[("reachForward", 13)])], med(0, -6, side=2.0, dist=13, ty=3.8, push=0.06), vfx=[props(*BALL(0.4, -5.2, fd(11, 13) + 4))],
  crowds=TOWN(4, walk=0.3))
# 16 Boom!
S("boom1", at(16), SK, [A("bro", 2.2, -6, 160, "bigHappy", clips=[("armsUp", -1000)], talk=False)], cam([0, 11, -30], [-1, 3, 6], push=0.03, shake=IMPACT(12)),
  vfx=[props(*FIREWORK(0, -30, 0, h=17, rise=12, n=40, spd=11, col="#ffe84a"))])
# 17 Mom found her lost keys.
S("keys", at(17), SK, [A("mom", 0, -6, 6, "bigHappy", clips=[("pointUp", 20)])], med(0, -6, side=-1.2, dist=12, ty=4.4, push=0.06), vfx=[props(*KEYS(0.9, 5.2, -5.3))], crowds=TOWN(5, walk=0.3))
# 22 Boom, boom!
S("boom2", at(22), SK, [], cam([0, 14, -34], [3, 5, 4], push=0.03, shake=IMPACT(12)),
  vfx=[props(*FIREWORK(-6, -36, 0, h=17, rise=12, n=34, col="#ff4a4a"), *FIREWORK(6, -38, fd(22, 23), h=19, rise=10, n=34, col="#4aff7a"))], crowds=TOWN(6, walk=0.0, mood="stunned"))
# 24 Then the whole street cheered at once.
S("street", at(24), SK, [], wide(0, -20, side=6, dist=24, h=11, ty=7, push=0.05), vfx=[props(*SHOW(7, 6, fd(24, 28), fd(24, 30), z0=-60, z1=-40))], crowds=TOWN(7, cheer=1.0, walk=0.0, z0=-50, z1=-8))
# 31 The sky lit up like a rainbow.
S("rainbow", at(31), SK, [], cam([0, 16, -40], [2, 3, 2], push=0.02, fov=60, shake=RUMBLE(0, 50)), vfx=[props(*SHOW(8, 14, -12, 30, z0=-60, z1=-30, h0=12, h1=26))])
# 38 Even Grandpa woke up from his nap.
S("nap", at(38), SK, [A("grandpa", 0, -6, 6, "eyesClosedTalk", faces=[(40, "hollowShock")], talk=False)], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), vfx=[props(*SHOW(9, 3, 0, 30, z0=-60, z1=-45))])
# 45 He cheered the loudest.
S("loudest", at(45), SK, [A("grandpa", 0, -6, 6, "scream", clips=[("armsUp", 46)], talk=False)], cam([0, 7, -6], [2, 3.5, 9], push=0.08, rise=2, shake=IMPACT(fd(45, 46) + 12)),
  vfx=[props(*FIREWORK(0, -24, fd(45, 46), h=16, rise=12, n=60, spd=13, col="#ffb02e", size=0.95), *SHOW(10, 4, fd(45, 46) + 6, fd(45, 46) + 20, z0=-50, z1=-35))], crowds=TOWN(8, cheer=1.0, walk=0.0, z0=-70, z1=-24))
# 49 What would make you cheer?
S("you", at(49), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 50)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), vfx=[props(*SHOW(11, 3, 0, 40, z0=-60, z1=-45))], crowds=TOWN(3, walk=0.3))

story = {"audio": "audio/cheer_fireworks.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
