"""Writes story.json for 'Hug Hearts'. usage: python3 projects/hug_hearts/make_story.py (from the studio folder)"""
import os, math, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
PINKS = ["#ff4a8a", "#ff7ab0", "#ff2e63", "#ffa8c8", "#e0408a"]
def HEART(x, y, z, f, col="#ff4a8a", s=1.0, vy=2.0, vx=0.0):
    """a heart: two round bumps on top of a turned square, floating up together"""
    k = dict(color=col, glow=0.6, vel=[vx, vy, 0], start=f, appear=f)
    return [dict(shape="ball", pos=[x - 0.27 * s, y + 0.16 * s, z], size=[0.62 * s, 0.62 * s, 0.34 * s], **k),
            dict(shape="ball", pos=[x + 0.27 * s, y + 0.16 * s, z], size=[0.62 * s, 0.62 * s, 0.34 * s], **k),
            dict(shape="box", pos=[x, y - 0.12 * s, z], size=[0.62 * s, 0.62 * s, 0.32 * s], rotZ=45, **k)]
def SWARM(seed, n, f0, f1, x0, x1, y0, y1, z0, z1, s=1.0):
    r = random.Random(seed); out = []
    for i in range(n): out += HEART(r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(z0, z1), r.randint(f0, f1), r.choice(PINKS), s * r.uniform(0.7, 1.3), r.uniform(1.0, 2.5), r.uniform(-0.4, 0.4))
    return out
TEDDY = lambda x, y, z: [dict(shape="ball", pos=[x, y, z], size=[1.0, 1.1, 0.8], color="#a0683a"), dict(shape="ball", pos=[x, y + 0.85, z], size=[0.75, 0.7, 0.65], color="#a0683a"),
                         dict(shape="ball", pos=[x - 0.3, y + 1.15, z], size=[0.28] * 3, color="#7a4a26"), dict(shape="ball", pos=[x + 0.3, y + 1.15, z], size=[0.28] * 3, color="#7a4a26"),
                         dict(shape="ball", pos=[x, y + 0.78, z + 0.3], size=[0.28, 0.2, 0.15], color="#e8c8a0")]
HUG = lambda: [HELD("reachForward")]
POP = lambda f, g=-2: [SND(f, "pop_b", g)]
MANUAL_SFX.update({0: POP(8, 0) + POP(16), 11: POP(fd(11, 13) + 8), 16: POP(2) + POP(8), 19: POP(fd(19, 21) + 10, -6), 25: [SND(4, "pop_soft", -4)],
                   28: [SND(fd(28, 30), "whoosh_air")] + [SND(fd(28, 30) + 6 + 4 * i, "pop_b", -4) for i in range(6)], 36: [SND(0, "riser", -4), SND(fd(36, 41), "crowd_cheer", -6)],
                   43: POP(fd(43, 48) + 2)})

SK = "street"
# 0 In this town, every hug makes hearts float into the sky.  HOOK: Ash and brother hug, hearts burst up
S("hook", at(0), SK, [A("ash", -0.85, -6, 60, "bigHappy", clips=HUG(), talk=False), A("bro", 0.85, -6, -60, "bigHappy", clips=HUG(), talk=False)], cam([0, 6.0, -6], [1.0, 4.2, 9.5], push=0.1, rise=3),
  vfx=[props(*HEART(0, 5.8, -5.5, 6, "#ff4a8a", 1.3, 2.6), *HEART(-0.6, 5.8, -5.8, 14, "#ff7ab0", 1.0, 2.4, -0.5), *HEART(0.6, 5.8, -5.8, 22, "#ff2e63", 1.0, 2.4, 0.5), *HEART(0, 5.8, -5.8, 34, "#ffa8c8", 1.1, 2.2))],
  crowds=TOWN(2, walk=0.3))
# 11 Mom hugged me before school.
S("mom", at(11), SK, [A("mom", -0.9, -6, 60, "dotSmile", clips=HUG(), talk=False), A("ash", 0.8, -6, -60, "bigHappy", clips=HUG(), talk=False)], med(0, -6, side=1.0, dist=12, ty=4.4, push=0.06),
  vfx=[props(*HEART(0, 6.0, -5.6, fd(11, 13) + 8, "#ff4a8a", 1.0, 1.6))], crowds=TOWN(3, walk=0.3))
# 16 Two little hearts!
S("two", at(16), SK, [A("mom", -0.9, -6, 60, "laugh", clips=HUG(), talk=False), A("ash", 0.8, -6, -60, "laugh", clips=HUG(), talk=False)], cam([0, 5.6, -6], [0.8, 5.0, 10.5], push=0.04, rise=2),
  vfx=[props(*HEART(-0.5, 6.4, -5.6, 2, "#ff4a8a", 0.8, 1.8, -0.4), *HEART(0.5, 6.4, -5.6, 8, "#ff7ab0", 0.8, 1.8, 0.4))])
# 19 My brother hugged his teddy bear.
S("teddy", at(19), SK, [A("bro", 0, -6, 6, "eyesClosedTalk", clips=[HELD("presentPlate")], talk=False)], med(0, -6, side=1.2, dist=11, ty=4.2, push=0.06),
  vfx=[props(*TEDDY(0, 2.5, -4.9), *HEART(0.2, 6.0, -5.2, fd(19, 21) + 10, "#ffa8c8", 0.5, 1.4))], crowds=TOWN(4, walk=0.3))
# 25 One tiny heart.
S("tiny", at(25), SK, [A("bro", 0, -6, 6, "dotSmile", clips=[HELD("presentPlate")], talk=False)], cam([0, 5.0, -6], [0.6, 4.6, 8.5], push=0.03, rise=2),
  vfx=[props(*TEDDY(0, 2.5, -4.9), *HEART(0.3, 6.2, -5.2, 0, "#ffa8c8", 0.45, 1.0))])
# 28 Then Grandma hugged the whole family at once.
FAM = [A("mom", -2.6, -6.4, 35, "bigHappy", clips=HUG(), talk=False), A("ash", -1.0, -5.4, 20, "bigHappy", clips=HUG(), talk=False), A("grandma", 0.2, -6.2, 0, "laugh", clips=[("armsUp", 30)], talk=False),
       A("bro", 1.4, -5.4, -20, "bigHappy", clips=HUG(), talk=False), A("grandpa", 2.8, -6.4, -35, "dotSmile", clips=HUG(), talk=False)]
S("family", at(28), SK, FAM, cam([0, 6.0, -6], [1.5, 5.5, 13], push=0.06), vfx=[props(*SWARM(5, 10, fd(28, 30) + 6, fd(28, 30) + 36, -3, 3, 5.8, 6.4, -6.2, -5.4))], crowds=TOWN(5, walk=0.0, mood="stunned", z0=-40, z1=-16))
# 36 So many hearts, the sky turned pink!
S("pink", at(36), "dusk", [], cam([0, 12, -30], [2, 3, 6], push=0.02, fov=60, rise=4), vfx=[props(*SWARM(6, 40, -30, 30, -16, 16, 3, 16, -40, -18, s=1.5))], crowds=TOWN(6, cheer=1.0, walk=0.0, z0=-40, z1=-10))
# 43 Who do you want to hug today?
S("you", at(43), "dusk", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 45)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05),
  vfx=[props(*SWARM(7, 8, -30, 20, -8, 8, 8, 14, -30, -20), *HEART(1.4, 5.6, -5.6, fd(43, 48) + 2, "#ff4a8a", 0.9, 1.6))], crowds=TOWN(3, walk=0.3))

story = {"audio": "audio/hug_hearts.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
