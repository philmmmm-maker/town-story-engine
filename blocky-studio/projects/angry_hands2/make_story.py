"""Writes story.json for 'Angry Hands, part 2'. usage: python3 projects/angry_hands2/make_story.py (from the studio folder)"""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

NSH = {"focus": [0, 0, -8], "extent": 44}
HOT = {"sky": {**BLUE_SKY, "top": "#3f7fd8", "horizon": "#f4dca8", "haze": "#f6e4c0", "cloudCover": 0.1},
       "lights": {"hemi": {"sky": "#ffe6c8", "ground": "#a08060", "intensity": 1.0}, "key": {"color": "#ffd8a0", "intensity": 3.6, "from": [0.4, 0.8, 0.5], "shadow": True}}}
SCENES.update({
    "warm":   dict(set="fireStreet", setParams={"houses": {"lit": 0.85}}, look="NIGHT_EMBER", lookOverrides=NIGHT_L, shadow=NSH),
    "summer": dict(set="fireStreet", setParams={"bowls": None}, look="DAY_SUN", lookOverrides=HOT, shadow=NSH),
})
DRESS.update({"warm": STREET_DRESS, "summer": STREET_DRESS})

def HANDS(x, z, up=True, size=0.9, follow=None):
    """a flame on each hand: arms up (castUpBoth) or down by the sides"""
    dx, y = (2.05, 5.9) if up else (1.45, 2.0)
    out = []
    for s in (-1, 1):
        v = {"type": "flame", "pos": [x + s * dx, y, z + 0.7], "size": size, "light": 6}
        if follow is not None: v["follow"] = follow
        out.append(v)
    return out
SMOKE_HANDS = lambda x, z: [STEAM((x + s * 2.05, 6.0, z + 0.7), n=5, size=1.0, color="#8a8a90", op=0.45) for s in (-1, 1)]
COOKIE = lambda x, y, z: props(dict(shape="cyl", pos=[x, y, z], size=[0.55, 0.16], color="#b07a3c", rotX=90), dict(shape="box", pos=[x + 0.1, y + 0.1, z + 0.1], size=[0.14, 0.14, 0.06], color="#3a2418"),
                               dict(shape="box", pos=[x - 0.2, y - 0.15, z + 0.1], size=[0.14, 0.14, 0.06], color="#3a2418"))
def BIKE(x, z, follow=None):
    """a red kid's bike seen from the side, travelling along z"""
    it = [dict(shape="cyl", pos=[x, 0.9, z + s * 1.5], size=[0.9, 0.22], color="#1a1a20", rotZ=90) for s in (-1, 1)]
    it += [dict(shape="cyl", pos=[x, 0.9, z + s * 1.5], size=[0.35, 0.26], color="#c8ccd4", rotZ=90) for s in (-1, 1)]
    it += [dict(shape="box", pos=[x, 1.6, z], size=[0.22, 0.22, 2.8], color="#d8302a", rotX=-12), dict(shape="box", pos=[x, 1.4, z - 0.6], size=[0.2, 1.4, 0.2], color="#d8302a"),
           dict(shape="box", pos=[x, 2.15, z - 0.7], size=[0.5, 0.18, 0.9], color="#1a1a20"), dict(shape="box", pos=[x, 1.9, z + 1.3], size=[0.2, 1.6, 0.2], color="#d8302a"),
           dict(shape="box", pos=[x, 2.7, z + 1.3], size=[1.6, 0.18, 0.18], color="#c8ccd4")]
    p = props(*it)
    if follow is not None: p["follow"] = follow
    return p
def ICECREAM(x, z):
    """a cone on a little stand, the scoop melted into a pink puddle that drips off the edge"""
    return props(dict(shape="box", pos=[x, 1.4, z], size=[3.4, 2.8, 2.0], color="#f2f0ee"), dict(shape="box", pos=[x, 2.84, z], size=[3.6, 0.1, 2.2], color="#7ac8e8"),
                 dict(shape="cyl", pos=[x, 3.45, z], size=[0.38, 1.1, 0.04], color="#d8a050"), dict(shape="cyl", pos=[x, 4.0, z], size=[0.36, 0.12], color="#f08aa8"),
                 dict(shape="cyl", pos=[x + 0.6, 2.92, z + 0.3], size=[1.0, 0.05], color="#f08aa8"), dict(shape="box", pos=[x + 1.5, 2.3, z + 0.6], size=[0.2, 1.2, 0.2], color="#f08aa8"),
                 dict(shape="box", pos=[x + 1.2, 1.8, z + 1.05], size=[0.18, 1.5, 0.12], color="#f08aa8"))
def FLOWERS(x, z):
    """a raised flower bed along x, with stems and red, yellow and purple heads"""
    it = [dict(shape="box", pos=[x, 0.5, z], size=[8, 1.0, 2.2], color="#8a5a3a"), dict(shape="box", pos=[x, 1.02, z], size=[7.6, 0.06, 1.9], color="#4a3222")]
    for k in range(9):
        fx = x - 3.4 + k * 0.85
        it += [dict(shape="cyl", pos=[fx, 1.6, z + (k % 2) * 0.5 - 0.25], size=[0.07, 1.2], color="#3a8a3a"),
               dict(shape="box", pos=[fx, 2.25, z + (k % 2) * 0.5 - 0.25], size=[0.5, 0.4, 0.5], color=("#e8303a", "#f0c030", "#9a4ad8")[k % 3], rotY=k * 20)]
    return props(*it)
SWEAT = lambda x, z: STEAM((x, 6.2, z), n=8, size=1.6, color="#f6e8d0", op=0.25)
MANUAL_SFX.update({0: [{"type": "fire", "at": 0, "dur": "shot", "gain": 2}], 22: [{"type": "riser_burst", "at": 0, "lead": 1.0}],
                   66: [{"type": "hiss", "at": 0, "gain": 2}], 70: [{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -4}]})

# 0 Part two.   HOOK: Ash with both hands on fire, the town cheering behind him
S("hook", at(0), "warm", [A("ash", 0, -6, 0, "bigHappy", clips=[("castUpBoth", 0)], talk=False)],
  close(0, -6, side=0, dist=10, ty=4.6, push=0.1, shake=IMPACT(0)), vfx=HANDS(0, -6) + [EMBERS((0, 8, -8), 160, 0.2)], crowds=TOWN(1, cheer=0.8, mood="cheer", walk=0), sound="hit")
S("cookie", at(2), "warm", [A("bro", 0, -6, 0, "smug", faces=[(4, "laugh")], clips=[HELD("presentPlate")], talk=False)],
  close(0, -6, ty=4.0, push=0.1), vfx=[COOKIE(0.35, 3.3, -4.6)], crowds=TOWN(2, walk=0))   # Since the cookie night,
S("warm", at(6), "warm", [A("ash", -4.6, -6, -60, "bigHappy", clips=[("castForward", 7)], talk=False)],
  cam([-6, 3.4, -6], [2.5, 4.4, 4], push=0.15), vfx=HANDS(-4.6, -6, up=False) + [EMBERS((-7.6, 6, -10), 120, 0.2)])   # I keep the whole town warm.
S("summer", at(12), "summer", [A("ash", 0, -6, 6, "dotSmile", faces=[(15, "happyArcs")])], med(0, -6, whip=-9, push=0.22), vfx=[BIKE(2.0, -8.0)], crowds=TOWN(3), sound="whoosh")   # But then summer came,
S("stole", at(16), "summer", [A("bully", 0.6, -34, None, "laugh", clips=[("runLeaning", -1000)], path=[{"u": 0, "pos": [0.6, -34]}, {"u": 1, "pos": [0.6, -14]}], talk=False)],
  track([1.5, 3.4, -34], [5.0, 4.6, -24], [0, 0, 20]), vfx=[BIKE(2.0, -34, follow=0)], crowds=SIDES(4))   # and a bully stole my bike.
S("lit", at(22), "summer", [A("ash", 0, -6, 0, "angryFrown", faces=[(24, "grittedAngry")], clips=[HELD("castUpBoth")], talk=False)],
  cam([0, 4.6, -6], [0, 4.4, 5.5], push=0.1, shake=IMPACT(0)), vfx=HANDS(0, -6, size=1.2) + [EMBERS((0, 8, -8), 160, 0.22)], crowds=TOWN(5, mood="worried", walk=0))   # My hands lit up.
S("hot", at(26), "summer", [A("grandpa", -1.6, -6, 25, "worried", faces=[(29, "nervous")], clips=[("handUpQuick", 27)]), A("teacher", 1.6, -6, -25, "hollowShock", talk=False)],
  med(0, -6, side=0, push=0.2), vfx=[SWEAT(-1.6, -6), SWEAT(1.6, -6), EMBERS((0, 8, -8), 120, 0.18)], crowds=TOWN(6, mood="worried", walk=0))   # It was way too hot.
S("icecream", at(31), "summer", [], cam([0, 3.2, -6], [2.2, 4.6, 1.5], push=0.12), vfx=[ICECREAM(0, -6), STEAM((0, 3.4, -6), n=6, size=1.6, color="#f6e8d0", op=0.3)], dress=False)   # The ice cream melted.
S("flowers", at(35), "summer", [], cam([0, 1.8, -6], [2.5, 4.4, 3.5], push=0.12), vfx=[FLOWERS(0, -6)] + flames([(-2.4, 2.4, -6), (0.2, 2.4, -6), (2.6, 2.4, -6)], size=1.6, light=5), dress=False)   # The flowers caught fire.
S("yell", at(39), "summer", [A("mom", -1.8, -6, 25, "angryTalk", clips=[("armsUp", 40)]), A("grandpa", 1.8, -6, -25, "angryTalk", clips=[("armsUp", 41)], talk=False)],
  med(0, -6, side=0, push=0.22, shake=IMPACT(fr(41) - fr(39))), crowds=TOWN(7, mood="worried", walk=0))   # Everyone yelled, calm down!
S("worse", at(43), "summer", [A("ash", 0, -6, 0, "grittedAngry", clips=[HELD("castUpBoth")], talk=False)],
  close(0, -6, side=0, dist=10, ty=4.8, push=0.18, shake=RUMBLE(0, 60)), vfx=HANDS(0, -6, size=1.8) + [EMBERS((0, 8, -8), 280, 0.28)], crowds=TOWN(8, mood="worried", walk=0))   # But yelling only made it worse.
S("bro", at(49), "summer", [A("bro", 0.6, -26, None, "dotSmile", clips=[("walk", -1000)], path=[{"u": 0, "pos": [0.6, -26]}, {"u": 1, "pos": [0.6, -18]}], talk=False)],
  track([0.6, 3.6, -26], [2.6, 4.6, -16], [0, 0, 8]), vfx=[COOKIE(0.95, 3.0, -24.9) | {"follow": 0}], crowds=SIDES(9, walk=0))   # Then my brother walked over,
S("gave", at(54), "summer", [A("bro", -1.8, -6, 30, "happyArcs", clips=[("presentPlate", 55)], talk=False), A("ash", 1.8, -6, -30, "angryFrown", faces=[(58, "blank")], clips=[HELD("castUpBoth")], talk=False)],
  med(0, -6, side=0, push=0.2), vfx=HANDS(1.8, -6, size=1.1) + [COOKIE(-1.2, 3.3, -4.4)], crowds=TOWN(10, walk=0))   # and gave me his last cookie.
S("whole", at(60), "summer", [A("ash", 0, -6, 0, "hollowShock", clips=[("presentPlate", -1000)], talk=False)],
  close(0, -6, ty=4.0, push=0.08), vfx=[COOKIE(0.35, 3.3, -4.6)], crowds=TOWN(11, walk=0))   # His whole cookie.
S("out1", at(63), "summer", [A("ash", 0, -6, 0, "blank", clips=[HELD("castUpBoth")], talk=False)],
  cam([0, 4.6, -6], [0, 4.4, 5.5], push=0.06), vfx=HANDS(0, -6, size=0.6), crowds=TOWN(12, walk=0))   # My hands went
S("out2", at(66), "summer", [A("ash", 0, -6, 0, "blank", faces=[(68, "bigHappy")], clips=[HELD("castUpBoth")], talk=False)],
  cam([0, 4.6, -6], [0, 4.4, 5.5], push=0.08), vfx=SMOKE_HANDS(0, -6), crowds=TOWN(12, walk=0))   # out like birthday candles.
S("kind", at(70), "summer", [A("ash", -1.8, -6, 25, "bigHappy", faces=[(75, "laugh")]), A("bro", 1.8, -6, -25, "laugh", clips=[("cheerLoop", 72)], talk=False)],
  med(0, -6, side=0, dist=14, push=0.2), crowds=TOWN(13, cheer=0.9, mood="cheer", walk=0))   # Turns out, the cure for angry is kindness.
S("you", at(78), "summer", [A("ash", -1.0, -6, 10, "smug", clips=[("presentPlate", 80)]), A("bully", 2.4, -13, -20, "nervous", talk=False)],
  close(-0.4, -7, dist=9, push=0.1), vfx=[COOKIE(-0.65, 3.3, -4.6)])   # Should I give the bully a cookie too?

story = {"audio": "audio/angry_hands2.wav", "names": ["Ash", "Mom", "Grandpa"], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
