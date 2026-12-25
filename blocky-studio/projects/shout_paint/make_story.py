"""Writes story.json for 'Shout Paint'. usage: python3 projects/shout_paint/make_story.py (from the studio folder)"""
import os, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
PC = ["#e8403a", "#f59a2a", "#f5d63a", "#4cc45a", "#3a8ae8", "#9a5ae0", "#f06ab0"]
def BLOB(x, y, z, f, s=0.6, vel=(2.5, 0.6, 0.6), col=0):
    k = dict(vel=list(vel), start=f, appear=f, spin=[90, 140, 60]); c = PC[col % len(PC)]
    return [dict(shape="ball", pos=[x, y, z], size=[0.8 * s] * 3, color=c, **k), dict(shape="ball", pos=[x - 0.35 * s, y + 0.2 * s, z], size=[0.45 * s] * 3, color=c, **k),
            dict(shape="ball", pos=[x + 0.3 * s, y - 0.25 * s, z + 0.2 * s], size=[0.35 * s] * 3, color=c, **k)]
def SPLATS(seed, n, f0, f1, x0, x1, z0, z1, s=1.0):
    r = random.Random(seed)
    return [dict(shape="cyl", pos=[r.uniform(x0, x1), 0.03 + 0.002 * i, r.uniform(z0, z1)], size=[r.uniform(0.6, 1.6) * s, 0.04], color=PC[r.randrange(7)], appear=r.randint(f0, f1)) for i in range(n)]
def SPRAY(seed, n, f0, f1, x0, x1, y0, y1, z0, z1, s=0.6, vx=(-3, 3), vy=(1, 4), vz=(-1, 3)):
    r = random.Random(seed); out = []
    for i in range(n): out += BLOB(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(z0, z1), r.randint(f0, f1), s * r.uniform(0.8, 1.2), (r.uniform(*vx), r.uniform(*vy), r.uniform(*vz)), r.randrange(7))
    return out
PAD = lambda x, y, z: [dict(shape="box", pos=[x, y, z], size=[1.3, 0.3, 0.7], color="#2a2a33"), dict(shape="cyl", pos=[x - 0.35, y + 0.17, z], size=[0.12, 0.08], color="#e8403a"), dict(shape="cyl", pos=[x + 0.35, y + 0.17, z], size=[0.12, 0.08], color="#3a8ae8")]
SP = lambda f, g=-4: SND(f, "pop_c", g)
MANUAL_SFX.update({0: [SP(fd(0, 8))], 13: [SP(fd(13, 15))], 22: [SP(fd(22, 23) + 4 * i, -6) for i in range(3)],
                   30: [SND(fd(30, 32), "riser", -2)], 35: [SND(0, "whoosh_air", 0), SP(4, 0), SP(10, -2)], 42: [SND(fd(42, 45), "pop_b", -4)]})
SK = "street"

# 0 HOOK: Ash shouts, a paint splash flies out
S("hook", at(0), SK, [A("ash", 0, -6, 6, "angryTalk", clips=[("armsUp", 5)])], cam([0, 5.2, -6], [1.8, 5.2, 5], push=0.1, rise=1),
  vfx=[props(*BLOB(0.6, 4.8, -5.2, fd(0, 6), 0.7, (2.2, 0.8, 0.8), 0))], crowds=TOWN(2, walk=0.2))
# 13 My brother shouted at his video game. One splash.
S("game", at(13), SK, [A("bro", 0, -6, 6, "angryTalk", clips=[HELD("presentPlate")])], cam([0, 4.6, -6], [1.6, 5.0, 3], push=0.05),
  vfx=[props(*PAD(0.4, 3.0, -4.6), *BLOB(0.6, 4.7, -5.2, fd(13, 15), 0.6, (2.2, 0.8, 0.6), 4))])
# 22 Mom shouted that dinner was ready. Three splashes.
S("dinner", at(22), SK, [A("mom", 0, -6, 6, "angryTalk", clips=[("handUpQuick", 24)])], cam([0, 5.0, -6], [1.8, 5.4, 5], push=0.05),
  vfx=[props(*sum([BLOB(0.6, 4.9, -5.2, fd(22, 23) + 4 * i, 0.6, (1.8 + 0.5 * i, 0.5 + 0.5 * i, 0.4 * i), 1 + 2 * i) for i in range(3)], []))])
# 30 Then Grandpa shouted so loud,
S("loud", at(30), SK, [A("grandpa", 0, -6, 6, "scream", clips=[("armsUp", 32)])], cam([0, 5.4, -6], [1.6, 5.6, 6], push=0.06, shake=IMPACT(fd(30, 32))),
  vfx=[props(*SPRAY(1, 24, fd(30, 32), fd(30, 34), 1.2, 3.0, 4.2, 5.6, -6, -4.5, 0.6, vx=(2, 5), vy=(0, 2.5), vz=(-0.5, 1.5)))])
# 35 the whole street turned into a rainbow.
S("rainbow", at(35), SK, [A("grandpa", 0, -6, 6, "laugh", clips=[HELD("armsUp")], talk=False)], wide(0, -6, push=0.03),
  vfx=[props(*SPRAY(2, 90, 0, 30, -14, 14, 12, 18, -34, 0, 1.2, vx=(-1, 1), vy=(-7, -4), vz=(-1, 1)), *SPLATS(3, 160, 6, 46, -16, 16, -36, 4, 1.6))], crowds=TOWN(4, cheer=0.5, walk=0.0))
# 42 Now everybody wants to shout.
S("everybody", at(42), SK, [A("ash", -2.2, -6, 15, "laugh", clips=[("armsUp", 43)], talk=False), A("bro", 2.2, -6, -15, "angryTalk", clips=[("armsUp", 44)], talk=False)],
  cam([0, 4.6, -6], [1.0, 5.4, 8], push=0.05), vfx=[props(*SPLATS(4, 70, -10, -10, -9, 9, -14, 0, 1.3), *SPRAY(5, 16, 2, 30, -4, 4, 7.0, 8.0, -9, -8, 0.6, vx=(-4, 4), vy=(1, 3), vz=(-1, 0)))], crowds=TOWN(5, cheer=1.0, walk=0.0))
# 47 What do you shout about?
S("you", at(47), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 49)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05),
  vfx=[props(*SPLATS(6, 50, -10, -10, -8, 8, -14, 0, 1.3))], crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/shout_paint.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
