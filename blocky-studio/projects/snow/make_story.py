"""Writes story.json for 'Nervous Snow'. usage: python3 projects/snow/make_story.py (from the studio folder)"""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

SZ = -9.0                                   # the stage's front edge is at z SZ + 3
STAGE = props(dict(shape="box", pos=[0, 0.08, SZ], size=[14, 0.16, 7], color="#8a5a32"), dict(shape="box", pos=[0, 0.18, SZ + 3.4], size=[14, 0.12, 0.3], color="#e8c030"),
              dict(shape="box", pos=[-7.6, 4.5, SZ], size=[1.4, 9, 7.4], color="#b02a32"), dict(shape="box", pos=[7.6, 4.5, SZ], size=[1.4, 9, 7.4], color="#b02a32"),
              dict(shape="box", pos=[0, 8.6, SZ + 3.2], size=[16.6, 1.6, 0.6], color="#8a1a22"), dict(shape="box", pos=[0, 4.5, SZ - 3.6], size=[14, 9, 0.4], color="#3a2440"))
def AUDIENCE(seed=1, cheer=0.0, mood="calm"):
    return [crowd([-6.5, -2.5, 6.5, 1.0], 16, "water", 180, cheer, seed, mood=mood), crowd([-6.5, 1.5, 6.5, 5.0], 16, "fire", 180, cheer, seed + 3, mood=mood)]
def SNOW(x, z, size, dy=0, **kw): return cloud(x, z, pos=[x, 7.0 + dy, z], size=size, dark=0.02, rainColor="#ffffff", **kw)
FLAKES = lambda c=(0, 9, -2), n=700: {"type": "rain", "count": n, "box": [18, 18, 14], "centre": list(c), "length": 0.25, "width": 0.06, "color": "#ffffff", "opacity": 0.95}
MOUNDS = props(*[dict(shape="cyl", pos=[-5.5 + 1.6 * i, 0.9, -1.4 + 0.6 * (i % 2)], size=[1.1, 1.8, 0.9], color="#f4f8fc") for i in range(8)])
PUFF = lambda x, y, z: STEAM((x, y, z), n=8, size=1.3, color="#ffffff", op=0.5)
B = (0, SZ)
MANUAL_SFX.update({0: [{"type": "whoosh_air", "at": 0.1}], 30: [{"type": "whoosh_air", "at": 0}, {"type": "rain_heavy", "at": 0, "dur": "shot", "gain": -8}],
                   32: [{"type": "crowd_panic", "at": 0, "dur": "shot", "gain": -8}], 40: [{"type": "whoosh_quick", "at": 0.3}], 45: [{"type": "pop", "at": 0}],
                   50: [{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -4}]})

# 0 In this town, when you get nervous,   HOOK: a man shivers, a white cloud pops over him and snow pours down
S("hook", at(0), "street", [A("teacher", 0, -6, 10, "nervous", clips=[("handUpQuick", 3)], talk=False)],
  med(0, -6, side=1.5, dist=11, ty=4.6, h=5.2, push=0.15, shake=IMPACT(2)), vfx=[SNOW(0, -6, 2.8, dy=0.2, appear=0, rain=1.0)], crowds=TOWN(1, mood="worried", walk=0.2))
S("snows", at(7), "street", [A("teacher", 0, -6, -10, "worried", talk=False)],
  close(0, -6, side=-1.0, dist=8.6, ty=5.6, h=5.4, push=0.1), vfx=[SNOW(0, -6, 2.8, dy=0.2, rain=1.0)])   # it snows on your head.
# 12 My brother had his first school play.
S("play", at(12), "plaza", [A("bro", *B, 0, "nervous", talk=False)],
  cam([0, 4.0, SZ], [1.0, 8.5, 10.0], push=0.15), vfx=[STAGE])
S("walked", at(19), "plaza", [A("bro", -5, SZ, None, "worried", clips=[("walk", -1000)], path=[{"u": 0, "pos": [-5, SZ]}, {"u": 1, "pos": [0, SZ]}], talk=False)],
  cam([-2, 4.0, SZ], [0.0, 7.8, 6.0], push=0.08), vfx=[STAGE])   # He walked on stage.
S("few", at(23), "plaza", [A("bro", *B, 0, "nervous", talk=False)],
  close(B[0], B[1], side=0.6, dist=8.4, ty=5.4, h=5.2, push=0.05), vfx=[STAGE, SNOW(B[0], B[1], 1.4, dy=-0.3, appear=23, rain=0.25)])   # A few snowflakes.
S("forgot", at(26), "plaza", [A("bro", *B, 0, "blank", faces=[(28, "hollowShock")], clips=[("handUpQuick", 28)], talk=False)],
  close(B[0], B[1], side=-0.6, dist=8.6, ty=5.4, h=5.2, push=0.05), vfx=[STAGE, SNOW(B[0], B[1], 2.2, dy=0.0, rain=0.5)])   # He forgot his line.
S("blizzard", at(30), "plaza", [A("bro", *B, 0, "scream", talk=False)],
  cam([0, 5.2, SZ], [0.4, 5.6, SZ + 11], push=0.05, shake=RUMBLE(0, 30)), vfx=[STAGE, SNOW(B[0], B[1], 4.6, dy=1.6, appear=30, pour=30, rain=1.0), FLAKES((0, 9, SZ + 2), 900)])   # A blizzard.
S("buried", at(32), "plaza", [], cam([0, 3.4, 3.0], [0.5, 6.0, -10.0], push=0.1), vfx=[STAGE, MOUNDS, FLAKES((0, 9, 0), 1200)], crowds=[crowd([-6.5, 1.5, 6.5, 5.0], 16, "fire", 180, 0, 4, mood="worried", walk=0)])   # The whole front row got buried.
S("throw", at(38), "plaza", [A("grandma", 2.0, 2.0, 180 - 15, "smug", clips=[("reachForward", 40)], talk=False)],
  cam([2.0, 4.4, 2.0], [0.0, 4.8, SZ + 4], push=0.08), vfx=[STAGE, MOUNDS, props(dict(shape="cyl", pos=[2.4, 3.9, 0.6], size=[0.32, 0.55], color="#ffffff")), FLAKES((0, 9, 0), 500)])   # Then Grandma threw a snowball at him.
S("laughed", at(45), "plaza", [A("bro", *B, 0, "hollowShock", faces=[(46, "laugh")], clips=[("cheerLoop", 46)], talk=False)],
  close(B[0], B[1], side=0.4, dist=8.8, ty=5.4, h=5.2, push=0.06, shake=IMPACT(0)), vfx=[STAGE, PUFF(0, 4.6, SZ + 0.6), SNOW(B[0], B[1], 2.2, dy=0.0, rain=0.5, vanish=47)])   # He laughed. The snow stopped.
S("best", at(50), "plaza", [], cam([0, 3.4, 3.0], [0.5, 6.0, -10.0], push=0.12), vfx=[STAGE], crowds=[crowd([-6.5, 1.5, 6.5, 5.0], 16, "fire", 180, 0.9, 4, mood="cheer", walk=0)])   # Best play ever.
S("you", at(53), "plaza", [A("bro", *B, 4, "smug", clips=[("handUpQuick", 55)])], close(B[0], B[1], dist=7.6, push=0.05), vfx=[STAGE])   # What makes you nervous?

story = {"audio": "audio/snow.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
