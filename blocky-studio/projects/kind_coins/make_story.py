"""Writes story.json for 'Kind Coins'. usage: python3 projects/kind_coins/make_story.py (from the studio folder)"""
import os, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
def COIN(x, y, z, f, s=0.6, vel=(0, 1.0, 0)):
    """a gold coin standing up, spinning"""
    k = dict(vel=list(vel), start=f, appear=f, spin=[0, 240, 0])
    return [dict(shape="cyl", pos=[x, y, z], size=[0.5 * s, 0.14 * s], color="#f5c542", rotX=90, glow=0.35, **k),
            dict(shape="cyl", pos=[x, y, z], size=[0.34 * s, 0.17 * s], color="#e0a422", rotX=90, glow=0.2, **k)]
def SHOWER(seed, n, f0, f1, x0, x1, y0, y1, z0, z1, s=0.6, vy=(-6, -4)):
    r = random.Random(seed); out = []
    for i in range(n): out += COIN(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(z0, z1), r.randint(f0, f1), s * r.uniform(0.8, 1.2), (r.uniform(-0.3, 0.3), r.uniform(*vy), r.uniform(-0.3, 0.3)))
    return out
CH = lambda f, g=-4: SND(f, "pop_b", g)
MANUAL_SFX.update({0: [CH(fd(0, 11))], 14: [CH(fd(14, 22))], 24: [CH(fd(24, 31) + 5 * i, -6) for i in range(3)],
                   33: [SND(fd(33, 40), "riser", -2)], 41: [SND(0, "whoosh_air", 0)], 48: [SND(0, "pop_c", -2)]})
SK = "street"

# 0 HOOK: Ash says something kind, a coin pops out
S("hook", at(0), SK, [A("ash", 0, -6, 6, "bigHappy", clips=[("handUpQuick", 8)])], cam([0, 5.2, -6], [1.8, 5.2, 5], push=0.1, rise=1),
  vfx=[props(*COIN(0.9, 5.0, -5.2, fd(0, 11), 0.8, (0.4, 1.0, 0.2)))], crowds=TOWN(2, walk=0.2))
# 14 My brother told Mom her hair looked nice. One coin.
S("hair", at(14), SK, [A("bro", -1.6, -6, 35, "neutralTalk"), A("mom", 1.6, -6, -35, "bigHappy", talk=False)], cam([0, 4.6, -6], [1.0, 5.2, 7], push=0.05),
  vfx=[props(*COIN(-0.9, 4.8, -5.2, fd(14, 22), 0.7, (0.2, 1.0, 0.2)))])
# 24 Mom said thank you to the teacher. Three coins.
S("teacher", at(24), SK, [A("mom", -1.6, -6, 35, "neutralTalk"), A("teacher", 1.6, -6, -35, "bigHappy", talk=False)], cam([0, 4.8, -6], [1.0, 5.4, 7], push=0.05),
  vfx=[props(*sum([COIN(-1.0 + 0.6 * i, 5.0 + 0.3 * i, -5.2, fd(24, 31) + 5 * i, 0.7, (0.3 * (i - 1), 1.0, 0.2)) for i in range(3)], []))])
# 33 Then Grandpa said nice things to everyone,
S("everyone", at(33), SK, [A("grandpa", 0, -6, 6, "neutralTalk", clips=[("armsUp", 37)])], cam([0, 5.4, -6], [1.6, 5.6, 6], push=0.06),
  vfx=[props(*SHOWER(1, 10, fd(33, 37), fd(33, 40), -3, 3.5, 6.5, 9, -7, -4, 0.7, vy=(0.6, 1.2)))])
# 41 and coins rained down on the whole street.
S("rain", at(41), SK, [A("grandpa", 0, -6, 6, "laugh", clips=[HELD("armsUp")], talk=False)], wide(0, -6, push=0.03),
  vfx=[props(*SHOWER(2, 90, -10, 40, -14, 14, 14, 20, -30, 2, 0.9))], crowds=TOWN(4, cheer=0.6, walk=0.0))
# 48 Everybody cheered.
S("cheer", at(48), SK, [A("ash", -2.2, -6, 15, "laugh", clips=[("armsUp", 48)], talk=False), A("bro", 2.2, -6, -15, "laugh", clips=[("armsUp", 48)], talk=False)],
  cam([0, 4.6, -6], [1.0, 5.4, 8], push=0.05), vfx=[props(*SHOWER(3, 25, -10, 30, -5, 5, 9, 12, -9, -3, 0.7))], crowds=TOWN(5, cheer=1.0, walk=0.0))
# 50 And Grandpa just smiled.
S("smile", at(50), SK, [A("grandpa", 0, -6, 6, "bigHappy", talk=False)], close(0, -6, side=1.0, push=0.05),
  vfx=[props(*SHOWER(4, 10, -10, 20, -3, 3, 8, 10, -8, -5, 0.6, vy=(-2.5, -1.5)))])
# 54 What kind thing will you say today?
S("you", at(54), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 56)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/kind_coins.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
