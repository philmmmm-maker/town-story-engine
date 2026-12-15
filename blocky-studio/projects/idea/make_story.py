"""Writes story.json for 'Idea Sparks'. usage: python3 projects/idea/make_story.py (from the studio folder)"""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

TZ = -4.4
TABLE = props(dict(shape="box", pos=[0, 2.15, TZ], size=[7, 0.3, 3], color="#a87a48"), dict(shape="box", pos=[0, 2.32, TZ], size=[6.6, 0.05, 2.6], color="#f2e8d8"),
              *[dict(shape="box", pos=[sx, 1.0, TZ + sz], size=[0.35, 2.0, 0.35], color="#7a5632") for sx in (-3, 3) for sz in (-1.2, 1.2)])
BRO, GM = (-1.8, -7.0), (1.8, -7.0)
PAPER = props(dict(shape="box", pos=[BRO[0] + 0.4, 2.38, TZ + 0.4], size=[1.4, 0.04, 1.8], color="#ffffff", rotY=-10), dict(shape="box", pos=[BRO[0] + 0.4, 2.41, TZ + 0.1], size=[1.0, 0.02, 0.1], color="#4a5a8a", rotY=-10),
              dict(shape="box", pos=[BRO[0] + 0.4, 2.41, TZ + 0.5], size=[1.0, 0.02, 0.1], color="#4a5a8a", rotY=-10), dict(shape="cyl", pos=[BRO[0] + 1.3, 2.45, TZ + 0.6], size=[0.06, 1.0], color="#f0c030", rotZ=90, rotY=30))
def SPARKS(x, z, n=90, w=3.5, y=6.2, rise=5.0):
    return {"type": "embers", "count": n, "box": [w, 4.5, w], "centre": [x, y + 1.6, z], "rise": rise, "size": 0.28, "hot": "#ffffff", "cool": "#ffd040", "gain": 3.0, "wind": [0.4, 0.2]}
COOKIE = lambda x, z: props(dict(shape="cyl", pos=[x - 0.9, 4.4, z + 1.1], size=[0.45, 0.12], color="#c88a40", rotX=80), *[dict(shape="cyl", pos=[x - 0.9 + dx, 4.4 + dy, z + 1.18], size=[0.07, 0.05], color="#3a2014", rotX=80) for dx, dy in ((0.15, 0.1), (-0.15, -0.05), (0.05, -0.2))])
ALARM = props(dict(shape="cyl", pos=[0, 8.6, -10.5], size=[0.8, 0.3], color="#f4f4f4", rotX=90), dict(shape="cyl", pos=[0, 8.6, -10.3], size=[0.25, 0.15], color="#ff2a2a", glow=5, rotX=90))
MANUAL_SFX.update({0: [{"type": "riser_burst", "at": 0.0, "gain": -2}, {"type": "fire", "at": 0.2, "dur": "shot", "gain": -6}], 21: [{"type": "clock_tick", "at": 0}], 24: [{"type": "clock_tick", "at": 0}],
                   27: [{"type": "pop_soft", "at": 0.5}], 31: [{"type": "riser_burst", "at": 0, "gain": 2}, {"type": "fire", "at": 0, "dur": "shot", "gain": -3}],
                   33: [{"type": "crowd_panic", "at": 0, "dur": "shot", "gain": -10}, {"type": "bell_pop", "at": 0.1}, {"type": "bell_pop", "at": 0.5}, {"type": "bell_pop", "at": 0.9}],
                   38: [{"type": "crowd_cheer", "at": 0.2, "dur": "shot", "gain": -10}], 44: [{"type": "pop", "at": 0.4}]})

# 0 In this town, when you get a great idea, sparks fly out of your head.   HOOK: a kid's head bursts into a fountain of sparks
S("hook", at(0), "street", [A("ash", 0, -6, 10, "hollowShock", faces=[(5, "bigHappy")], clips=[("armsUp", 1)], talk=False)],
  med(0, -6, side=1.2, dist=12, ty=5.6, h=5.2, push=0.15, shake=IMPACT(2)), vfx=[SPARKS(0, -6, 160, 5.0)], crowds=TOWN(1, mood="worried", walk=0.2))
S("homework", at(15), "kitchen", [A("bro", *BRO, 15, "worried", talk=False), A("grandma", *GM, -15, "dotSmile", talk=False)],
  cam([0, 3.8, -6], [0.4, 5.0, 4.0], push=0.15), vfx=[TABLE, PAPER])   # My brother had homework.
S("q1", at(19), "kitchen", [A("bro", *BRO, 10, "blank", talk=False)], close(BRO[0], BRO[1], side=0.8, dist=8.4, push=0.08), vfx=[TABLE, PAPER])   # Question one.
S("none1", at(21), "kitchen", [A("bro", *BRO, 4, "deadpan", talk=False)], close(BRO[0], BRO[1], side=0.2, dist=7.2, push=0.2), vfx=[TABLE, PAPER])   # Nothing.
S("q2", at(22), "kitchen", [A("bro", *BRO, 10, "worried", talk=False)], close(BRO[0], BRO[1], side=-0.8, dist=8.4, push=0.08), vfx=[TABLE, PAPER])   # Question two.
S("none2", at(24), "kitchen", [A("bro", *BRO, 4, "nervous", talk=False)], close(BRO[0], BRO[1], side=0.2, dist=7.0, push=0.25, shake=RUMBLE(0, 25)), vfx=[TABLE, PAPER])   # Nothing.
S("cookie", at(25), "kitchen", [A("grandma", *GM, -10, "bigHappy", clips=[("reachForward", 26)], talk=False)],
  close(GM[0], GM[1], side=-0.8, dist=8.4, ty=4.6, push=0.08), vfx=[TABLE, COOKIE(*GM)])   # Then Grandma gave him a cookie.
S("sparks", at(31), "kitchen", [A("bro", *BRO, 10, "bigHappy", clips=[("armsUp", 31)], talk=False)],
  close(BRO[0], BRO[1], side=0.6, dist=10.0, ty=6.0, h=5.6, push=0.05, shake=IMPACT(0)), vfx=[TABLE, PAPER, SPARKS(BRO[0], BRO[1], 220, 6.0)])   # Sparks everywhere.
S("alarm", at(33), "kitchen", [A("bro", *BRO, 15, "bigHappy", talk=False), A("grandma", *GM, -15, "hollowShock", clips=[("armsUp", 34)], talk=False)],
  cam([0, 5.4, -6], [0.6, 6.2, 5.0], push=0.12, shake=RUMBLE(0, 50)), vfx=[TABLE, PAPER, ALARM, SPARKS(BRO[0], BRO[1], 120, 4.0), STEAM((0, 6.5, -7), 18, 7, "#6a6460", 0.55)])   # The smoke alarm went off.
S("done", at(38), "kitchen", [A("bro", *BRO, 10, "laugh", clips=[("cheerLoop", 39)], talk=False)],
  close(BRO[0], BRO[1], side=0.8, dist=8.8, ty=5.0, push=0.08), vfx=[TABLE, PAPER, SPARKS(BRO[0], BRO[1], 50, 3.0)])   # He finished it in one minute.
S("you", at(44), "kitchen", [A("bro", *BRO, 4, "smug", clips=[("handUpQuick", 46)])], close(BRO[0], BRO[1], dist=7.6, push=0.05), vfx=[TABLE, PAPER, SPARKS(BRO[0], BRO[1], 40, 3.0)])   # What would your big idea be?

story = {"audio": "audio/idea.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
