"""Writes story.json for 'Kindness Lights'. usage: python3 projects/lights/make_story.py (from the studio folder)"""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

NSKY = {"top": "#070a1e", "horizon": "#1e2850", "gradientHeight": 0.5, "haze": "#232c52", "hazeHeight": 0.06, "cloudLight": "#3a4470", "cloudDark": "#141a34", "cloudCover": 0.3, "cloudScale": 1.3, "cloudSeed": 7}
DARK_L = {"sky": NSKY, "fog": {"color": "#141a34", "density": 0.012}, "post": NIGHT_POST, "lights": {"hemi": {"sky": "#5a5a80", "ground": "#1a1420", "intensity": 0.6}, "key": {"color": "#b8c4ff", "intensity": 0.8, "from": [0.35, 0.6, 0.8], "shadow": True}}}
SCENES["dark"] = dict(set="fireStreet", setParams={"houses": {"lit": 0.04}, "flames": False}, look="NIGHT_EMBER", lookOverrides=DARK_L, shadow={"focus": [0, 0, -8], "extent": 44})
SCENES["glow"] = dict(set="fireStreet", setParams={"houses": {"lit": 0.8}, "flames": False}, look="NIGHT_EMBER", lookOverrides={**NIGHT_L, "sky": NSKY, "fog": {"color": "#2a2440", "density": 0.006}}, shadow={"focus": [0, 0, -8], "extent": 44})
LAMPZ = [-2, -14, -26, -38, -50, -62]
def LAMP(x, z, on):
    head = "#ffe9a0" if on else "#4a4a52"
    it = [dict(shape="cyl", pos=[x, 3.6, z], size=[0.22, 7.2], color="#2a2a30"), dict(shape="box", pos=[x - 0.6, 7.2, z], size=[1.6, 0.2, 0.2], color="#2a2a30"),
          dict(shape="box", pos=[x - 1.3, 6.9, z], size=[0.9, 0.5, 0.9], color=head, **({"glow": 5} if on else {}))]
    if on: it.append(dict(shape="cyl", pos=[x - 1.3, 0.03, z], size=[2.6, 0.02], color="#ffd878", glow=0.5))
    return it
def LAMPS(on_count, x=6.5, zs=LAMPZ): return props(*[p for k, z in enumerate(zs) for p in LAMP(x, z, k < on_count)])
DOOR = props(dict(shape="box", pos=[-6, 4.5, -9], size=[7, 9, 1.2], color="#8a6a58"), dict(shape="box", pos=[-6, 3.0, -8.35], size=[2.6, 5.6, 0.1], color="#1a1210"),
             dict(shape="box", pos=[-4.55, 3.0, -7.3], size=[0.25, 5.4, 2.2], color="#7a3a22", rotY=0), dict(shape="cyl", pos=[-4.45, 3.0, -6.4], size=[0.12, 0.1], color="#d8c060", rotZ=90),
             dict(shape="box", pos=[-6, 6.2, -8.3], size=[2.2, 0.7, 0.1], color="#ffcc66", glow=2))
COOKIE = lambda x, y, z: props(dict(shape="cyl", pos=[x, y, z], size=[0.55, 0.16], color="#b07a3c", rotX=90), dict(shape="box", pos=[x + 0.1, y + 0.1, z + 0.1], size=[0.14, 0.14, 0.06], color="#3a2418"),
                               dict(shape="box", pos=[x - 0.15, y - 0.1, z + 0.1], size=[0.12, 0.12, 0.06], color="#3a2418"))
MANUAL_SFX.update({0: [{"type": "click", "at": 0.2}, {"type": "click", "at": 0.45}, {"type": "click", "at": 0.7}, {"type": "riser", "at": 0.1, "gain": -8}],
                   12: [{"type": "whoosh_air", "at": 0.1}], 17: [{"type": "whoosh_quick", "at": 0.1}], 22: [{"type": "whoosh_short", "at": 0.2}],
                   31: [{"type": "click", "at": 0.0, "gain": 4}, {"type": "bell_pop", "at": 0.15}], 34: [{"type": "pop", "at": 0.3}],
                   39: [{"type": "click", "at": 0.0, "gain": 4}, {"type": "bell_pop", "at": 0.15}],
                   42: [{"type": "click", "at": 0.1}, {"type": "click", "at": 0.25}, {"type": "click", "at": 0.4}, {"type": "click", "at": 0.55}, {"type": "crowd_cheer", "at": 0.4, "dur": "shot", "gain": -10}]})

# 0 In this town, when someone is kind, the street lights turn on.   HOOK: a boy holds a door, lamps blink on down the street
S("hook", at(0), "glow", [A("bro", -1.6, -9, 20, "bigHappy", clips=[("wave", 3)], talk=False), A("grandma", 1.6, -9, -20, "laugh", talk=False)],
  cam([0, 5.0, -20], [1.2, 4.4, 6], push=0.1, shake=IMPACT(6)), vfx=[LAMPS(6)])
S("winter", at(12), "dark", [A("mom", -2.2, -6, 15, "angryFrown", talk=False), A("teacher", 2.2, -6, -15, "grittedAngry", talk=False)],
  wide(0, -6, side=2, dist=16, h=6, ty=4), vfx=[LAMPS(0)], crowds=SIDES(3, mood="grumpy", walk=0.3))   # Last winter, everyone was grumpy.
S("black", at(17), "dark", [A("grandpa", -1, -8, 0, "nervous", clips=[("reachForward", 18)], talk=False)],
  med(-1, -8, side=1.5, dist=12, push=0.1), vfx=[LAMPS(0)])   # Every night was pitch black.
S("door", at(22), "dark", [A("bro", -3.6, -6.4, 40, "dotSmile", clips=[("reachForward", 25)], talk=False),
                           A("grandma", 2.5, -5.0, -100, "happyArcs", clips=[("runLeaning", -1000)], path=[{"u": 0, "pos": [2.5, -5.0]}, {"u": 1, "pos": [-5.4, -7.4]}], talk=False)],
  cam([-3.5, 3.8, -7.5], [1.5, 4.6, 6.5], push=0.08), vfx=[LAMPS(0), DOOR])   # Then my little brother held the door for Grandma.
S("click1", at(31), "dark", [A("bro", -1.8, -5, 30, "bigHappy", talk=False), A("grandma", 1.8, -5, -30, "hollowShock", talk=False)],
  cam([1, 5.2, -6], [1.2, 4.6, 9.5], push=0.12, shake=IMPACT(0)), vfx=[LAMPS(1, x=6.0, zs=[-4] + LAMPZ[1:]), DOOR])   # Click. One light.
S("cookie", at(34), "glow", [A("grandma", 1.3, -6, -60, "laugh", clips=[("reachForward", 34)], talk=False), A("bro", -1.3, -6, 60, "happyArcs", faces=[(38, "bigHappy")], talk=False)],
  close(0, -6, side=0.4, dist=8.4, ty=4.2, push=0.1), vfx=[LAMPS(1, x=6.0, zs=[-4] + LAMPZ[1:]), COOKIE(0.0, 3.6, -5.3)])   # Grandma gave him a cookie.
S("click2", at(39), "glow", [A("bro", -2.2, -6, 20, "laugh", clips=[("cheerLoop", 39)], talk=False), A("grandma", 2.2, -6, -20, "bigHappy", clips=[("armsUp", 39)], talk=False)],
  wide(0, -10, side=3, dist=18, h=7, ty=4, shake=IMPACT(0)), vfx=[LAMPS(2, x=6.0, zs=[-4, -16] + LAMPZ[2:]), COOKIE(-1.4, 3.6, -5.3)])   # Click. Two lights.
S("friday", at(42), "glow", [A("mom", -2.6, -11, 15, "bigHappy", clips=[("cheerLoop", 43)], talk=False), A("teacher", 0, -11, 0, "laugh", clips=[("armsUp", 43)], talk=False),
                             A("grandpa", 2.6, -11, -15, "happyArcs", clips=[("cheerLoop", 44)], talk=False)],
  cam([0, 5, -30], [3, 8, 10], push=0.12, rise=3), vfx=[LAMPS(6), LAMPS(6, x=-9.5)], crowds=SIDES(4, mood="cheer", walk=0.2))   # By Friday, the whole street was glowing.
S("you", at(49), "glow", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 51)])], close(0, -6, dist=8.0, push=0.05), vfx=[LAMPS(6)], crowds=TOWN(3, walk=0.3))   # What kind thing did you do today?

story = {"audio": "audio/lights.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
