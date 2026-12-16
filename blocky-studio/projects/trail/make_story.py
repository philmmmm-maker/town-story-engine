"""Writes story.json for 'Fire Trail'. usage: python3 projects/trail/make_story.py (from the studio folder)"""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

def TRAIL(x0, z0, x1, z1, n=8, size=1.1, burn=True):
    """a line of small fires on the ground (and a black scorch stripe under them)"""
    pts = [(x0 + (x1 - x0) * k / (n - 1), 0.3, z0 + (z1 - z0) * k / (n - 1)) for k in range(n)]
    out = [{"type": "flame", "pos": list(p), "size": size, "light": 0} for p in pts]
    if burn:
        L = math.hypot(x1 - x0, z1 - z0)
        out.append(props(dict(shape="box", pos=[(x0 + x1) / 2, 0.04, (z0 + z1) / 2], size=[0.9, 0.04, L], color="#1a1412", rotY=math.degrees(math.atan2(x1 - x0, z1 - z0)))))
    return out
def RUN(x0, z0, x1, z1, face="scream", w=None, **kw):
    return A("teacher", x0, z0, None, face, clips=[("runLeaning", -1000)], path=[{"u": 0, "pos": [x0, z0]}, {"u": 1, "pos": [x1, z1]}], talk=False, **kw)
CAR = props(dict(shape="box", pos=[6, 1.4, -14], size=[4.2, 1.8, 8], color="#2f6fd0"), dict(shape="box", pos=[6, 2.9, -14.6], size=[3.8, 1.4, 4.4], color="#7ab0e8"),
            *[dict(shape="cyl", pos=[6 + sx, 0.75, -14 + sz], size=[0.75, 0.5], color="#1a1a1e", rotZ=90) for sx in (-2.1, 2.1) for sz in (-2.6, 2.6)])
KEYS = lambda x, z: props(dict(shape="cyl", pos=[x + 0.9, 4.4, z + 1.0], size=[0.25, 0.06], color="#d8c060", rotX=90), dict(shape="box", pos=[x + 0.9, 4.0, z + 1.0], size=[0.12, 0.6, 0.05], color="#c8ccd4"))
MUG = lambda x, z: props(dict(shape="cyl", pos=[x + 0.9, 4.2, z + 1.0], size=[0.3, 0.6], color="#f0f0f0"), dict(shape="cyl", pos=[x + 0.9, 4.52, z + 1.0], size=[0.26, 0.02], color="#5a3018"))
CLOCK = props(dict(shape="cyl", pos=[-3.2, 2.6, -4.6], size=[0.6, 0.3], color="#e83a3a", rotX=90), dict(shape="cyl", pos=[-3.2, 2.6, -4.4], size=[0.5, 0.05], color="#ffffff", rotX=90))
MANUAL_SFX.update({0: [{"type": "whoosh_air", "at": 0.1}, {"type": "fire", "at": 0.2, "dur": "shot"}], 13: [{"type": "bell_pop", "at": 0.3}, {"type": "bell_pop", "at": 0.5}, {"type": "bell_pop", "at": 0.7}],
                   16: [{"type": "whoosh_quick", "at": 0.1}], 21: [{"type": "fire", "at": 0, "dur": "shot"}, {"type": "whoosh_air", "at": 0}], 23: [{"type": "whoosh_quick", "at": 0.1}],
                   29: [{"type": "fire", "at": 0, "dur": "shot"}, {"type": "whoosh_air", "at": 0}], 31: [{"type": "whoosh_quick", "at": 0.1}], 37: [{"type": "fire", "at": 0, "dur": "shot", "gain": 2}, {"type": "whoosh_air", "at": 0}],
                   39: [{"type": "crowd_cheer", "at": 0.3, "dur": "shot", "gain": -10}]})

# 0 In this town, when you're late, your shoes leave a trail of fire.   HOOK: a man sprints at the camera, a line of fire behind him
S("hook", at(0), "street", [RUN(-7, -10, 4, -7)], cam([0, 3.6, -8], [1.5, 4.4, 4], push=0.1, shake=RUMBLE(0, 90)), vfx=TRAIL(-24, -14.6, -7.5, -10.1, 10, 1.3) + TRAIL(-7, -10, 3.4, -7.2, 6, 1.1))
S("overslept", at(13), "kitchen", [A("teacher", -1.8, -7.0, 10, "hollowShock", clips=[("armsUp", 14)], talk=False)], close(-1.8, -7.0, side=0.8, dist=8.4, push=0.1, shake=IMPACT(4)), vfx=[CLOCK])   # My dad overslept.
S("car", at(16), "street", [RUN(-6, -6, 2.5, -12, face="worried")], cam([0, 3.2, -10], [-1.5, 4.4, 4], push=0.05), vfx=[CAR])   # He ran to the car.
S("trail1", at(21), "street", [A("teacher", 2.5, -10, 30, "nervous", talk=False)], wide(0, -8, side=4, dist=20, h=8, ty=3), vfx=[CAR] + TRAIL(-8, -4, 2.0, -9.6, 8))   # Fire trail.
S("keys", at(23), "street", [RUN(3, -12, -3, -4, face="scream")], cam([0, 3.6, -7], [3.0, 4.6, 5.0], push=0.05), vfx=[CAR, KEYS(0, -7)] + TRAIL(-8, -4, 2.0, -9.6, 8, 0.9))   # He ran back for his keys.
S("trail2", at(29), "street", [A("teacher", -3, -4, 15, "worried", talk=False)], wide(0, -8, side=4, dist=20, h=8, ty=3), vfx=[CAR] + TRAIL(-8, -4, 2.0, -9.6, 8) + TRAIL(2.8, -11, -2.6, -4.6, 7))   # Fire trail.
S("coffee", at(31), "street", [RUN(-6, -4, 2.5, -12, face="worried")], cam([0, 3.6, -8], [-1.5, 4.6, 5.0], push=0.05), vfx=[CAR, MUG(0, -8)] + TRAIL(-8, -4, 2.0, -9.6, 8, 0.9))   # He ran back for his coffee.
S("trail3", at(37), "street", [A("teacher", 2.5, -10, 30, "laugh", clips=[("armsUp", 37)], talk=False)], wide(0, -8, side=4, dist=22, h=9, ty=3, shake=IMPACT(0)),
  vfx=[CAR] + TRAIL(-8, -4, 2.0, -9.6, 8) + TRAIL(2.8, -11, -2.6, -4.6, 7) + TRAIL(-7, -2, 2.4, -10.5, 8, 1.4))   # Fire trail.
S("stripes", at(39), "street", [A("mom", -3, -2, 20, "deadpan", talk=False), A("grandma", 3, -2, -20, "hollowShock", talk=False)],
  cam([0, 2.0, -20], [0, 16, 8], push=0.08), vfx=[CAR] + TRAIL(-8, -4, 2.0, -9.6, 3, 0.6) + TRAIL(2.8, -11, -2.6, -4.6, 3, 0.6) + TRAIL(-7, -2, 2.4, -10.5, 3, 0.6) +
  [props(*[dict(shape="box", pos=[x, 0.05, -30], size=[0.9, 0.04, 40], color="#1a1412") for x in (-5, -2, 1, 4)])], crowds=SIDES(2, walk=0.2))   # Now our street has racing stripes.
S("you", at(45), "street", [A("teacher", 0, -6, 6, "smug", clips=[("handUpQuick", 47)])], close(0, -6, dist=8.0, push=0.05), vfx=TRAIL(-0.8, -12, -0.8, -7, 5, 0.8), crowds=TOWN(3, walk=0.3))   # Are you ever late?

story = {"audio": "audio/trail.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
