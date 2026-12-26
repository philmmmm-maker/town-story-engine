"""Writes story.json for 'Nosy Owls'. usage: python3 projects/nosy_owls/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
HEAD = 5.05                                                       # top of a head
OC = ["#8a5a32", "#a8743f", "#6e4a2c", "#c49a6a", "#9a8a7a"]
def OWL(x, y, z, f, s=1.0, col=0, drop=4.0):
    """a chunky owl facing the camera, sitting with its feet at height y; drops in from `drop` above"""
    c = OC[col % len(OC)]
    def it(dx, dy, dz, d):
        d = dict(d, pos=[x + dx * s, y + dy * s + drop, z + dz * s], appear=f)
        if drop: d.update(vel=[0, -16, 0], start=f, floor=y + dy * s)
        return d
    return [it(0, 0.5, 0, dict(shape="box", size=[1.0 * s, 1.0 * s, 0.8 * s], color=c)),
            it(0, 0.42, 0.36, dict(shape="box", size=[0.6 * s, 0.6 * s, 0.12 * s], color="#efe2c8")),
            it(-0.24, 0.72, 0.42, dict(shape="ball", size=[0.34 * s] * 3, color="#ffffff")), it(0.24, 0.72, 0.42, dict(shape="ball", size=[0.34 * s] * 3, color="#ffffff")),
            it(-0.24, 0.72, 0.56, dict(shape="ball", size=[0.16 * s] * 3, color="#1a1a1a")), it(0.24, 0.72, 0.56, dict(shape="ball", size=[0.16 * s] * 3, color="#1a1a1a")),
            it(0, 0.56, 0.48, dict(shape="box", size=[0.14 * s, 0.16 * s, 0.14 * s], color="#f0a020")),
            it(-0.38, 1.06, 0, dict(shape="box", size=[0.18 * s, 0.2 * s, 0.2 * s], color=c)), it(0.38, 1.06, 0, dict(shape="box", size=[0.18 * s, 0.2 * s, 0.2 * s], color=c))]
def TOWER(x, z, f, n, step=5, s=1.0):
    out = []
    for i in range(n): out += OWL(x, HEAD + 1.06 * s * i, z, f + step * i, s, i)
    return out
def FLOCK(seed, f0, f1, n=70):
    r = random.Random(seed); out = TOWER(0, -6, f0, 3, 4)
    for i in range(n):
        x, z = r.uniform(-7, 7), r.uniform(-11, -4.5)
        if abs(x) < 1.4: continue
        y = r.choice([0, 0, 0, r.uniform(0.5, 4)])
        out += OWL(x, y, z, r.randint(f0, f1), r.uniform(0.9, 1.2), r.randrange(5), r.uniform(6, 12))
    return out
HOOT = lambda f, g=-4: SND(f, "pop_c", g)
MANUAL_SFX.update({0: [HOOT(fd(0, 9))], 13: [HOOT(fd(13, 18))], 20: [HOOT(fd(20, 25)), HOOT(fd(20, 25) + 6, -6)],
                   27: [SND(fd(27, 36), "riser", -2)], 37: [SND(fd(37, 40), "whoosh_air", 0)] + [HOOT(fd(37, 40) + 4 * i, -6 - i) for i in range(5)], 44: [SND(fd(44, 49), "whoosh_air", -4)]})
SK = "street"
DIARY = [dict(shape="box", pos=[1.3, 3.0, -4.6], size=[0.9, 1.1, 0.15], color="#e05a8a", rotX=-15)]
GIFT = [dict(shape="box", pos=[2.4, 0.6, -4.8], size=[1.2, 1.2, 1.2], color="#3a8ae8"), dict(shape="box", pos=[2.4, 0.6, -4.8], size=[0.25, 1.24, 1.24], color="#f5d63a"),
        dict(shape="box", pos=[-2.4, 0.5, -4.8], size=[1.0, 1.0, 1.0], color="#e8403a"), dict(shape="box", pos=[-2.4, 0.5, -4.8], size=[1.04, 1.04, 0.22], color="#f4f4ee")]
PHONE = [dict(shape="box", pos=[1.1, 4.4, -5.2], size=[0.3, 0.6, 0.12], color="#222a33")]

# 0 HOOK: an owl lands on Ash's head
S("hook", at(0), SK, [A("ash", 0, -6, 6, "smug")], cam([0, 5.0, -6], [1.4, 5.0, 6.5], push=0.1),
  vfx=[props(*TOWER(0, -6, fd(0, 9), 1))], crowds=TOWN(2, walk=0.2))
# 13 My brother read my diary. One owl.
S("diary", at(13), SK, [A("bro", 0, -6, 6, "smug", clips=[HELD("presentPlate")])], cam([0, 5.0, -6], [1.4, 5.0, 6.5], push=0.05),
  vfx=[props(*DIARY, *TOWER(0, -6, fd(13, 18), 1))])
# 20 Mom peeked at her presents. Two owls.
S("gifts", at(20), SK, [A("mom", 0, -6, 6, "smug")], cam([0, 5.4, -6], [1.4, 5.4, 7.5], push=0.05),
  vfx=[props(*GIFT, *TOWER(0, -6, fd(20, 25), 2, 6))])
# 27 Then Grandma listened to every phone call on the street,
S("calls", at(27), SK, [A("grandma", 0, -6, 6, "smug", clips=[HELD("presentPlate")])], cam([0, 4.6, -6], [1.6, 5.0, 6.5], push=0.06), vfx=[props(*PHONE)], crowds=TOWN(3, walk=0.3))
# 37 and a hundred owls landed on her.
S("flock", at(37), SK, [A("grandma", 0, -6, 6, "hollowShock", talk=False)], cam([0, 5.6, -7], [1.6, 6.4, 9.5], push=0.04),
  vfx=[props(*FLOCK(1, 0, fd(37, 43)))])
# 44 So now she keeps her eyes on her own business.
S("own", at(44), SK, [A("grandma", 0, -6, 6, "dotSmile", clips=[("shrugOut", 46)])], cam([0, 4.6, -6], [1.6, 5.0, 7.0], push=0.05), crowds=TOWN(4, walk=0.4))
# 54 Are you a little bit nosy?
S("you", at(54), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 55)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05),
  vfx=[props(*OWL(0, HEAD, -6, -10, 1.0, 3, 0))], crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/nosy_owls.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
