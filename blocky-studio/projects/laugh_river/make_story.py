"""Writes story.json for 'Laugh River'. usage: python3 projects/laugh_river/make_story.py (from the studio folder)"""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

SCENES["wet"] = dict(set="waterStreet", look="DAY_SUN", lookOverrides=FOG, shadow={"focus": [0, 0, -8], "extent": 44})
DRESS["wet"] = STREET_DRESS

def WATER(y): return {"type": "water", "pos": [5, y, -100], "size": [70, 400]}
SPLASH = lambda x, z, n=10: STEAM((x, 1.0, z), n=n, size=2.4, color="#f2fbfc", op=0.5)
BANANA = lambda x, z: props(dict(shape="box", pos=[x, 0.12, z], size=[0.9, 0.2, 0.32], color="#f0d030", rotY=20), dict(shape="box", pos=[x + 0.55, 0.12, z + 0.35], size=[0.7, 0.18, 0.28], color="#e8c828", rotY=70),
                            dict(shape="box", pos=[x - 0.5, 0.12, z + 0.3], size=[0.7, 0.18, 0.28], color="#e8c828", rotY=-40), dict(shape="box", pos=[x, 0.2, z - 0.1], size=[0.25, 0.25, 0.25], color="#6a4a20"))
MANUAL_SFX.update({0: [{"type": "splash", "at": 4}], 22: [{"type": "whoosh_quick", "at": 10}], 33: [{"type": "drip", "at": 0}], 52: [{"type": "crowd_cheer", "at": 0, "dur": "shot"}, {"type": "splash", "at": 10}],
                   58: [{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -6}, {"type": "splash", "at": 12}]})

# 0 In this world, every laugh makes the river rise.   HOOK: Mila bursts out laughing, the water surges up round her
S("hook", at(0), "wet", [A("mila", 0, -6, 0, "laugh", clips=[("cheerLoop", 0)], talk=False)],
  med(0, -6, side=0, push=0.2, shake=IMPACT(4)), vfx=[WATER(1.2), SPLASH(0, -5.2, 14)], crowds=TOWN(1, cheer=0.6, mood="cheer", walk=0), sound="hit")
S("nojokes", at(9), "wet", [A("grandpa", -1.6, -6, 25, "deadpan"), A("teacher", 1.6, -6, -25, "blank", talk=False)], med(0, -6, side=0, push=0.2), crowds=TOWN(2, mood="calm"))   # So nobody here tells jokes.
S("ever", at(14), "wet", [A("mila", 0, -6, 6, "deadpan", clips=[("handUpQuick", 14)], talk=False)], close(0, -6, push=0.1), crowds=TOWN(3))   # Ever.
S("clown", at(15), "wet", [A("clown", 1.5, -34, None, "bigHappy", clips=[("walk", -1000)], path=[{"u": 0, "pos": [1.5, -34]}, {"u": 1, "pos": [1.5, -24]}], talk=False)],
  track([1.5, 3.6, -34], [3.6, 4.6, -24], [0, 0, 10]), crowds=SIDES(4, mood="worried", walk=0))   # Then a clown moved into our street.
S("slip", at(22), "wet", [A("clown", 0, -6, 0, "bigHappy", faces=[(27, "hollowShock")], clips=[("armsUp", 27)], talk=False)],
  med(0, -6, side=2, ty=3.2, h=3.4, push=0.15, shake=IMPACT(fr(27) - fr(22))), vfx=[BANANA(0.6, -4.8)], crowds=TOWN(5, walk=0))   # On his first day, he slipped on a banana.
S("snort", at(31), "wet", [A("grandpa", 0, -6, 8, "deadpan", faces=[(32, "laugh")], talk=False)], close(0, -6, push=0.12), crowds=TOWN(6, walk=0))   # Grandpa snorted.
S("shoes", at(33), "wet", [A("mila", -1.4, -6, 15, "worried", talk=False), A("teacher", 1.4, -6, -15, "hollowShock", talk=False)],
  cam([0, 2.6, -6], [1.5, 3.2, 6.5], push=0.1), vfx=[WATER(0.3)], crowds=TOWN(7, walk=0))   # The water touched our shoes.
S("giggle", at(38), "wet", [A("mom", 0, -6, 6, "dotSmile", faces=[(39, "laugh")], talk=False)], close(0, -6, push=0.12), vfx=[WATER(0.4)], crowds=TOWN(8, walk=0))   # Mom giggled.
S("knees", at(40), "wet", [A("mila", 0, -6, 4, "nervous", faces=[(43, "worried")], talk=False)], med(0, -6, side=-2, push=0.15), vfx=[WATER(1.3), SPLASH(0, -5.4, 6)], crowds=TOWN(9, mood="worried", walk=0))   # It reached our knees.
S("dance", at(44), "wet", [A("clown", 0, -6, 0, "bigHappy", faces=[(49, "laugh")], clips=[("cheerLoop", 46)], talk=False)], med(0, -6, side=0, push=0.2), vfx=[WATER(1.3)], crowds=TOWN(10, walk=0))   # Then the clown did a silly little dance.
S("laughed", at(52), "wet", [A("grandpa", -1.8, -6, 20, "laugh", clips=[("cheerLoop", 52)], talk=False), A("mom", 1.8, -6, -20, "bigHappy", clips=[("cheerLoop", 53)], talk=False)],
  med(0, -6, side=0, dist=14, push=0.2, shake=RUMBLE(0, 50)), vfx=[WATER(2.1), SPLASH(-1.8, -5.4), SPLASH(1.8, -5.4)], crowds=TOWN(11, cheer=0.9, mood="cheer", walk=0))   # The whole town laughed at once.
S("pool", at(58), "wet", [A("mila", 0, -8, 0, "bigHappy", clips=[("cheerLoop", 59)], talk=False)],
  med(0, -8, side=3, dist=17, h=6, push=0.15), vfx=[WATER(2.6), SPLASH(0, -7.4)], crowds=TOWN(12, cheer=0.9, mood="cheer", walk=0))   # Now our street is a swimming pool,
S("serious", at(65), "wet", [A("teacher", -1.8, -6, 25, "laugh", clips=[("cheerLoop", 66)], talk=False), A("grandpa", 1.8, -6, -25, "bigHappy", faces=[(70, "laugh")], talk=False)],
  med(0, -6, side=0, push=0.2), vfx=[WATER(2.6), SPLASH(0, -5.4, 8)], crowds=TOWN(13, cheer=0.6, mood="cheer", walk=0))   # and nobody wants to be serious ever again.
S("you", at(73), "wet", [A("mila", 0, -6, 4, "smug", faces=[(78, "happyArcs")], clips=[("handUpQuick", 75)])], close(0, -6, dist=7.6, push=0.12), vfx=[WATER(2.6)], crowds=TOWN(14, walk=0))   # Would you trade your street for a pool?

story = {"audio": "audio/laugh_river.wav", "names": ["Mila", "Grandpa", "Mom"], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
