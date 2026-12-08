"""Writes story.json for 'Pants on Fire'. usage: python3 projects/pants/make_story.py (from the studio folder)"""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

SCENES["wet"] = dict(set="waterStreet", look="DAY_SUN", lookOverrides=FOG, shadow={"focus": [0, 0, -8], "extent": 44})
DRESS["wet"] = STREET_DRESS
def WATER(y): return {"type": "water", "pos": [5, y, -100], "size": [70, 400]}
SPLASH = lambda x, z, n=10: STEAM((x, 1.0, z), n=n, size=2.4, color="#f2fbfc", op=0.5)

def PANTS(x, z, size=0.8, follow=None):
    """flames on both legs"""
    out = []
    for s in (-1, 1):
        for y in (0.9, 2.0):
            v = {"type": "flame", "pos": [x + s * 0.55, y, z + 0.5], "size": size * (1.0 if y < 1 else 1.15), "light": 4 if (s, y) == (1, 0.9) else 0}
            if follow is not None: v["follow"] = follow
            out.append(v)
    return out
def CAT(x, y, z):
    """a small orange block cat looking at the camera"""
    o, d = "#e8903a", "#1a1410"
    return props(dict(shape="box", pos=[x, y, z], size=[1.3, 0.8, 0.8], color=o), dict(shape="box", pos=[x, y + 0.55, z + 0.3], size=[0.8, 0.7, 0.7], color=o),
                 dict(shape="box", pos=[x - 0.25, y + 1.0, z + 0.3], size=[0.2, 0.3, 0.15], color=o), dict(shape="box", pos=[x + 0.25, y + 1.0, z + 0.3], size=[0.2, 0.3, 0.15], color=o),
                 dict(shape="box", pos=[x - 0.17, y + 0.62, z + 0.66], size=[0.12, 0.14, 0.04], color=d), dict(shape="box", pos=[x + 0.17, y + 0.62, z + 0.66], size=[0.12, 0.14, 0.04], color=d),
                 dict(shape="box", pos=[x, y + 0.46, z + 0.66], size=[0.12, 0.08, 0.04], color="#e86a8a"), dict(shape="box", pos=[x + 0.8, y + 0.4, z - 0.2], size=[0.18, 0.9, 0.18], color=o, rotZ=-25))
VASE = lambda x, z: props(dict(shape="box", pos=[x, 1.4, z], size=[2.6, 2.8, 1.6], color="#8a5a3a"), dict(shape="cyl", pos=[x, 3.3, z], size=[0.35, 1.0, 0.5], color="#3a7ac8"))
SHARDS = lambda x, z: props(*[dict(shape="box", pos=[x + dx, 0.1, z + dz], size=[0.45, 0.12, 0.3], color=("#3a7ac8", "#f2f0ee")[k % 2], rotY=k * 47) for k, (dx, dz) in
                              enumerate(((-0.6, 0.2), (0.3, 0.6), (0.8, -0.2), (-0.2, -0.4), (0.1, 0.1), (-0.9, -0.3), (0.6, 0.9)))])
def secs(a, b): return W[b]["t"] - W[a]["t"]
MANUAL_SFX.update({0: [{"type": "fire", "at": 0, "dur": "shot", "gain": 2}], 16: [{"type": "pop_b", "at": secs(16, 19)}], 32: [{"type": "whoosh_air", "at": 0}],
                   33: [{"type": "fire", "at": 0, "dur": "shot", "gain": 3}], 46: [{"type": "splash", "at": secs(46, 47)}, {"type": "hiss", "at": secs(46, 48)}],
                   60: [{"type": "pop_soft", "at": 0}]})
MOM = (1.4, -6.4)
HELD_CAT = lambda: CAT(MOM[0] + 0.1, 2.5, MOM[1] + 1.4)

# 0 In this town, if you tell a lie, your pants catch on fire.   HOOK: my brother's pants burst into flames on the street
S("hook", at(0), "street", [A("bro", 0, -6, 0, "scream", clips=[("armsUp", 0)], talk=False)],
  med(0, -6, side=0, dist=12, ty=3.4, push=0.15, shake=IMPACT(0)), vfx=PANTS(0, -6, 1.1) + [EMBERS((0, 6, -6), 120, 0.18)], crowds=TOWN(1, mood="worried", walk=0), sound="hit")
S("legs", at(8), "street", [A("bro", 0, -6, 15, "scream", clips=[HELD("armsUp")], talk=False)],
  cam([0, 1.6, -6], [1.2, 2.2, 1.5], push=0.06), vfx=PANTS(0, -6, 1.2), crowds=TOWN(6, mood="worried", walk=0))   # your pants catch on fire.
S("nobody", at(13), "street", [A("grandpa", -1.8, -6, 25, "deadpan", talk=False), A("teacher", 1.8, -6, -25, "dotSmile", talk=False)], med(0, -6, side=0, push=0.2), crowds=TOWN(2))   # So nobody lies.
S("vase", at(16), "kitchen", [A("bro", -1.0, -6, 15, "smug", faces=[(19, "hollowShock")], clips=[("reachForward", 18)], talk=False)],
  cam([0.2, 2.6, -6], [-0.6, 4.0, 5], push=0.12, shake=IMPACT(int(secs(16, 19) * 30))), vfx=[props(dict(shape="box", pos=[1.6, 1.4, -6.4], size=[2.4, 2.8, 1.6], color="#8a5a3a")), SHARDS(0.6, -4.8)])   # Until my brother broke Mom's favorite vase.
S("asked", at(23), "kitchen", [A("mom", 0, -6, -10, "angryFrown", clips=[("handUpQuick", 24)], talk=False)], close(0, -6, side=-1.4, push=0.05), vfx=[SHARDS(1.0, -4.6)])   # Mom asked who did it.
S("cat", at(28), "kitchen", [A("bro", -1.2, -6, 20, "smug", clips=[("reachForward", 29)], talk=False)],
  cam([0.2, 2.8, -6], [-0.4, 3.8, 5.5], push=0.08), vfx=[CAT(1.6, 0.4, -5.2), SHARDS(0.4, -4.6)])   # He said, the cat.
S("whoosh", at(32), "kitchen", [A("bro", 0, -6, 0, "hollowShock", talk=False)],
  med(0, -6, side=0, dist=10, ty=3.2, push=0.05, shake=IMPACT(0)), vfx=PANTS(0, -6, 1.0))   # Whoosh.
S("campfire", at(33), "kitchen", [A("bro", 0, -6, 0, "scream", clips=[("armsUp", -1000)], talk=False)],
  med(0, -6, side=2, dist=13, h=5, push=0.2), vfx=PANTS(0, -6, 1.5) + flames([(0, 1.2, -5.4)], size=1.6, light=8) + [EMBERS((0, 5, -6), 140, 0.2), STEAM((0, 6, -6), n=6, size=3, color=SMOKE, op=0.3)])   # His pants lit up like a campfire.
S("ran", at(40), "wet", [A("bro", 1.5, -34, None, "scream", clips=[("runLeaning", -1000)], path=[{"u": 0, "pos": [1.5, -34]}, {"u": 1, "pos": [1.5, -14]}], talk=False)],
  track([1.5, 3.4, -34], [3.4, 4.6, -24], [0, 0, 20]), vfx=PANTS(1.5, -34, 0.9, follow=0) + [WATER(0.4)], crowds=SIDES(3, mood="worried", walk=0))   # He ran straight to the river
S("jumped", at(46), "wet", [A("bro", 0, -6, 0, "hollowShock", faces=[(48, "dotSmile")], talk=False)],
  med(0, -6, side=0, dist=12, ty=3.2, push=0.12, shake=IMPACT(int(secs(46, 47) * 30))), vfx=[WATER(2.6), SPLASH(0, -5.4, 14), STEAM((0, 3, -6), n=10, size=2.5, color="#f2f4f6", op=0.5)], crowds=TOWN(4, walk=0))   # and jumped in.
S("stood", at(49), "kitchen", [A("mom", MOM[0], MOM[1], -12, "deadpan", clips=[HELD("presentPlate")], talk=False)],
  med(MOM[0], MOM[1], side=-1.5, dist=11, push=0.15), vfx=[HELD_CAT(), SHARDS(-0.4, -4.4)])   # Mom just stood there, holding the cat.
S("nothing", at(56), "kitchen", [A("mom", MOM[0], MOM[1], -12, "deadpan", clips=[HELD("presentPlate")], talk=False)],
  cam([MOM[0] + 0.1, 3.1, MOM[1] + 1.4], [MOM[0] - 0.6, 3.6, MOM[1] + 7.5], push=0.04), vfx=[HELD_CAT()])   # The cat said nothing.
S("smart", at(60), "kitchen", [A("mom", MOM[0], MOM[1], -12, "dotSmile", clips=[HELD("presentPlate")], talk=False)],
  close(MOM[0], MOM[1], side=0.8, dist=8.4, ty=4.0, push=0.05), vfx=[HELD_CAT()])   # Smart cat.
S("you", at(62), "wet", [A("bro", 0, -6, 4, "smug", clips=[("handUpQuick", 64)])], close(0, -6, dist=7.6, push=0.05),
  vfx=[WATER(0.3), STEAM((0, 2.5, -6), n=8, size=1.4, color="#f2f4f6", op=0.4)], crowds=TOWN(5, walk=0.3))   # Have you ever told a lie?

story = {"audio": "audio/pants.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
