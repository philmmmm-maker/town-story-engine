"""Writes story.json for 'Tummy Quake'. usage: python3 projects/quake/make_story.py (from the studio folder)"""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

TZ = -4.4
def TABLE(tilt=0): return props(dict(shape="box", pos=[0, 2.15, TZ], size=[7, 0.3, 3], color="#a87a48"), dict(shape="box", pos=[0, 2.32, TZ], size=[6.6, 0.05, 2.6], color="#f2e8d8"),
                                *[dict(shape="box", pos=[sx, 1.0, TZ + sz], size=[0.35, 2.0, 0.35], color="#7a5632") for sx in (-3, 3) for sz in (-1.2, 1.2)],
                                *[dict(shape="cyl", pos=[x, 2.4 + (0.25 if tilt else 0), TZ + 0.3], size=[0.85, 0.12], color="#ffffff", rotZ=tilt * (1 if x > 0 else -1), rotX=tilt * 0.6) for x in (-1.8, 1.8)])
QUAKE = lambda n=60, a=1.0: [{"f0": 0, "f1": n, "ampDeg": [0.25 * a, 0.4 * a], "mode": "alt", "bursts": 4}]
BRO, GP, MOM = (-1.8, -7.0), (1.8, -7.0), (1.8, -7.0)
TEA = props(dict(shape="cyl", pos=[GP[0] - 0.6, 2.55, TZ + 0.6], size=[0.32, 0.5], color="#f0f0f0", rotZ=75), dict(shape="box", pos=[GP[0] - 1.3, 2.36, TZ + 0.6], size=[1.4, 0.03, 1.0], color="#8a5a2a"))
PIZZA = props(dict(shape="cyl", pos=[0, 2.42, TZ + 0.2], size=[1.3, 0.12], color="#e0a050"), dict(shape="cyl", pos=[0, 2.5, TZ + 0.2], size=[1.15, 0.05], color="#d84020"),
              *[dict(shape="cyl", pos=[dx, 2.55, TZ + 0.2 + dz], size=[0.18, 0.04], color="#8a1a14") for dx, dz in ((0.5, 0.2), (-0.4, 0.4), (0.1, -0.5), (-0.5, -0.3), (0.45, -0.35))])
SANDWICH = lambda x, y, z, r=25: props(dict(shape="box", pos=[x, y, z], size=[0.9, 0.18, 0.9], color="#e8c080", rotZ=r), dict(shape="box", pos=[x, y + 0.14, z], size=[0.95, 0.1, 0.95], color="#58b040", rotZ=r),
                                      dict(shape="box", pos=[x, y + 0.26, z], size=[0.9, 0.18, 0.9], color="#e8c080", rotZ=r))
DUST = STEAM((0, 1.0, -20), 30, 10, "#b8a080", 0.4)
MANUAL_SFX.update({0: [{"type": "thunder", "at": 0.1, "gain": -2}, {"type": "crowd_panic", "at": 0.3, "dur": "shot", "gain": -10}], 15: [{"type": "thunder", "at": 0, "gain": -8}],
                   16: [{"type": "click", "at": 0.1}, {"type": "click", "at": 0.25}, {"type": "click", "at": 0.4}], 19: [{"type": "thunder", "at": 0, "gain": -5}], 21: [{"type": "splash", "at": 0.2, "gain": -4}],
                   26: [{"type": "riser_fear", "at": 0.2}], 28: [{"type": "thunder", "at": 0, "gain": 4}, {"type": "crowd_panic", "at": 0.1, "dur": "shot", "gain": -4}],
                   30: [{"type": "whoosh_quick", "at": 0.2}], 34: [{"type": "pop_soft", "at": 0.1}], 39: [{"type": "pop", "at": 0.4}]})

# 0 In this town, when your tummy rumbles, the whole town shakes.   HOOK: a kid grabs his belly and the street jolts, dust everywhere, people panic
S("hook", at(0), "street", [A("bro", 0, -6, 10, "hollowShock", faces=[(7, "nervous")], clips=[("armsUp", 0)], talk=False)],
  med(0, -6, side=1.5, dist=12, ty=4.6, push=0.15, shake=QUAKE(90, 0.5)), vfx=[DUST], crowds=TOWN(1, mood="worried", walk=0.6, run=True))
S("skipped", at(11), "kitchen", [A("bro", *BRO, 15, "worried", talk=False), A("mom", *MOM, -15, "angryFrown", talk=False)],
  cam([0, 3.8, -6], [0.4, 5.0, 4.0], push=0.15), vfx=[TABLE()])   # My brother skipped breakfast.
S("rumble1", at(15), "kitchen", [A("bro", *BRO, 10, "nervous", talk=False)], close(BRO[0], BRO[1], side=0.6, dist=8.0, push=0.15, shake=QUAKE(30, 0.5)), vfx=[TABLE()])   # Rumble.
S("dishes", at(16), "kitchen", [A("bro", *BRO, 15, "nervous", talk=False), A("grandpa", *GP, -15, "worried", talk=False)],
  cam([0, 3.2, -4.4], [0.2, 4.6, 3.4], push=0.1, shake=QUAKE(40, 0.7)), vfx=[TABLE(12)])   # The dishes shook.
S("rumble2", at(19), "kitchen", [A("bro", *BRO, 6, "hollowShock", talk=False)], close(BRO[0], BRO[1], side=-0.4, dist=7.4, push=0.2, shake=QUAKE(30, 0.8)), vfx=[TABLE()])   # Rumble.
S("tea", at(20), "kitchen", [A("grandpa", *GP, -10, "hollowShock", clips=[("armsUp", 21)], talk=False)], close(GP[0], GP[1], side=-0.8, dist=8.6, ty=4.4, push=0.08, shake=QUAKE(25, 0.6)), vfx=[TABLE(), TEA])   # Grandpa spilled his tea.
S("pizza", at(24), "kitchen", [A("bro", *BRO, 10, "blank", faces=[(26, "bigHappy")], talk=False)], close(BRO[0], BRO[1], side=0.8, dist=8.8, ty=4.2, push=0.15), vfx=[TABLE(), PIZZA])   # Then he smelled pizza.
S("quake", at(28), "street", [A("bro", 0, -6, 0, "scream", clips=[("armsUp", 28)], talk=False)], wide(0, -6, side=4, dist=22, h=7, ty=6, push=0.1, shake=QUAKE(60, 0.6)),
  vfx=[DUST, STEAM((-6, 1, -30), 20, 9, "#b8a080", 0.45), STEAM((7, 1, -40), 20, 9, "#b8a080", 0.45)], crowds=TOWN(4, mood="worried", walk=0.9, run=True))   # Earthquake.
S("throw", at(29), "kitchen", [A("mom", *MOM, -15, "angryTalk", clips=[("castForward", 30)], talk=False), A("bro", *BRO, 15, "hollowShock", talk=False)],
  cam([0, 4.4, -6], [0.4, 5.0, 4.0], push=0.12, shake=QUAKE(20, 0.5)), vfx=[TABLE(), SANDWICH(0, 5.2, -6.5)])   # Mom threw him a sandwich.
S("stopped", at(34), "kitchen", [A("bro", *BRO, 10, "happyArcs", talk=False)], close(BRO[0], BRO[1], side=0.6, dist=8.0, push=0.05), vfx=[TABLE(), SANDWICH(BRO[0] + 0.9, 4.2, BRO[1] + 1.0, 0)])   # Everything stopped.
S("always", at(36), "kitchen", [A("mom", *MOM, -10, "smug", clips=[("handUpQuick", 37)])], close(MOM[0], MOM[1], side=-0.6, dist=8.0, push=0.08), vfx=[TABLE()])   # Always eat breakfast.
S("you", at(39), "kitchen", [A("bro", *BRO, 4, "smug", clips=[("handUpQuick", 41)])], close(BRO[0], BRO[1], dist=7.6, push=0.05), vfx=[TABLE()])   # What is your tummy saying?

story = {"audio": "audio/quake.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
