"""Writes story.json for 'Brain Freeze'. usage: python3 projects/freeze/make_story.py (from the studio folder)"""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

SCENES["dinner"] = dict(set="kitchen", setParams={"chairs": [], "table": None}, look="INTERIOR_NEUTRAL", lookOverrides=KITCH_L, shadow={"focus": [-4, 3, -3], "extent": 26})
DRESS["dinner"] = KITCHEN_DRESS
SCOOPS = ["#f6b8d0", "#fff4d6", "#7a4a2a"]
def CONE(x, z, n=1, y=2.9, dz=0.9, dx=1.35):
    x = x + dx
    it = [dict(shape="cyl", pos=[x, y, z + dz], size=[0.42, 1.2, 0.08], color="#d8a050")]
    it += [dict(shape="cyl", pos=[x, y + 0.75 + k * 0.62, z + dz], size=[0.48, 0.6], color=SCOOPS[k % 3]) for k in range(n)]
    return it
def CUBE(x, z, appear=None):
    k = {} if appear is None else {"appear": appear}
    return props(dict(shape="box", pos=[x, 3.3, z], size=[3.4, 6.8, 2.8], color="#a8e0ff", glow=0.35, opacity=0.5, **k))
def FROST(x, z, n=200): return {"type": "embers", "count": n, "box": [4, 6, 3], "centre": [x, 3.4, z], "rise": 0.4, "size": 0.12, "hot": "#ffffff", "cool": "#bfe8ff", "gain": 0.6, "wind": [0.2, 0.1]}
TZ = -4.4
SOUP = props(dict(shape="box", pos=[0, 2.15, TZ], size=[8, 0.3, 3], color="#a87a48"), *[dict(shape="box", pos=[sx, 1.0, TZ + sz], size=[0.35, 2.0, 0.35], color="#7a5632") for sx in (-3.5, 3.5) for sz in (-1.2, 1.2)],
             *[p for x in (-2.8, 0, 2.8) for p in (dict(shape="cyl", pos=[x, 2.6, TZ + 0.4], size=[0.75, 0.5, 0.5], color="#f4f0ea"), dict(shape="cyl", pos=[x, 2.84, TZ + 0.4], size=[0.68, 0.04], color="#d88a3a"))])
P = (0.0, -6.2)
MANUAL_SFX.update({0: [{"type": "hiss", "at": 0.4}, {"type": "pop", "at": 0.42, "gain": 6}], 24: [{"type": "hiss", "at": 0.0}, {"type": "pop", "at": 0.02, "gain": 6}],
                   41: [{"type": "hiss", "at": 0.0}, {"type": "pop", "at": 0.02, "gain": 6}], 44: [{"type": "drip", "at": 0.3}]})

# 0 In this town, if you eat ice cream too fast, you freeze into an ice cube.   HOOK: a man gulps a cone and freezes solid
S("hook", at(0), "street", [A("teacher", *P, 0, "laugh", faces=[(9, "hollowShock")], clips=[("reachForward", 1)], talk=False)],
  cam([0, 4.0, -6.2], [0.6, 4.8, 7.5], push=0.12, shake=IMPACT(12)), vfx=[props(*CONE(*P, n=2)), CUBE(*P, appear=12), FROST(*P)], crowds=TOWN(2, walk=0.3, mood="stunned"))
S("bro", at(16), "dinner", [A("bro", *P, 0, "laugh", clips=[("reachForward", 21)], talk=False)],
  med(*P, side=0.6, dist=11, push=0.1), vfx=[props(*CONE(*P, n=3))])   # My brother ate three scoops in one bite.
S("crack1", at(24), "dinner", [A("bro", *P, 0, "hollowShock", talk=False)], med(*P, side=0.6, dist=12, push=0.12, shake=IMPACT(0)), vfx=[props(*CONE(*P, n=3)), CUBE(*P), FROST(*P)])   # Crack. Ice cube.
S("mom", at(27), "dinner", [A("mom", -2.4, -6.2, 25, "angryTalk", clips=[("handUpQuick", 28)]), A("bro", 2.4, -6.2, 0, "hollowShock", talk=False)],
  cam([0, 3.8, -6.2], [0.4, 4.8, 8.5], push=0.08), vfx=[CUBE(2.4, -6.2)])   # Mom said, see? You have to eat slowly.
S("mombite", at(35), "dinner", [A("mom", *P, 0, "smug", faces=[(39, "laugh")], clips=[("reachForward", 38)], talk=False)],
  med(*P, side=-0.6, dist=11, push=0.1), vfx=[props(*CONE(*P, n=1))])   # Then she took one big bite.
S("crack2", at(41), "dinner", [A("mom", *P, 0, "hollowShock", talk=False)], med(*P, side=-0.6, dist=12, push=0.12, shake=IMPACT(0)), vfx=[props(*CONE(*P, n=1)), CUBE(*P), FROST(*P)])   # Crack. Ice cube.
S("soup", at(44), "dinner", [A("ash", -2.8, -6.8, 10, "deadpan", talk=False), A("mom", 0, -6.8, 0, "deadpan", talk=False), A("bro", 2.8, -6.8, -10, "blank", talk=False)],
  cam([0, 3.4, -6], [0, 4.8, 8], push=0.08), vfx=[SOUP])   # Now we only eat soup.
S("you", at(49), "street", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 50)])], close(0, -6, dist=8.0, push=0.05), vfx=[props(*CONE(0, -6, n=2))], crowds=TOWN(3, walk=0.3))   # What's your favorite ice cream?

story = {"audio": "audio/freeze.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
