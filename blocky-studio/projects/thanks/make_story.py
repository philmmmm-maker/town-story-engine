"""Writes story.json for 'Thank You Flowers'. usage: python3 projects/thanks/make_story.py (from the studio folder)"""
import os, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

def GREYED(sat):
    """the street with its colour drained: grey sky, flat light, low saturation"""
    post = {**LATE_POST, "exposure": 1.0, "grade": {**LATE_POST["grade"], "saturation": sat, "gain": [1, 1, 1]}}
    sky = {**BLUE_SKY, "top": "#8a9098", "horizon": "#c4c8cc", "haze": "#c8cacc", "cloudCover": 0.8, "cloudDark": "#8a8e96"}
    return {"sky": sky, "fog": {"color": "#c0c4c8", "density": 0.006}, "post": post,
            "lights": {"hemi": {"sky": "#d0d4d8", "ground": "#8a8a8a", "intensity": 1.1}, "key": {"color": "#f0f0f0", "intensity": 2.0, "from": [0.55, 0.62, 0.6], "shadow": True}}}
for name, sat in (("grey", 0.12), ("half", 0.55)):
    SCENES[name] = dict(set="fireStreet", setParams={"bowls": None}, look="DAY_SUN", lookOverrides=GREYED(sat), shadow={"focus": [0, 0, -8], "extent": 44})
    DRESS[name] = STREET_DRESS
PINKS = ("#f05a9a", "#f48ab8", "#e8303a", "#f0c030", "#b05ae8", "#ff7ab0")

def FLOWER(x, z, col="#f05a9a", h=1.0, dead=False):
    if dead:
        return [dict(shape="box", pos=[x, 0.25 * h, z], size=[0.1, 0.5 * h, 0.1], color="#6a5a3a", rotZ=35), dict(shape="box", pos=[x + 0.3 * h, 0.45 * h, z], size=[0.35, 0.12, 0.3], color="#7a6648", rotZ=60)]
    return [dict(shape="cyl", pos=[x, 0.5 * h, z], size=[0.07, 1.0 * h], color="#3a9a3a"), dict(shape="box", pos=[x + 0.22, 0.45 * h, z], size=[0.4, 0.08, 0.22], color="#4ab04a", rotZ=-25),
            dict(shape="box", pos=[x, 1.05 * h, z], size=[0.55 * h, 0.4 * h, 0.55 * h], color=col, rotY=(x * 37) % 90), dict(shape="box", pos=[x, 1.08 * h, z + 0.29 * h], size=[0.2, 0.2, 0.04], color="#f8e060")]
def GARDEN(n, area, seed=1, dead=False, h=1.0):
    r = random.Random(seed); it = []
    for k in range(n):
        it += FLOWER(r.uniform(area[0], area[2]), r.uniform(area[1], area[3]), PINKS[r.randrange(len(PINKS))], h * r.uniform(0.8, 1.2), dead)
    return props(*it)
DOOR = lambda x, z, open_=70: props(dict(shape="box", pos=[x - 1.6, 3.2, z], size=[0.4, 6.4, 0.5], color="#6a4a30"), dict(shape="box", pos=[x + 1.6, 3.2, z], size=[0.4, 6.4, 0.5], color="#6a4a30"),
                                     dict(shape="box", pos=[x, 6.6, z], size=[3.6, 0.5, 0.5], color="#6a4a30"), dict(shape="box", pos=[x - 1.4 + 1.4 * math.cos(math.radians(open_)), 3.1, z + 1.4 * math.sin(math.radians(open_))], size=[2.8, 6.0, 0.2], color="#3a6ab8", rotY=-open_),
                                     dict(shape="box", pos=[x, 3.2, z - 2.5], size=[12, 6.4, 4.6], color="#c8b8a0"))
BURST = lambda x, z: STEAM((x, 0.6, z), n=8, size=1.2, color="#ffd0e4", op=0.6)
def secs(a, b): return W[b]["t"] - W[a]["t"]
MANUAL_SFX.update({7: [{"type": "pop", "at": secs(7, 11)}], 16: [{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -10}], 35: [{"type": "riser_fear", "at": 0}],
                   54: [{"type": "bell_pop", "at": 0}], 58: [{"type": "pop_b", "at": secs(58, 62)}], 66: [{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -4}, {"type": "pop", "at": 0}],
                   72: [{"type": "pop_soft", "at": secs(72, 75)}]})
G_FRONT = GARDEN(60, (-9, -40, 11, -3), seed=3)

# 0 In this town, every time someone says thank you,   HOOK: mom laughs as flowers burst up all round her feet
S("hook", at(0), "street", [A("mom", 0, -6, 0, "bigHappy", clips=[("cheerLoop", 0)], talk=False)],
  med(0, -6, side=0, dist=12, ty=3.2, push=0.2, shake=IMPACT(0)), vfx=[G_FRONT, GARDEN(14, (-2.5, -7, 2.5, -4), seed=9, h=1.3), BURST(-1, -4.6), BURST(1.2, -5)], crowds=TOWN(1, walk=0.3), sound="hit")
S("feet", at(7), "street", [A("bro", 0, -6, 10, "happyArcs", clips=[("handUpQuick", 7)], talk=False)],
  cam([0, 1.2, -5.2], [1.0, 1.9, 0.8], push=0.05), vfx=[props(*FLOWER(0.4, -4.4, "#f05a9a", 1.3), *FLOWER(-0.7, -4.6, "#ff7ab0", 1.1)), BURST(0, -4.5)], crowds=TOWN(2, walk=0.3))   # a flower pops up at their feet.
S("garden", at(16), "street", [], wide(1, -14, side=3, dist=22, h=6, push=0.15), vfx=[GARDEN(90, (-8, -40, 10, -3), seed=3, h=2.0), GARDEN(80, (-9, -80, 12, -40), seed=4, h=2.4)], crowds=SIDES(3, walk=0.3))   # Our street used to be a garden.
S("busy", at(23), "street", [], wide(1, -14, side=-3, dist=24, h=6, push=0.1), vfx=[GARDEN(25, (-9, -40, 11, -3), seed=3, h=0.7)], crowds=SIDES(5, mood="worried", walk=1.0, run=True))   # Then everyone got too busy.
S("nothanks", at(28), "street", [A("teacher", -1.6, -6, 60, "deadpan", clips=[HELD("presentPlate")], talk=False), A("grandpa", 1.6, -6, -60, "blank", talk=False)],
  med(0, -6, side=0, push=0.15), vfx=[props(dict(shape="box", pos=[-0.2, 3.0, -5.6], size=[0.9, 0.6, 0.6], color="#c8a070"))], crowds=TOWN(6, walk=0.6))   # No more thank yous.
S("died", at(32), "half", [], cam([0, 0.8, -5], [0.8, 1.8, 1.0], push=0.06), vfx=[GARDEN(10, (-2, -7, 2, -4), seed=7, dead=True)], dress=False)   # The flowers died.
S("grey", at(35), "grey", [A("bro", 0, -8, 0, "worried", talk=False)], wide(0, -12, side=3, dist=24, h=7, push=0.15), vfx=[GARDEN(40, (-9, -40, 11, -3), seed=3, dead=True)], crowds=TOWN(7, mood="worried", walk=0.4))   # The whole street turned grey.
S("door", at(40), "grey", [A("grandpa", -1.9, -6.6, 30, "dotSmile", clips=[HELD("reachForward")], talk=False),
                           A("girl", 0.2, -6, 90, "neutralTalk", clips=[("walk", -1000)], path=[{"u": 0, "pos": [4.5, -6]}, {"u": 1, "pos": [1.2, -6]}], talk=False)],
  cam([-0.3, 3.8, -7], [0.8, 4.6, 6.5], push=0.12), vfx=[DOOR(-0.6, -8.6)])   # So yesterday, my grandpa held the door for a stranger.
S("stranger", at(46), "grey", [A("girl", 0, -6, 70, "neutralTalk", clips=[("walk", -1000)], path=[{"u": 0, "pos": [1.6, -6.4]}, {"u": 1, "pos": [-0.4, -6.8]}], talk=False)],
  close(0.4, -6.4, side=1.8, push=0.05), vfx=[DOOR(-0.6, -8.6)])   # for a stranger.
S("thanks", at(50), "grey", [A("girl", 0, -6, -15, "happyArcs")], close(0, -6, side=-1.2, push=0.05), vfx=[DOOR(-1.4, -9)])   # She said thank you.
S("one", at(54), "street", [A("girl", 0, -6, 0, "hollowShock", talk=False)], cam([0.3, 1.0, -4.8], [1.0, 1.8, 0.6], push=0.06),
  vfx=[props(*FLOWER(0.3, -4.6, "#f05a9a", 1.4)), BURST(0.3, -4.6), GARDEN(14, (-4, -14, 4, -6), seed=8, dead=True)], dress=False)   # One flower popped up.
S("again", at(58), "half", [A("girl", -1.9, -6.6, 30, "bigHappy", clips=[HELD("reachForward")], talk=False),
                            A("teacher", 0.4, -6, 90, "happyArcs", clips=[("walk", -1000)], path=[{"u": 0, "pos": [4.8, -6]}, {"u": 1, "pos": [1.3, -6]}], talk=False)],
  cam([-0.3, 3.6, -7], [0.8, 4.4, 6.5], push=0.12), vfx=[DOOR(-0.6, -8.6), GARDEN(12, (-4, -6, 4, -2), seed=11)])   # Then she held the door for someone else.
S("pink", at(66), "street", [], wide(1, -14, side=3, dist=22, h=6, push=0.2, shake=RUMBLE(0, 40)), vfx=[GARDEN(110, (-8, -40, 10, -3), seed=13, h=2.0), GARDEN(90, (-9, -80, 12, -40), seed=12, h=2.4), EMBERS((0, 8, -14), 160, 0.2)], crowds=SIDES(8, walk=0))   # Now the street is pink again.
S("you", at(72), "street", [A("grandpa", 0, -6, 4, "smug", clips=[("handUpQuick", 74)])], close(0, -6, dist=7.6, push=0.05), vfx=[G_FRONT], crowds=TOWN(9, walk=0.3))   # Did you say thank you today?

story = {"audio": "audio/thanks.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
