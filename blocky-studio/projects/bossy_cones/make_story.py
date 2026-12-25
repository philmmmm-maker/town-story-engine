"""Writes story.json for 'Bossy Cones'. usage: python3 projects/bossy_cones/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
def CONE(x, z, f, s=1.0):
    """a traffic cone on the ground: square base, orange tapered body, white band"""
    k = dict(appear=f)
    return [dict(shape="box", pos=[x, 0.08 * s, z], size=[1.2 * s, 0.16 * s, 1.2 * s], color="#e05a1a", **k),
            dict(shape="cyl", pos=[x, 0.95 * s, z], size=[0.12 * s, 1.7 * s, 0.5 * s], color="#f26a1e", **k),
            dict(shape="cyl", pos=[x, 1.05 * s, z], size=[0.27 * s, 0.32 * s, 0.33 * s], color="#f4f4f0", **k)]
def FIELD(seed, n, f0, f1, cx, cz, r0, r1, s=(1.0, 2.0)):
    r = random.Random(seed); out = []
    for i in range(n):
        a, d = r.uniform(3.0, 6.42), r.uniform(r0, r1)
        out += CONE(cx + d * math.cos(a), cz + d * math.sin(a), r.randint(f0, f1), r.uniform(*s))
    return out
TK = lambda f, g=-4: SND(f, "pop_b", g)
MANUAL_SFX.update({0: [TK(fd(0, 11))], 14: [TK(fd(14, 24))], 26: [TK(fd(26, 32) + 5 * i, -6) for i in range(3)],
                   34: [SND(fd(34, 37), "riser", -2)], 38: [TK(fd(38, 42) + 3 * i, -4 - i) for i in range(6)], 46: [SND(fd(46, 51), "whoosh_air", -2), SND(fd(46, 52), "pop_c", -2)]})
SK = "street"

# 0 HOOK: Ash bosses, a cone pops up
S("hook", at(0), SK, [A("ash", -0.8, -6, 6, "angryTalk", clips=[("pointUp", 6)])], cam([0, 4.4, -6], [1.8, 4.8, 6], push=0.1),
  vfx=[props(*CONE(1.7, -4.4, fd(0, 11), 1.2))], crowds=TOWN(2, walk=0.2))
# 14 My brother told me to get out of his room. One cone.
S("room", at(14), SK, [A("bro", -0.6, -6, 6, "angryTalk", clips=[("reachForward", 17)])], cam([0, 4.2, -6], [1.6, 4.6, 5], push=0.05),
  vfx=[props(*CONE(1.8, -4.2, fd(14, 24), 1.2))])
# 26 Mom told everyone to clean up. Three cones.
S("clean", at(26), SK, [A("mom", 0, -6, 6, "angryTalk", clips=[("pointUp", 28)])], cam([0, 4.2, -6], [1.8, 4.8, 7], push=0.05),
  vfx=[props(*CONE(-2.2, -3.6, fd(26, 32), 1.1), *CONE(2.4, -3.4, fd(26, 32) + 5, 1.2), *CONE(0.7, -2.6, fd(26, 32) + 10, 1.0))])
# 34 Then Grandpa bossed everybody,
S("bossed", at(34), SK, [A("grandpa", 0, -6, 6, "angryTalk", clips=[("pointUp", 36)])], cam([0, 5.0, -6], [1.6, 5.4, 6], push=0.06),
  vfx=[props(*CONE(2.0, -4.6, fd(34, 36), 1.2), *CONE(-2.2, -4.2, fd(34, 37), 1.3))])
# 38 and the whole street filled up with cones.
S("filled", at(38), SK, [A("grandpa", 0, -6, 6, "angryTalk", talk=False)], cam([0, 4.0, -8], [2, 9, 10], push=0.03),
  vfx=[props(*FIELD(1, 70, 0, fd(38, 44), 0, -6, 2.0, 16.0, (1.2, 2.4)))], crowds=TOWN(4, walk=0.0, mood="stunned"))
# 46 So he said please instead. Every cone disappeared.
S("please", at(46), SK, [A("grandpa", 0, -6, 6, "bigHappy", faces=[(52, "laugh")], clips=[("armsUp", 52)])], cam([0, 4.2, -6], [1.6, 5.0, 9], push=0.05),
  vfx=[props(*[dict(it, appear=0, vel=[0, -12, 0], start=fd(46, 51), floor=-3) for it in FIELD(2, 22, 0, 0, 0, -6, 3.0, 10.0, (1.2, 2.2))])], crowds=TOWN(5, cheer=0.6, walk=0.0))
# 54 Who bosses you around?
S("you", at(54), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 55)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/bossy_cones.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
