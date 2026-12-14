"""Writes story.json for 'Brave Fire'. usage: python3 projects/brave/make_story.py (from the studio folder)"""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

def HAIR(x, z, size=1.0, follow=None):
    """a flame where the hair is"""
    v = {"type": "flame", "pos": [x, 4.7 + 0.25 * size, z + 0.2], "size": size, "light": 6}
    if follow is not None: v["follow"] = follow
    return [v]
def DOG(x, z, side=False, tongue=False):
    """a big brown block dog; faces the camera (+z), or +x when side=True"""
    def P(dx, y, dz, sx, sy, sz, col, **k):
        if side: dx, dz, sx, sz = dz, -dx, sz, sx
        return dict(shape="box", pos=[x + dx, y, z + dz], size=[sx, sy, sz], color=col, **k)
    b, d, k = "#8a5a32", "#5a3a20", "#1a1410"
    it = [P(0, 1.7, -0.4, 1.5, 1.3, 2.6, b), P(0, 2.7, 1.1, 1.3, 1.2, 1.2, b), P(0, 2.45, 1.85, 0.7, 0.55, 0.5, "#c8a070"),
          P(0, 2.65, 2.12, 0.3, 0.22, 0.06, k), P(-0.35, 3.0, 1.72, 0.16, 0.18, 0.04, k), P(0.35, 3.0, 1.72, 0.16, 0.18, 0.04, k),
          P(-0.72, 2.9, 1.0, 0.18, 0.9, 0.5, d), P(0.72, 2.9, 1.0, 0.18, 0.9, 0.5, d), P(0, 2.5, -1.8, 0.2, 0.9, 0.2, b)]
    it += [P(sx * 0.5, 0.55, sz * 0.9, 0.38, 1.1, 0.38, b) for sx in (-1, 1) for sz in (-1, 0.9)]
    if tongue: it.append(P(0, 2.05, 2.15, 0.32, 0.5, 0.12, "#e86a8a"))
    return props(*it)
SPIDERS = lambda x, z: props(*[it for dx, dz in ((-0.8, 0.4), (0.5, 0.9), (1.2, -0.2), (-0.2, 1.4)) for it in
                               (dict(shape="box", pos=[x + dx, 0.18, z + dz], size=[0.32, 0.22, 0.32], color="#141216"),
                                dict(shape="box", pos=[x + dx, 0.1, z + dz], size=[0.7, 0.05, 0.06], color="#141216", rotY=30),
                                dict(shape="box", pos=[x + dx, 0.1, z + dz], size=[0.7, 0.05, 0.06], color="#141216", rotY=-30))])
CONE = lambda x, z: props(dict(shape="cyl", pos=[x, 0.06, z], size=[0.9, 0.08], color="#f08aa8"), dict(shape="cyl", pos=[x + 0.7, 0.2, z + 0.2], size=[0.3, 0.9, 0.04], color="#d8a050", rotZ=80))
def secs(a, b): return W[b]["t"] - W[a]["t"]
MANUAL_SFX.update({0: [{"type": "fire", "at": 0, "dur": "shot"}], 27: [{"type": "riser_fear", "at": 0, "lead": 0.2}], 37: [{"type": "pop_soft", "at": 0}],
                   54: [{"type": "whoosh_air", "at": 0}], 55: [{"type": "fire", "at": 0, "dur": "shot", "gain": 3}, {"type": "crowd_cheer", "at": 0.3, "dur": "shot", "gain": -8}],
                   62: [{"type": "pop", "at": secs(62, 65)}]})
GIRL, DOGP = (2.6, -6.4), (-1.6, -7.0)

# 0 In this town, when you're brave, your hair catches fire.   HOOK: a kid with a blazing head, the street cheering
S("hook", at(0), "street", [A("ash", 0, -6, 0, "bigHappy", clips=[("cheerLoop", 0)], talk=False)],
  close(0, -6, side=0, dist=10, ty=4.9, push=0.1, shake=IMPACT(0)), vfx=HAIR(0, -6, 1.4) + [EMBERS((0, 8, -8), 140, 0.2)], crowds=TOWN(1, cheer=0.7, mood="cheer", walk=0), sound="hit")
S("brave", at(10), "street", [A("ash", 0, -6, 10, "smug", clips=[("handUpQuick", 12)])], close(0, -6, side=-1.4, ty=4.8, push=0.05), vfx=HAIR(0, -6, 0.9), crowds=TOWN(2, walk=0.3))   # Not hurting fire. Brave fire.
S("spark", at(15), "street", [A("bro", 0, -6, 0, "worried")], close(0, -6, side=1.4, push=0.05), vfx=[STEAM((0, 6.0, -6), n=4, size=0.8, color="#8a8a90", op=0.4)], crowds=TOWN(3, walk=0.3))   # My brother has never even had a spark.
S("scared", at(23), "street", [A("bro", 0, -6, 0, "hollowShock", clips=[("armsUp", 24)], talk=False)], med(0, -6, side=2, push=0.15), crowds=TOWN(4, walk=0.3))   # He's scared of everything.
S("spiders", at(27), "street", [A("bro", 0, -6.4, 10, "scream", clips=[HELD("armsUp")], talk=False)], cam([0.2, 1.4, -5.0], [1.2, 2.2, 1.2], push=0.05), vfx=[SPIDERS(0, -4.8)], crowds=TOWN(5, walk=0.3))   # Spiders.
S("dark", at(28), "night", [A("bro", 0, -6, 0, "nervous", talk=False)], close(0, -6, side=-1.2, push=0.05))   # The dark.
S("dog", at(30), "street", [A("grandpa", 1.8, -7.4, -10, "bigHappy", talk=False), A("bro", -3.4, -5.2, 30, "hollowShock", talk=False)],
  cam([-0.4, 3.2, -6.4], [0.2, 4.2, 6.5], push=0.12), vfx=[DOG(-0.6, -7.2)], crowds=TOWN(6, walk=0.3))   # Grandpa's dog.
S("dropped", at(32), "street", [A("girl", GIRL[0], GIRL[1], -35, "hollowShock", faces=[(37, "scream")], clips=[("reachForward", 37)], talk=False)],
  cam([1.4, 3.0, -6.6], [2.2, 4.0, 5.5], push=0.12), vfx=[CONE(1.4, -4.8), DOG(DOGP[0] - 1.0, DOGP[1], side=True)], crowds=TOWN(7, walk=0.3))   # Then yesterday, a little girl dropped her ice cream
S("front", at(41), "street", [], cam([DOGP[0], 2.6, DOGP[1]], [DOGP[0] + 4.5, 3.2, DOGP[1] + 6], push=0.05, shake=RUMBLE(0, 30)), vfx=[DOG(DOGP[0], DOGP[1], side=True), CONE(1.4, -4.8)], crowds=TOWN(8, walk=0))   # right in front of that dog.
S("stepped", at(47), "street", [A("bro", 0.4, -6.4, -10, "angryFrown", clips=[("walk", -1000), ("reachForward", 50)], path=[{"u": 0, "pos": [-0.4, -2.8]}, {"u": 1, "pos": [0.4, -6.4]}], talk=False),
                                A("girl", GIRL[0] + 0.6, GIRL[1] - 0.6, -40, "worried", talk=False)],
  cam([0.2, 3.4, -6.8], [0.6, 4.4, 6.0], push=0.1), vfx=[DOG(DOGP[0] - 1.2, DOGP[1], side=True), CONE(1.6, -5.0)], crowds=TOWN(9, walk=0))   # My brother stepped in front of her.
S("whoosh", at(54), "street", [A("bro", 0, -6, 0, "hollowShock", talk=False)], close(0, -6, side=0, dist=9, ty=5.0, push=0.04, shake=IMPACT(0)), vfx=HAIR(0, -6, 1.3), crowds=TOWN(10, walk=0))   # Whoosh.
S("torch", at(55), "street", [A("bro", 0, -6, 0, "angryFrown", faces=[(59, "bigHappy")], clips=[("castUpBoth", 56)], talk=False)],
  cam([0, 4.4, -6], [1.2, 2.2, 6.5], push=0.15), vfx=HAIR(0, -6, 2.0) + [EMBERS((0, 9, -6), 180, 0.22)], crowds=TOWN(11, cheer=0.8, mood="cheer", walk=0))   # His hair lit up like a torch.
S("licked", at(62), "street", [A("bro", 0.9, -6.2, -25, "laugh", talk=False)], cam([-0.2, 3.2, -6.6], [0.4, 4.0, 5.0], push=0.1), vfx=[DOG(-1.6, -7.0, side=True, tongue=True)] + HAIR(0.9, -6.2, 0.7), crowds=TOWN(12, walk=0))   # The dog just licked him.
S("you", at(67), "street", [A("bro", 0, -6, 4, "smug", clips=[("handUpQuick", 69)])], close(0, -6, dist=7.8, ty=4.9, push=0.05), vfx=HAIR(0, -6, 0.6), crowds=TOWN(13, walk=0.3))   # What would make your hair catch fire?

story = {"audio": "audio/brave.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
