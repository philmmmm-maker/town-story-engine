"""Writes story.json for 'Lazy Pillows'. usage: python3 projects/lazy_pillows/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
PC = ["#f4b6c8", "#b6d4f4", "#f8e7a0", "#c8f0c0", "#e0c8f4", "#f8f4ee"]
def PILLOW(x, y, z, f=-10, s=1.0, col=0, yaw=0, tilt=0, mv=None):
    k = dict(appear=f, rotY=yaw, rotZ=tilt, **(mv or {})); c = PC[col % len(PC)]
    return [dict(shape="box", pos=[x, y, z], size=[1.7 * s, 0.55 * s, 1.15 * s], color=c, **k),
            dict(shape="box", pos=[x, y, z], size=[1.5 * s, 0.68 * s, 0.95 * s], color=c, **k)]
def MOUNTAIN(seed, x, z, f0, f1, n=70):
    r = random.Random(seed); out = []
    for i in range(n):
        px, py, pz = r.uniform(-3.2, 3.2), r.uniform(0.3, 5.6), r.uniform(-2.0, 1.8)
        if py > 3.7 and abs(px) < 1.7 and pz > -0.8: continue          # keep the face clear
        out += PILLOW(x + px, py, z + pz, r.randint(f0, f1), r.uniform(0.9, 1.3), r.randrange(6), r.uniform(0, 180), r.uniform(-30, 30))
    return out
def FIGHT(seed, n, f0, f1):
    r = random.Random(seed); out = []
    for i in range(n):
        side = 1 if i % 2 else -1
        out += PILLOW(-side * r.uniform(1, 3), r.uniform(4.5, 7.5), r.uniform(-7, -4), r.randint(f0, f1), r.uniform(0.6, 0.9), r.randrange(6), 0, 0,
                      dict(vel=[side * r.uniform(4, 7), r.uniform(-0.5, 1.5), r.uniform(-1, 1)], start=0, spin=[r.uniform(-200, 200), r.uniform(-200, 200), 0]))
    return out
FLOP = lambda f, g=-4: SND(f, "pop_soft", g)
MANUAL_SFX.update({0: [FLOP(fd(0, 8))], 11: [FLOP(fd(11, 16))], 18: [FLOP(fd(18, 24) + 5 * i, -6) for i in range(3)],
                   26: [SND(fd(26, 31), "riser", -2)], 32: [FLOP(fd(32, 35) + 3 * i, -3 - i) for i in range(6)], 41: [SND(fd(41, 46), "whoosh_air", 0), FLOP(fd(41, 47), -2), FLOP(fd(41, 48), -2)]})
SK = "street"

# 0 HOOK: Ash yawns lazily, a pillow pops out
S("hook", at(0), SK, [A("ash", -0.6, -6, 6, "eyesClosedTalk", clips=[("shrugOut", 6)])], cam([0, 3.8, -6], [1.6, 4.4, 6.5], push=0.1),
  vfx=[props(*PILLOW(2.1, 0.35, -5.0, fd(0, 8), 1.2, 0, 20))], crowds=TOWN(2, walk=0.2))
# 11 My brother skipped his chores. One pillow.
S("chores", at(11), SK, [A("bro", -0.6, -6, 6, "eyesClosedTalk", clips=[("shrugOut", 13)])], cam([0, 3.8, -6], [1.6, 4.2, 5.5], push=0.05),
  vfx=[props(*PILLOW(2.1, 0.35, -5.0, fd(11, 16), 1.2, 1, -15))])
# 18 Mom stayed in bed all morning. Three pillows.
S("bed", at(18), SK, [A("mom", 0, -6, 6, "eyesClosedTalk")], cam([0, 3.8, -6], [1.8, 4.6, 7], push=0.05),
  vfx=[props(*PILLOW(-2.4, 0.35, -5.0, fd(18, 24), 1.2, 2, 30), *PILLOW(2.6, 0.35, -5.0, fd(18, 24) + 5, 1.2, 3, -20), *PILLOW(1.6, 0.35, -4.2, fd(18, 24) + 10, 1.1, 4, 10))])
# 26 Then Grandpa was lazy all weekend,
S("weekend", at(26), SK, [A("grandpa", 0, -6, 6, "eyesClosedTalk")], cam([0, 4.4, -6], [1.6, 5.0, 6], push=0.06),
  vfx=[props(*PILLOW(2.3, 0.35, -5.2, fd(26, 28), 1.2, 5, 20), *PILLOW(-2.4, 0.35, -5.2, fd(26, 30), 1.3, 0, -20))])
# 32 and he got buried in a giant pillow mountain.
S("mountain", at(32), SK, [A("grandpa", 0, -6, 6, "hollowShock", talk=False)], cam([0, 4.4, -6], [1.2, 5.0, 6.0], push=0.04),
  vfx=[props(*MOUNTAIN(1, 0, -6, 0, fd(32, 39)))], crowds=TOWN(4, walk=0.0, mood="stunned"))
# 41 So we had the biggest pillow fight ever.
S("fight", at(41), SK, [A("ash", -2.4, -6, 25, "laugh", clips=[("castForward", 42)], talk=False), A("bro", 2.4, -6, -25, "laugh", clips=[("castForward", 44)], talk=False)],
  cam([0, 4.4, -6], [1.0, 5.4, 9], push=0.05), vfx=[props(*FIGHT(2, 24, 0, fd(41, 49)))], crowds=TOWN(5, cheer=1.0, walk=0.0))
# 49 Are you lazy sometimes?
S("you", at(49), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 50)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/lazy_pillows.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
