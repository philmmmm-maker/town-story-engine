"""Writes story.json for 'Glowing Cheeks'. usage: python3 projects/glow/make_story.py (from the studio folder)"""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

SCENES["kitchenD"] = {**SCENES["kitchen"], "lookOverrides": {"lights": {"hemi": {"sky": "#4a5a8a", "ground": "#181820", "intensity": 0.3}, "key": {"color": "#8aa0ff", "intensity": 0.35, "from": [-0.55, 0.6, 0.6], "shadow": True}}}}
DRESS["kitchenD"] = KITCHEN_DRESS
TZ = -4.4
TABLE = props(dict(shape="box", pos=[0, 2.15, TZ], size=[7, 0.3, 3], color="#a87a48"), dict(shape="box", pos=[0, 2.32, TZ], size=[6.6, 0.05, 2.6], color="#f2e8d8"),
              *[dict(shape="box", pos=[sx, 1.0, TZ + sz], size=[0.35, 2.0, 0.35], color="#7a5632") for sx in (-3, 3) for sz in (-1.2, 1.2)])
GP, GM, BRO = (-1.8, -7.0), (1.8, -7.0), (-5.0, -6.4)
PIE = lambda x, z: props(dict(shape="cyl", pos=[x - 0.6, 3.9, z + 1.5], size=[0.9, 0.3], color="#d89a4a"), dict(shape="cyl", pos=[x - 0.6, 4.06, z + 1.5], size=[0.8, 0.05], color="#b8402a"))
BOOK = props(dict(shape="box", pos=[BRO[0] + 0.4, 3.6, BRO[1] + 1.3], size=[1.2, 0.9, 0.12], color="#3a6ab0", rotX=-20))
MANUAL_SFX.update({0: [{"type": "riser_burst", "at": 0.1, "gain": -2}], 26: [{"type": "bell_pop", "at": 0.05}], 30: [{"type": "bell_pop", "at": 0.05, "gain": 3}, {"type": "riser", "at": 0.2, "gain": -6}],
                   31: [{"type": "click", "at": 0.6, "gain": 3}], 41: [{"type": "bell_pop", "at": 0.2}], 49: [{"type": "pop", "at": 0.5}]})

# 0 In this town, when you blush, your cheeks glow like light bulbs.   HOOK: a man's cheeks flash on like two pink bulbs at dusk
S("hook", at(0), "dusk", [A("grandpa", 0, -6, 10, "blushHot", faces=[(8, "blush")], clips=[("armsUp", 0)], talk=False)],
  med(0, -6, side=1.0, dist=9.5, ty=4.8, h=5.0, push=0.2, shake=IMPACT(3)), crowds=TOWN(1, walk=0.2))
S("crush", at(12), "kitchen", [A("grandpa", *GP, 20, "blush", talk=False), A("grandma", *GM, -20, "dotSmile", talk=False)],
  cam([0, 4.0, -6.5], [0.3, 4.8, 3.6], push=0.15), vfx=[TABLE])   # Grandpa has a crush on the lady next door.
S("pie", at(21), "kitchen", [A("grandma", *GM, -10, "bigHappy", clips=[("reachForward", 22)], talk=False)],
  close(GM[0], GM[1], side=-0.8, dist=8.4, ty=4.6, push=0.08), vfx=[TABLE, PIE(*GM)])   # She brought him a pie.
S("glow", at(26), "kitchen", [A("grandpa", *GP, 8, "blush", talk=False)], close(GP[0], GP[1], side=0.4, dist=7.4, push=0.2, shake=IMPACT(0)), vfx=[TABLE])   # Glow.
S("hi", at(27), "kitchen", [A("grandma", *GM, -8, "dotSmile", clips=[("handUpQuick", 28)])], close(GM[0], GM[1], side=-0.5, dist=7.8, push=0.08), vfx=[TABLE])   # She said hi.
S("brighter", at(30), "kitchen", [A("grandpa", *GP, 6, "blushHot", talk=False)], close(GP[0], GP[1], side=0.2, dist=6.6, push=0.25, shake=RUMBLE(0, 30)), vfx=[TABLE])   # Brighter.
S("power", at(31), "kitchen", [A("grandpa", *GP, 20, "blush", talk=False), A("grandma", *GM, -20, "worried", talk=False)],
  cam([0, 4.0, -6.5], [0.3, 4.8, 3.6], push=0.1), vfx=[TABLE])   # Then the power went out.
S("dark", at(36), "kitchenD", [A("grandma", *GM, -15, "hollowShock", talk=False), A("bro", *BRO, 20, "worried", talk=False)],
  cam([-1, 4.4, -6.5], [0.4, 5.6, 6.0], push=0.1), vfx=[TABLE])   # The whole kitchen went dark.
S("except", at(41), "kitchenD", [A("grandpa", *GP, 6, "blushHot", talk=False)], close(GP[0], GP[1], side=0.4, dist=7.0, push=0.2), vfx=[TABLE])   # Except Grandpa's face.
S("night", at(44), "kitchenD", [A("grandpa", *GP, -10, "blush", talk=False), A("bro", *BRO, 25, "happyArcs", talk=False)],
  cam([-3.4, 4.2, -6.6], [-2.6, 4.8, 2.6], push=0.08), vfx=[TABLE, BOOK])   # Now he's our night light.
S("you", at(49), "kitchenD", [A("grandpa", *GP, 4, "blush", clips=[("handUpQuick", 51)], talk=True)], close(GP[0], GP[1], dist=7.6, push=0.05), vfx=[TABLE])   # Who makes you glow?

story = {"audio": "audio/glow.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
