"""Writes story.json for 'Steaming Ears'. usage: python3 projects/steam/make_story.py (from the studio folder)"""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

FOGGY = {"sky": {**BLUE_SKY, "top": "#c8d2de", "horizon": "#eef2f6", "haze": "#f2f4f6", "cloudCover": 0.7},
         "fog": {"color": "#e8edf2", "density": 0.018},
         "lights": {"hemi": {"sky": "#eef2f8", "ground": "#a8a8a8", "intensity": 1.3}, "key": {"color": "#fff6e8", "intensity": 2.0, "from": [0.55, 0.62, 0.6], "shadow": True}}}
SCENES["fog"] = dict(set="fireStreet", setParams={"bowls": None}, look="DAY_SUN", lookOverrides=FOGGY, shadow={"focus": [0, 0, -8], "extent": 44})
DRESS["fog"] = STREET_DRESS

def EARS(x, z, big=1.0, follow=None, y=4.3, col="#cfd6de"):
    """two jets of steam, one from each ear"""
    out = []
    for s in (-1, 1):
        v = {"type": "steam", "pos": [x + s * (0.9 + 0.15 * big), y, z], "count": int(14 + 10 * big), "spread": 0.3 + 0.3 * big, "rise": 1.2 + 1.6 * big,
             "size": 0.4 + 0.35 * big, "color": col, "opacity": 1.0, "period": 30}
        if follow is not None: v["follow"] = follow
        out.append(v)
    return out
POLE = lambda x, z: props(dict(shape="cyl", pos=[x, 4.5, z], size=[0.22, 9], color="#4a4a52"), dict(shape="box", pos=[x, 9.0, z], size=[0.9, 0.5, 0.9], color="#f0e0a0"))
CLOUDS = lambda c, n=10: [STEAM((c[0] + dx, 3, c[2] + dz), n=n, size=7, color="#f2f4f6", op=0.3) for dx, dz in ((-6, 0), (0, -6), (6, -2), (-3, -12), (4, -14))]
def secs(a, b): return W[b]["t"] - W[a]["t"]
MANUAL_SFX.update({7: [{"type": "hiss", "at": 0}], 36: [{"type": "hiss", "at": 0, "gain": 4}], 37: [{"type": "whoosh_air", "at": 0}],
                   40: [{"type": "hiss", "at": 0, "dur": "shot", "gain": -2}], 46: [{"type": "pop_b", "at": secs(46, 50)}], 63: [{"type": "hiss", "at": 0, "gain": -2}],
                   69: [{"type": "pop_soft", "at": 0}]})
BRO, GIRL = (-2.2, -6.0), (2.2, -9.0)

# 0 In this town, when you get embarrassed,   HOOK: my brother, red-faced, ears pouring steam
S("hook", at(0), "street", [A("bro", 0, -6, 0, "nervous", talk=False)],
  close(0, -6, side=0, dist=9, ty=4.8, push=0.08, shake=IMPACT(0)), vfx=EARS(0, -6, big=1.3), crowds=TOWN(1, walk=0.3), sound="hit")
S("ears", at(7), "street", [A("bro", 0, -6, 30, "hollowShock", talk=False)],
  close(0, -6, side=-3.2, dist=6.6, ty=5.0, push=0.04), vfx=EARS(0, -6, big=0.9), crowds=TOWN(2, walk=0.3))   # steam shoots out of your ears.
S("likes", at(13), "street", [A("bro", BRO[0], BRO[1], 35, "dotSmile", talk=False),
                              A("girl", GIRL[0], GIRL[1], -90, "neutralTalk", clips=[("walk", -1000)], path=[{"u": 0, "pos": [GIRL[0] + 2.5, GIRL[1]]}, {"u": 1, "pos": [GIRL[0] - 0.5, GIRL[1]]}], talk=False)],
  cam([0.6, 3.8, -7.4], [-0.4, 4.6, 6.5], push=0.12), crowds=TOWN(3, walk=0.3))   # My brother likes the new girl.
S("waved", at(19), "street", [A("bro", 0, -6, 25, "happyArcs", clips=[("wave", 22)])],
  close(0, -6, side=-1.2, ty=4.4, push=0.05), crowds=TOWN(4, walk=0.3))   # Today he finally waved at her.
S("wrong", at(25), "street", [A("bro", BRO[0], BRO[1], 40, "happyArcs", clips=[HELD("wave")], talk=False), A("teacher", 1.4, -8.2, -55, "neutralTalk", faces=[(31, "dotSmile")], talk=False),
                              A("girl", GIRL[0] + 1.8, GIRL[1] - 2.5, -40, "neutralTalk", talk=False)],
  cam([0.4, 3.8, -7.6], [-1.6, 4.8, 7.5], push=0.12), crowds=TOWN(5, walk=0.3))   # But he waved at the wrong person.
S("back", at(32), "street", [A("teacher", 0, -6, -15, "bigHappy", clips=[("wave", 33)])],
  close(0, -6, side=-1.4, ty=4.4, push=0.05), crowds=TOWN(6, walk=0.3))   # The teacher waved back.
S("steam", at(36), "street", [A("bro", 0, -6, 0, "hollowShock", talk=False)],
  close(0, -6, side=0, dist=7.4, ty=4.9, push=0.03, shake=IMPACT(0)), vfx=EARS(0, -6, big=1.8), crowds=TOWN(7, walk=0.2))   # Steam.
S("much", at(37), "street", [A("bro", 0, -6, 0, "scream", clips=[("armsUp", -1000)], talk=False)],
  med(0, -6, side=2, dist=15, h=5.5, ty=6.0, push=0.25, rise=2), vfx=EARS(0, -6, big=3.0) + [STEAM((0, 7, -6), n=18, size=6, color="#f2f4f6", op=0.4)], crowds=TOWN(8, walk=0.2))   # So much steam.
S("fog", at(40), "fog", [], wide(1, -10, side=5, dist=26, h=9, push=0.12), vfx=CLOUDS((1, 0, -6)), crowds=TOWN(9, mood="worried", walk=0.25))   # The whole street turned into fog.
S("pole", at(46), "fog", [A("grandpa", 1.2, -7, 60, "deadpan", faces=[(50, "hollowShock")], clips=[("walk", -1000)], path=[{"u": 0, "pos": [-1.8, -7]}, {"u": 0.78, "pos": [0.7, -7]}, {"u": 1, "pos": [0.5, -7]}], talk=False)],
  cam([0, 3.8, -7], [-0.2, 4.6, 6], push=0.06, shake=IMPACT(int(secs(46, 50) * 30))), vfx=[POLE(1.6, -7)] + CLOUDS((0, 0, -7), n=6))   # Grandpa walked into a pole.
S("girl", at(51), "fog", [A("girl", 0, -6, 0, "dotSmile", clips=[("walk", -1000)], path=[{"u": 0, "pos": [0, -16]}, {"u": 1, "pos": [0, -7]}], talk=False)],
  cam([0, 3.8, -11], [0.6, 4.4, 3], push=0.05), vfx=CLOUDS((0, 0, -10), n=6))   # Then the new girl walked out of the fog
S("hi", at(60), "fog", [A("girl", 0, -6, -12, "happyArcs", clips=[("wave", 61)])],
  close(0, -6, side=-1.2, ty=4.4, push=0.05), vfx=[STEAM((0, 3, -14), n=8, size=9, color="#f2f4f6", op=0.4)])   # and said hi.
S("too", at(63), "fog", [A("girl", 1.5, -6.4, -25, "nervous", talk=False), A("bro", -1.5, -6.2, 25, "dotSmile", talk=False)],
  med(0, -6.3, side=0, dist=13.5, ty=4.4, push=0.1), vfx=EARS(1.5, -6.4, big=1.1, col="#aab2bc") + EARS(-1.5, -6.2, big=0.8, col="#aab2bc"))   # Now her ears are steaming too.
S("you", at(69), "street", [A("bro", 0, -6, 4, "smug", clips=[("handUpQuick", 70)])], close(0, -6, dist=7.6, push=0.05), vfx=EARS(0, -6, big=0.4), crowds=TOWN(10, walk=0.3))   # What makes you steam?

story = {"audio": "audio/steam.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
