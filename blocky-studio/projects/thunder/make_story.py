"""Writes story.json for 'Burp Thunder'. usage: python3 projects/thunder/make_story.py (from the studio folder)"""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

SCENES["kitchenD"] = {**SCENES["kitchen"], "lookOverrides": {"lights": {"hemi": {"sky": "#5a6a9a", "ground": "#20202a", "intensity": 0.45}, "key": {"color": "#9ab0ff", "intensity": 0.6, "from": [-0.55, 0.6, 0.6], "shadow": True}}}}
DRESS["kitchenD"] = KITCHEN_DRESS
TZ = -4.4
TABLE = props(dict(shape="box", pos=[0, 2.15, TZ], size=[7, 0.3, 3], color="#a87a48"), dict(shape="box", pos=[0, 2.32, TZ], size=[6.6, 0.05, 2.6], color="#f2e8d8"),
              *[dict(shape="box", pos=[sx, 1.0, TZ + sz], size=[0.35, 2.0, 0.35], color="#7a5632") for sx in (-3, 3) for sz in (-1.2, 1.2)],
              *[dict(shape="cyl", pos=[x, 2.4, TZ + 0.3], size=[0.85, 0.12], color="#ffffff") for x in (-1.8, 1.8)],
              dict(shape="box", pos=[0, 2.6, TZ], size=[1.6, 0.4, 1.0], color="#c86a30"))
CANDLE = props(dict(shape="cyl", pos=[0, 2.75, TZ + 0.6], size=[0.12, 0.8], color="#f4ecd8"), dict(shape="cyl", pos=[0, 3.25, TZ + 0.6], size=[0.09, 0.2], color="#ffd060", glow=2.5))
def BOLT(x, y, z, s=1.0):
    c = dict(color="#fff6a8", glow=3.0)
    return props(dict(shape="box", pos=[x, y, z], size=[0.25 * s, 2.0 * s, 0.25 * s], rotZ=25, **c), dict(shape="box", pos=[x + 0.3 * s, y - 1.7 * s, z], size=[0.25 * s, 2.0 * s, 0.25 * s], rotZ=-30, **c),
                 dict(shape="box", pos=[x + 0.1 * s, y - 3.4 * s, z], size=[0.22 * s, 1.8 * s, 0.22 * s], rotZ=20, **c))
SODA = lambda x, z: props(dict(shape="cyl", pos=[x + 0.75, 5.0, z + 0.9], size=[0.32, 0.9], color="#d0282c", rotX=-55), dict(shape="cyl", pos=[x + 0.75, 5.0, z + 0.9], size=[0.33, 0.15], color="#f0f0f0", rotX=-55))
BRO, MOM, GP, GM = (-1.8, -7.0), (1.8, -7.0), (-1.8, -7.0), (1.8, -7.0)
MANUAL_SFX.update({0: [{"type": "thunder", "at": 0.25, "gain": 2}], 11: [{"type": "whoosh_quick", "at": 0.3}], 27: [{"type": "thunder", "at": 0.1, "gain": 4}],
                   28: [{"type": "crowd_panic", "at": 0, "dur": "shot", "gain": -10}], 33: [{"type": "click", "at": 0.2}], 42: [{"type": "pop_soft", "at": 0.3}]})

# 0 In this town, every burp makes thunder.   HOOK: a man burps, a black cloud and lightning burst over his head
S("hook", at(0), "street", [A("teacher", 0, -6, 10, "scream", faces=[(4, "hollowShock")], talk=False)],
  med(0, -6, side=1.2, dist=14, ty=6.4, h=6.0, push=0.15, shake=IMPACT(6)), vfx=[cloud(0, -6, pos=[0.5, 9.0, -6.5], size=4.5, dark=0.85, rain=0), BOLT(2.6, 8.0, -5.6, 1.0)],
  crowds=TOWN(1, mood="worried", walk=0.2))
S("slow", at(7), "kitchen", [A("bro", *BRO, 15, "nervous", talk=False), A("grandma", *GM, -15, "worried", talk=False)],
  cam([0, 3.8, -6], [0.4, 5.0, 4.0], push=0.15), vfx=[TABLE])   # So everyone eats slowly.
S("gulp", at(11), "kitchen", [A("grandpa", *GP, 10, "smug", faces=[(15, "blank")], clips=[("handUpQuick", 12)], talk=False)],
  close(GP[0], GP[1], side=0.8, dist=8.2, ty=5.0, push=0.1), vfx=[TABLE, SODA(*GP)])   # Then Grandpa drank a whole soda in one gulp.
S("froze", at(20), "kitchen", [A("bro", *BRO, 15, "hollowShock", talk=False), A("grandma", *GM, -15, "hollowShock", talk=False)],
  cam([0, 4.0, -6], [0.2, 4.8, 3.6], push=0.05, shake=RUMBLE(0, 30)), vfx=[TABLE])   # We all froze.
S("mouth", at(23), "kitchen", [A("grandpa", *GP, 6, "blank", faces=[(25, "hollowShock")], talk=False)],
  close(GP[0], GP[1], side=0.3, dist=7.0, ty=5.0, push=0.25), vfx=[TABLE])   # He opened his mouth.
S("boom", at(27), "kitchen", [A("grandpa", *GP, 8, "scream", talk=False)],
  close(GP[0], GP[1], side=0.6, dist=11.0, ty=6.4, h=5.8, push=0.05, shake=IMPACT(2)), vfx=[TABLE, cloud(GP[0], GP[1], pos=[GP[0] + 0.5, 8.8, GP[1]], size=4.0, dark=0.9, rain=0), BOLT(GP[0] + 2.6, 8.0, GP[1] + 1.4, 0.9)])   # Boom.
S("shook", at(28), "kitchen", [A("bro", *BRO, 15, "scream", clips=[("armsUp", 29)], talk=False), A("grandma", *GM, -15, "hollowShock", talk=False)],
  cam([0, 5.0, -6], [0.6, 6.0, 5.0], push=0.12, shake=RUMBLE(0, 60)), vfx=[TABLE, cloud(0, -6, kind="mid", pos=[0, 10.5, -6], size=8, dark=0.9, rain=0), BOLT(-2.5, 9.0, -5, 1.1), BOLT(3, 9.2, -5.5, 1.0)])   # Thunder shook the whole kitchen.
S("dark", at(33), "kitchenD", [A("bro", *BRO, 15, "worried", talk=False), A("grandma", *GM, -15, "blank", talk=False)],
  cam([0, 3.8, -6], [0.3, 4.8, 3.8], push=0.08), vfx=[TABLE])   # The lights went out.
S("excuse", at(37), "kitchenD", [A("grandma", *GM, -10, "deadpan", faces=[(40, "angryTalk")])],
  close(GM[0], GM[1], side=-0.6, dist=7.6, ty=4.6, push=0.08), vfx=[TABLE, CANDLE])   # Grandma just said, excuse you.
S("you", at(42), "kitchenD", [A("grandpa", *GP, 4, "smug", clips=[("handUpQuick", 44)])], close(GP[0], GP[1], dist=7.6, push=0.05), vfx=[TABLE, CANDLE])   # What would your burp do?

story = {"audio": "audio/thunder.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
