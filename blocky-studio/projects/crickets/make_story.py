"""Writes story.json for 'Joke Crickets'. usage: python3 projects/crickets/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

GR = ["#4a9a3a", "#5aaa42", "#3e8a34"]
def CRICKET(x, z, s=1.3, appear=None, yaw=0, col=0, vel=None, start=0):
    """a green cricket facing yaw degrees (0 = toward the camera)"""
    k = {} if appear is None else dict(appear=appear)
    if vel: k.update(vel=vel, start=start)
    c, sn, cs = GR[col % 3], math.sin(math.radians(yaw)), math.cos(math.radians(yaw))
    P = lambda dx, y, dz: [x + (dx * cs + dz * sn) * s, y * s, z + (-dx * sn + dz * cs) * s]
    return [dict(shape="box", pos=P(0, 0.28, 0), size=[0.34 * s, 0.3 * s, 0.9 * s], rotY=yaw, color=c, **k),
            dict(shape="ball", pos=P(0, 0.36, 0.5), size=[0.34 * s, 0.34 * s, 0.34 * s], color=c, **k),
            dict(shape="ball", pos=P(-0.1, 0.44, 0.62), size=[0.09 * s, 0.09 * s, 0.09 * s], color="#101010", **k),
            dict(shape="ball", pos=P(0.1, 0.44, 0.62), size=[0.09 * s, 0.09 * s, 0.09 * s], color="#101010", **k),
            dict(shape="box", pos=P(-0.24, 0.36, -0.15), size=[0.08 * s, 0.08 * s, 0.75 * s], rotX=-35, rotY=yaw, color="#2e6a26", **k),
            dict(shape="box", pos=P(0.24, 0.36, -0.15), size=[0.08 * s, 0.08 * s, 0.75 * s], rotX=-35, rotY=yaw, color="#2e6a26", **k),
            dict(shape="box", pos=P(-0.1, 0.62, 0.85), size=[0.03 * s, 0.03 * s, 0.7 * s], rotX=-30, rotY=yaw - 15, color="#2e6a26", **k),
            dict(shape="box", pos=P(0.1, 0.62, 0.85), size=[0.03 * s, 0.03 * s, 0.7 * s], rotX=-30, rotY=yaw + 15, color="#2e6a26", **k)]
def SWARM(x, z, n, seed=1, appear=None, stagger=3, r0=1.6, r1=3.6, flee=None, s=1.8):
    """n crickets in a ring around (x, z); flee = frame they run outward"""
    r = random.Random(seed); it = []
    for i in range(n):
        a = r.uniform(-math.pi * 0.95, math.pi * 0.95); d = r.uniform(r0, r1)
        cx, cz = x + d * math.sin(a), z + d * math.cos(a) * 0.6
        yaw = math.degrees(math.atan2(x - cx, z - cz)) + r.uniform(-30, 30)   # face the person
        v = None if flee is None else [math.sin(a) * 9, 0, math.cos(a) * 5]
        it += CRICKET(cx, cz, s * r.uniform(0.85, 1.15), None if appear is None else appear + i * stagger, yaw, i, v, flee or 0)
    return it
CHIRP = lambda f0, n, step, g=0: [{"type": "cricket", "at": (f0 + i * step) / 30, "gain": g} for i in range(n)]
X, Z = 0.0, -6.0
CHEESE = [dict(shape="cyl", pos=[2.6, 0.9, -5.2], size=[0.75, 1.8, 0.65], color="#6a4a30"), dict(shape="box", pos=[2.6, 2.05, -5.2], size=[1.0, 0.5, 0.7], rotY=20, color="#f2c84a")]
CHAIR = [dict(shape="box", pos=[2.8, 1.4, -5.4], size=[1.6, 0.2, 1.6], color="#8a5a32"), dict(shape="box", pos=[2.8, 2.5, -6.1], size=[1.6, 2.0, 0.2], color="#8a5a32")] + \
        [dict(shape="box", pos=[2.8 + dx, 0.65, -5.4 + dz], size=[0.2, 1.3, 0.2], color="#6a4424") for dx in (-0.7, 0.7) for dz in (-0.7, 0.7)]
MANUAL_SFX.update({0: CHIRP(20, 4, 9), 11: CHIRP(2, 3, 6), 21: CHIRP(2, 3, 5), 29: CHIRP(2, 6, 4, 2), 31: CHIRP(10, 2, 20, -6),
                   36: [{"type": "crowd_cheer", "at": 0.0, "dur": "shot", "gain": -6}, {"type": "whoosh_quick", "at": 1.3}], 44: CHIRP(20, 1, 1)})

# 0 In this town, when you tell a joke that isn't funny,   HOOK: a silent crowd, and crickets popping up around his feet
S("hook", at(0), "street", [A("bro", X, Z, 10, "bigHappy", clips=[("handUpQuick", 3)])], med(X, Z + 1, side=2, dist=13, ty=3.4, push=0.14),
  vfx=[props(*SWARM(X, Z, 6, seed=2, appear=16, stagger=5))], crowds=TOWN(2, walk=0.0, mood="stunned"))
# 11 crickets show up.
S("rule", at(11), "street", [A("ash", X, Z, 8, "deadpan", talk=False)], cam([X, 1.0, Z + 1.5], [X + 1.5, 2.2, Z + 8], push=0.05), vfx=[props(*SWARM(X, Z, 3, seed=3, appear=2, stagger=6, r0=1.4, r1=2.2))])
# 14 My brother told a joke about cheese.
S("cheese", at(14), "plaza", [A("bro", X, -4, 15, "laugh", clips=[("presentPlate", 15)])], med(1.0, -4.5, side=1.5, dist=12.5, ty=4.0, push=0.06), vfx=[props(*CHEESE)])
# 21 Three crickets.
S("three", at(21), "plaza", [A("bro", X, -4, 10, "blank", talk=False)], med(X, -3.5, side=1.5, dist=12, ty=3.0, push=0.05), vfx=[props(*CHEESE, *SWARM(X, -4, 3, seed=4, appear=2, stagger=5, r0=1.5, r1=2.4))])
# 23 He told one about a chair.
S("chair", at(23), "plaza", [A("bro", X, -4, 15, "bigHappy", clips=[("pointUp", 25)])], med(1.0, -4.5, side=-1.5, dist=12.5, ty=4.0, push=0.06), vfx=[props(*CHAIR)])
# 29 Ten crickets.
S("ten", at(29), "plaza", [A("bro", X, -4, 10, "nervous", talk=False)], med(X, -3.5, side=1.5, dist=13, ty=3.2, push=0.05, shake=IMPACT(10)),
  vfx=[props(*CHAIR, *SWARM(X, -4, 10, seed=5, appear=2, stagger=2, r0=1.5, r1=3.4))], crowds=SIDES(3, walk=0.0, mood="stunned"))
# 31 Then Grandpa told a joke.
S("grandpa", at(31), "street", [A("grandpa", X, Z, 10, "bigHappy", clips=[("handUpQuick", 33)])], med(X, Z + 1, side=1.5, dist=12.5, ty=3.8, push=0.06),
  vfx=[props(*SWARM(X, Z, 8, seed=6))], crowds=TOWN(4, walk=0.0, mood="stunned"))
# 36 Everyone laughed so hard, the crickets ran away.
S("laugh", at(36), "street", [A("grandpa", X, Z, 10, "laugh", clips=[("cheerLoop", 36)]), A("bro", -3.2, Z + 0.5, 20, "laugh", clips=[("cheerLoop", 37)], talk=False)],
  med(-1.0, Z + 1, side=1.5, dist=14, ty=3.4, push=0.06), vfx=[props(*SWARM(X, Z, 8, seed=6, flee=39))], crowds=TOWN(4, walk=0.0, mood="cheer"))
# 44 Tell me your best joke!
S("you", at(44), "street", [A("ash", X, Z, 6, "smug", clips=[("handUpQuick", 45)])], med(X, Z + 1, side=1.2, dist=12, ty=4.0, push=0.05), vfx=[props(*CRICKET(1.6, Z + 1.0, 1.9, 20, -30))], crowds=TOWN(3, walk=0.3))

story = {"audio": "audio/crickets.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
