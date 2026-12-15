"""Writes story.json for 'Fire Sneeze'. usage: python3 projects/sneeze/make_story.py (from the studio folder)"""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

SCENES["dinner"] = dict(set="kitchen", setParams={"chairs": [], "table": None}, look="INTERIOR_NEUTRAL", lookOverrides=KITCH_L, shadow={"focus": [-4, 3, -3], "extent": 26})
DRESS["dinner"] = KITCHEN_DRESS
TZ = -4.4
def TABLE(): return props(dict(shape="box", pos=[0, 2.15, TZ], size=[7, 0.3, 3], color="#a87a48"), dict(shape="box", pos=[0, 2.32, TZ], size=[6.6, 0.05, 2.6], color="#f2e8d8"),
                          *[dict(shape="box", pos=[sx, 1.0, TZ + sz], size=[0.35, 2.0, 0.35], color="#7a5632") for sx in (-3, 3) for sz in (-1.2, 1.2)],
                          dict(shape="cyl", pos=[1.4, 2.4, TZ + 0.3], size=[0.9, 0.12], color="#ffffff"), dict(shape="cyl", pos=[-1.4, 2.4, TZ + 0.3], size=[0.9, 0.12], color="#ffffff"),
                          dict(shape="cyl", pos=[0.2, 2.75, TZ + 0.6], size=[0.16, 0.7], color="#2a2a2e"))   # plates and the pepper shaker
def BALL(frm, vel, size=2.0, delay=0):
    """one fireball from a mouth"""
    return {"type": "fireballs", "count": 1, "from": list(frm), "velocity": list(vel), "spread": [0, 0, 0], "size": size, "every": 400, "life": 90, "delay": delay}
def GRILL(x, z, lit=True):
    it = [dict(shape="box", pos=[x, 2.4, z], size=[3.2, 1.0, 1.8], color="#2a2a2e"), dict(shape="box", pos=[x, 2.95, z], size=[3.0, 0.08, 1.6], color="#8a8a90")]
    it += [dict(shape="box", pos=[x + sx, 1.0, z + sz], size=[0.2, 2.0, 0.2], color="#2a2a2e") for sx in (-1.3, 1.3) for sz in (-0.6, 0.6)]
    it += [dict(shape="cyl", pos=[x - 0.8 + k * 0.8, 3.1, z], size=[0.38, 0.18], color="#6a3a1e") for k in range(3)]
    out = [props(*it)]
    if lit: out += flames([(x - 0.6, 3.3, z), (x + 0.6, 3.3, z)], size=1.1, light=6)
    return out
BURGERS = lambda x, y, z: props(dict(shape="box", pos=[x, y, z], size=[1.6, 0.1, 1.0], color="#f2f0ee"),
                                *[it for k in range(3) for it in (dict(shape="cyl", pos=[x - 0.5 + k * 0.5, y + 0.15, z], size=[0.24, 0.12], color="#d8a050"),
                                                                    dict(shape="cyl", pos=[x - 0.5 + k * 0.5, y + 0.27, z], size=[0.25, 0.1], color="#5a3018"),
                                                                    dict(shape="cyl", pos=[x - 0.5 + k * 0.5, y + 0.38, z], size=[0.24, 0.12], color="#d8a050"))])
def secs(a, b): return W[b]["t"] - W[a]["t"]
G = (1.0, -7.2)
MANUAL_SFX.update({0: [{"type": "whoosh_air", "at": 0.1}, {"type": "fire", "at": 0.2, "dur": "shot"}], 23: [{"type": "riser_fear", "at": 0}],
                   26: [{"type": "crowd_panic", "at": 0, "dur": "shot", "gain": -6}], 31: [{"type": "whoosh_air", "at": 0}, {"type": "fire", "at": 0.1, "dur": "shot"}],
                   39: [{"type": "fire", "at": 0, "dur": "shot", "gain": 2}], 54: [{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -6}]})

# 0 In this town, every time you sneeze, a fireball comes out.   HOOK: a man sneezes on the street, a fireball shoots past the camera
S("hook", at(0), "street", [A("teacher", 0, -6, 20, "hollowShock", clips=[("reachForward", 1)], talk=False)],
  med(0, -6, side=-3, dist=12, push=0.15, shake=IMPACT(6)), vfx=[BALL((0.6, 4.6, -5.6), (0.1, 0.04, -0.4), 3.0, 4)], crowds=TOWN(1, mood="worried", walk=0.2), sound="hit")
S("comes", at(7), "street", [A("teacher", 0, -6, -20, "scream", clips=[HELD("reachForward")], talk=False)],
  cam([-2.5, 4.6, -5.6], [4.5, 4.6, 3.0], push=0.1, shake=IMPACT(0)), vfx=[BALL((-0.6, 4.6, -5.2), (-0.5, 0.03, 0.08), 2.6, 0)], crowds=TOWN(5, mood="worried", walk=0.2))   # a fireball comes out.
S("indoors", at(11), "dinner", [A("mom", -1.8, -7.2, 15, "deadpan", talk=False), A("bro", 1.8, -7.2, -15, "deadpan", talk=False)],
  cam([0, 4.0, -6], [0.6, 4.6, 5], push=0.15), vfx=[TABLE()])   # So nobody sneezes indoors.
S("ever", at(15), "dinner", [A("mom", 0, -6.8, 6, "angryFrown", clips=[("handUpQuick", 15)], talk=False)], close(0, -6.8, side=-1.2, push=0.05), vfx=[TABLE()])   # Ever.
S("pepper", at(16), "dinner", [A("grandpa", G[0], G[1], 0, "dotSmile", faces=[(20, "worried")], talk=False)],
  cam([G[0] - 0.4, 3.8, G[1]], [G[0] - 0.8, 4.4, 4.6], push=0.12), vfx=[TABLE()])   # Then at dinner, Grandpa smelled the pepper.
S("twitch", at(23), "dinner", [A("grandpa", G[0], G[1], 0, "nervous", faces=[(25, "eyesClosedTalk")], talk=False)],
  close(G[0], G[1], side=0, dist=7.0, ty=4.6, push=0.03, shake=RUMBLE(0, 30)), vfx=[TABLE()])   # His nose twitched.
S("ran", at(26), "dinner", [A("mom", -1.8, -7.2, None, "scream", clips=[("runLeaning", -1000)], path=[{"u": 0, "pos": [-1.8, -7.2]}, {"u": 1, "pos": [-12, -2]}], talk=False),
                            A("bro", 2.6, -6.6, None, "scream", clips=[("runLeaning", -1000)], path=[{"u": 0, "pos": [2.6, -6.6]}, {"u": 1, "pos": [12, -2]}], talk=False),
                            A("grandpa", G[0], G[1], 0, "eyesClosedTalk", talk=False)],
  cam([0, 3.8, -6], [0.4, 4.8, 7], push=0.1), vfx=[TABLE()])   # Everyone ran for the door.
S("achoo", at(31), "dinner", [A("grandpa", G[0], G[1], -50, "scream", clips=[("reachForward", 31)], talk=False)],
  cam([-0.4, 4.6, -7.2], [2.4, 4.9, 0.8], push=0.05, shake=IMPACT(2)), vfx=[TABLE(), BALL((G[0] - 0.6, 4.7, G[1] + 0.4), (-0.62, 0.12, 0.05), 2.4)])   # Achoo.
S("window", at(32), "dinner", [], cam([-14, 7.8, -5.5], [2, 5.4, 4], push=0.08), vfx=[TABLE(), BALL((-4, 6.3, -5.8), (-0.42, 0.06, 0.012), 2.4)])   # The fireball flew right out the window,
S("bbq", at(39), "street", [A("teacher", 2.6, -6.4, -30, "hollowShock", faces=[(43, "bigHappy")], talk=False)],
  cam([0.6, 3.0, -6.4], [-1.0, 4.0, 5.0], push=0.12), vfx=GRILL(-0.8, -6.0) + [BALL((-12, 10, -6.4), (0.6, -0.35, 0.0), 2.2)], crowds=TOWN(2, walk=0.2))   # and lit the barbecue next door.
S("burgers", at(45), "dinner", [A("teacher", 0.2, -6.0, -10, "bigHappy", clips=[HELD("presentPlate")], talk=False), A("grandpa", -2.8, -6.6, 30, "dotSmile", talk=False)],
  cam([-0.8, 3.8, -6.2], [0.4, 4.4, 5.0], push=0.12), vfx=[BURGERS(0.3, 2.9, -4.6)])   # Our neighbor came over with burgers to say thanks.
S("every", at(54), "street", [A("grandpa", 0.8, -6.4, -15, "laugh", clips=[("cheerLoop", 56)], talk=False), A("teacher", -2.4, -6.8, 20, "bigHappy", talk=False)],
  med(-1.0, -6.4, side=1, dist=12, push=0.18), vfx=GRILL(-4.2, -5.0), crowds=TOWN(3, cheer=0.6, mood="cheer", walk=0))   # Now Grandpa sneezes at every barbecue.
S("you", at(60), "street", [A("grandpa", 0, -6, 4, "smug", clips=[("handUpQuick", 62)])], close(0, -6, dist=7.6, push=0.05), vfx=GRILL(3.4, -9.0), crowds=TOWN(4, walk=0.3))   # What would your sneeze do?

story = {"audio": "audio/sneeze.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
