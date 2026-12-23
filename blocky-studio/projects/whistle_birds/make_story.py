"""Writes story.json for 'Whistle Birds'. usage: python3 projects/whistle_birds/make_story.py (from the studio folder)"""
import os, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
COLS = ["#5aa8e6", "#e65a5a", "#f2c84b", "#6cc46c", "#b27ae6"]
def BIRD(x, y, z, f, col, s=0.5, vel=(1.5, 1.5, 0)):
    """a little blocky bird: body, head, beak and two wings, flying together"""
    k = dict(vel=list(vel), start=f, appear=f)
    return [dict(shape="box", pos=[x, y, z], size=[0.9 * s, 0.55 * s, 0.55 * s], color=col, **k), dict(shape="box", pos=[x + 0.5 * s, y + 0.3 * s, z], size=[0.4 * s] * 3, color=col, **k),
            dict(shape="box", pos=[x + 0.78 * s, y + 0.28 * s, z], size=[0.2 * s, 0.12 * s, 0.12 * s], color="#ff9a2a", **k),
            dict(shape="box", pos=[x - 0.05 * s, y + 0.35 * s, z + 0.4 * s], size=[0.55 * s, 0.08 * s, 0.5 * s], color=col, rotX=25, **k), dict(shape="box", pos=[x - 0.05 * s, y + 0.35 * s, z - 0.4 * s], size=[0.55 * s, 0.08 * s, 0.5 * s], color=col, rotX=-25, **k)]
def FLOCK(seed, n, f0, f1, x0, x1, y0, y1, z0, z1, s=0.5, vy=(0.5, 2.0), vx=(1, 3)):
    r = random.Random(seed); out = []
    for i in range(n): out += BIRD(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(z0, z1), r.randint(f0, f1), r.choice(COLS), s * r.uniform(0.8, 1.2), (r.uniform(*vx), r.uniform(*vy), r.uniform(-0.3, 0.3)))
    return out
TW = lambda f, g=-4: SND(f, "pop_b", g)
UP = fd(24, 35)
MANUAL_SFX.update({0: [TW(fd(0, 8)), SND(fd(0, 9), "whoosh_air", -6)], 11: [TW(fd(11, 15))], 18: [TW(fd(18, 22) + 3 * i, -6) for i in range(5)],
                   24: [SND(fd(24, 28), "riser", -2), SND(fd(24, 31), "whoosh_air", 2), SND(UP, "whoosh_air", 0)], 38: [SND(0, "pop_soft", -6)], 46: [TW(fd(46, 48), -4)]})

SK = "street"
# 0 HOOK: Ash whistles, a bird pops out and flies off
S("hook", at(0), SK, [A("ash", 0, -6, 6, "laugh", talk=False)], cam([0, 5.4, -6], [1.6, 4.8, 10], push=0.1, rise=1.5),
  vfx=[props(*BIRD(0.9, 5.0, -5.4, fd(0, 8), "#5aa8e6", 1.0, (2.2, 1.6, 0)))], crowds=TOWN(2, walk=0.2))
# 11 My brother whistled once. One little bird.
S("one", at(11), SK, [A("bro", 0, -6, 6, "bigHappy", talk=False)], cam([0, 5.0, -6], [1.0, 4.8, 8], push=0.05), vfx=[props(*BIRD(0.9, 4.9, -5.4, fd(11, 15), "#f2c84b", 0.6, (1.6, 1.0, 0)))])
# 18 Mom whistled a song. Five birds.
S("five", at(18), SK, [A("mom", 0, -6, 6, "laugh", talk=False)], cam([0, 5.4, -6], [1.0, 5.2, 10], push=0.05),
  vfx=[props(*sum([BIRD(0.9, 5.0, -5.4, fd(18, 21) + 4 * i, COLS[i], 0.9, (1.4 + 0.3 * i, 0.7 + 0.25 * i, 0.1 * (i - 2))) for i in range(5)], []))])
# 24 Then Grandpa whistled so loud, a thousand birds came out and carried him away.
S("loud", at(24), SK, [A("grandpa", 0, -6, 10, "hollowShock", faces=[(30, "bigHappy")], clips=[("armsUp", 34)], talk=False, lift=[0, 1.8, UP])],
  cam([0, 6.5, -6], [1.0, 6.5, 11], push=0.02, rise=3, shake=RUMBLE(fd(24, 28), fd(24, 34))),
  vfx=[props(*FLOCK(1, 40, fd(24, 28), fd(24, 33), -4, 4, 3, 9, -9, -4, 0.9, vy=(0.4, 2.4), vx=(-2, 2)), *FLOCK(2, 12, UP - 6, UP, -1.6, 1.6, 7.5, 8.5, -6.8, -5.2, 0.8, vy=(1.8, 1.8), vx=(0, 0)))])
# 38 Now he waves at us from the sky.
S("sky", at(38), SK, [A("grandpa", 0, -6, 0, "bigHappy", clips=[("handUpQuick", 40)], talk=False, lift=[11, 0.2, 0])],
  cam([0, 16, -6], [1.5, 9, 13], push=0.02, fov=55), vfx=[props(*FLOCK(3, 14, -10, -10, -1.6, 1.6, 14.6, 15.6, -6.8, -5.2, 0.8, vy=(0.2, 0.2), vx=(0, 0)), *FLOCK(4, 10, -30, 20, -14, 14, 12, 24, -20, -10, 0.9))])
# 46 Can you whistle?
S("you", at(46), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 47)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05),
  vfx=[props(*FLOCK(5, 6, -30, 0, -6, 6, 9, 13, -16, -10, 0.9))], crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/whistle_birds.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
