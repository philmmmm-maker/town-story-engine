"""Writes story.json for 'Yell Wind'. usage: python3 projects/yell_wind/make_story.py (from the studio folder)"""
import os, math, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

def STREAKS(seed, n, f0=0, z0=-30, z1=0, speed=46):
    r = random.Random(seed)
    return [dict(shape="box", pos=[r.uniform(-30, -14), r.uniform(1, 11), r.uniform(z0, z1)], size=[r.uniform(2.5, 5), 0.08, 0.08], color="#ffffff",
                 vel=[speed * r.uniform(0.8, 1.2), 0, 0], start=f0 + r.randint(0, 30), appear=f0 + r.randint(0, 4)) for _ in range(n)]
def HAT(x, y, z, col, f=None, vx=14, vy=6):
    h = [dict(shape="box", pos=[x, y, z], size=[1.7, 0.12, 1.7], color=col), dict(shape="box", pos=[x, y + 0.5, z], size=[1.1, 0.9, 1.1], color=col)]
    if f is not None:
        for p in h: p.update(vel=[vx, vy, 0], spin=[0, 260, 420], start=f)
    return h
def FLYING_HATS(seed, n, f0=0):
    r = random.Random(seed); out = []
    for _ in range(n): out += HAT(r.uniform(-12, 4), r.uniform(4, 9), r.uniform(-24, -4), r.choice(["#3a3a48", "#8a2a2a", "#2a5a8a", "#c8a040"]), f0 + r.randint(0, 20), r.uniform(10, 18), r.uniform(2, 7))
    return out
def BLOWN_STALL(x, z, col, f, vz=-14, vx=6):
    return [dict(p, vel=[vx, 1.5, vz], spin=[0, 40, 90], start=f) for p in stall(x, z, col)]
FALLEN = lambda x, z, col: [dict(p, rotZ=80, pos=[p["pos"][0], p["pos"][1] * 0.35 + 0.6, p["pos"][2]]) for p in stall(x, z, col)]
CONTROLLER = lambda x, y, z: [dict(shape="box", pos=[x, y, z], size=[1.2, 0.3, 0.6], color="#2a2a33"), dict(shape="ball", pos=[x - 0.3, y + 0.2, z + 0.1], size=[0.18, 0.18, 0.18], color="#e04848")]
fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="whoosh_air", g=0: {"type": t, "at": f, "gain": g}
MANUAL_SFX.update({0: [SND(4, g=3)], 7: [SND(2)], 11: [SND(fd(11, 13), g=3)], 15: [SND(2, "whoosh_quick"), SND(6, "crowd_panic", -3)], 19: [SND(fd(19, 21), g=3)],
                   27: [SND(2), SND(14, "thud"), SND(24, "thud")], 38: [SND(2, "pop_soft")]})

# 0 In this town, every time you yell,  HOOK: brother screams, wind rips across the street
S("hook", at(0), "street", [A("bro", 0, -6, 6, "scream", clips=[("armsUp", -1000)], talk=False)], med(0, -6, side=1.5, dist=12, ty=4.2, push=0.15, shake=RUMBLE(2, 40)), vfx=[props(*STREAKS(1, 40, 0, -14, 0))])
# 7 a big wind blows.
S("rule", at(7), "street", [A("ash", 0, -6, 8, "hollowShock", talk=False)], wide(0, -10, push=0.06, shake=RUMBLE(0, 30)), vfx=[props(*STREAKS(2, 70, 0, -40, 0)), STEAM((0, 0.5, -10), 16, 6, color="#e8dcc8", op=0.5)],
  crowds=TOWN(3, walk=0.0, mood="stunned"))
# 11 Mom yelled, dinner time!
S("mom", at(11), "street", [A("mom", 0, -6, 6, "angryTalk", faces=[(13, "scream")], clips=[("armsUp", 13)])], med(0, -6, side=-1.2, dist=11, ty=4.4, push=0.08, shake=RUMBLE(fd(11, 13), 30)),
  vfx=[props(*STREAKS(3, 30, fd(11, 13), -14, 0))])
# 15 Everyone's hats flew away.
S("hats", at(15), "street", [A("grandpa", -1.4, -6, 20, "hollowShock", talk=False), A("ash", 1.8, -6.4, -15, "hollowShock", talk=False)], med(0, -6, side=1.0, dist=15, ty=5.4, push=0.05),
  vfx=[props(*HAT(-1.4, 6.0, -6, "#3a3a48", 4, 9, 5), *FLYING_HATS(5, 14, 0), *STREAKS(4, 30, 0, -14, 0))])
# 19 My brother yelled because he lost his game.
S("game", at(19), "kitchen", [A("bro", 0, -6, 6, "angryTalk", faces=[(21, "scream")], clips=[HELD("presentPlate")])], med(0, -6, side=1.2, dist=11, ty=4.6, push=0.08, shake=RUMBLE(fd(19, 21), 40)),
  vfx=[props(*CONTROLLER(0.35, 3.35, -4.6))])
# 27 The market stalls blew down the street.
S("stalls", at(27), "street", [], cam([0, 4, -24], [10, 9, 6], push=0.04, shake=RUMBLE(0, 50)),
  vfx=[props(*BLOWN_STALL(-3, -14, "#c8382c", 4), *BLOWN_STALL(4, -20, "#2f8f83", 10), *BLOWN_STALL(-1, -28, "#e8b83a", 16), *STREAKS(6, 70, 0, -40, 0))], crowds=TOWN(5, z0=-90, z1=-40, walk=0.0, mood="stunned"))
# 34 Then Grandma whispered, shh.
S("shh", at(34), "street", [A("grandma", 0, -6, 6, "dotSmile", clips=[("pointUp", 37)])], close(0, -6, side=1.2, push=0.1))
# 38 Everything went quiet.
S("quiet", at(38), "street", [A("bro", -1.2, -6, 15, "blank", talk=False), A("mom", 1.6, -6.6, -15, "blank", talk=False)], cam([0, 3, -12], [6, 7, 10], push=0.05),
  vfx=[props(*FALLEN(-6, -20, "#c8382c"), *HAT(3.4, 0.1, -9, "#3a3a48"), *HAT(-3.6, 0.1, -12, "#8a2a2a"))], crowds=SIDES(5, mood="stunned", walk=0.0))
# 41 What makes you yell?
S("you", at(41), "street", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 42)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), crowds=TOWN(3, walk=0.3))

story = {"audio": "audio/yell_wind.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
