"""Writes story.json for 'Cold Shoulder'. usage: python3 projects/cold/make_story.py (from the studio folder)"""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

ICE_C = "#9fdcff"
def ICE(x, z, yaw=0, arm=False, appear=None, side=1):
    a = math.radians(yaw); ox, oz = side * 1.05 * math.cos(a), side * 1.05 * math.sin(a)
    k = {} if appear is None else {"appear": appear}
    it = [dict(shape="box", pos=[x + ox, 4.15, z + oz], size=[1.25, 1.15, 1.25], color=ICE_C, glow=0.5, rotY=yaw, **k)]
    if arm: it.append(dict(shape="box", pos=[x + ox * 1.05, 2.9, z + oz * 1.05], size=[1.1, 2.2, 1.1], color=ICE_C, glow=0.5, rotY=yaw, **k))
    return props(*it)
def FROST(x, z, n=160): return {"type": "embers", "count": n, "box": [3, 3, 3], "centre": [x, 4.0, z], "rise": 0.4, "size": 0.12, "hot": "#ffffff", "cool": "#bfe8ff", "gain": 0.7, "wind": [0.2, 0.1]}
def SNOWMAN(x, z):
    return props(dict(shape="cyl", pos=[x, 1.6, z], size=[2.0, 3.2], color="#f4f8ff"), dict(shape="cyl", pos=[x, 4.0, z], size=[1.5, 1.8], color="#f4f8ff"),
                 dict(shape="cyl", pos=[x, 5.6, z], size=[1.05, 1.5], color="#f4f8ff"), dict(shape="cyl", pos=[x, 5.6, z + 1.3], size=[0.14, 1.0], color="#ff8a2a", rotX=90),
                 dict(shape="box", pos=[x - 0.35, 5.95, z + 1.0], size=[0.18, 0.18, 0.1], color="#1a1a1e"), dict(shape="box", pos=[x + 0.35, 5.95, z + 1.0], size=[0.18, 0.18, 0.1], color="#1a1a1e"),
                 dict(shape="cyl", pos=[x, 6.6, z], size=[0.9, 0.9], color="#2a2a30"), dict(shape="cyl", pos=[x, 6.2, z], size=[1.3, 0.12], color="#2a2a30"),
                 dict(shape="box", pos=[x, 4.9, z + 0.4], size=[2.4, 0.4, 2.2], color="#d8382c"))
B_ = (0.0, -6.4)
MANUAL_SFX.update({0: [{"type": "hiss", "at": 0.3}, {"type": "pop", "at": 0.35, "gain": 4}], 18: [{"type": "hiss", "at": 0.0}, {"type": "pop", "at": 0.02, "gain": 6}],
                   25: [{"type": "hiss", "at": 0.0}, {"type": "pop", "at": 0.02, "gain": 6}], 39: [{"type": "riser", "at": 0.0, "gain": -6}, {"type": "bell_pop", "at": 0.5}],
                   44: [{"type": "crowd_cheer", "at": 0.3, "dur": "shot", "gain": -12}]})

# 0 In this town, when you ignore someone, your shoulder turns to ice.   HOOK: a boy turns his back on his brother and his shoulder freezes
S("hook", at(0), "street", [A("ash", -2.2, -6, 25, "neutralTalk", clips=[("wave", 1)], talk=False), A("bro", 2.2, -6, 0, "smug", faces=[(8, "hollowShock")], talk=False)],
  cam([0, 4.2, -6], [0.5, 4.6, 7.5], push=0.12, shake=IMPACT(10)), vfx=[ICE(2.2, -6, 0, appear=10), FROST(3.2, -6)], crowds=TOWN(2, walk=0.3))
S("breakfast", at(12), "kitchen", [A("ash", -2.2, -6.6, 25, "bigHappy", clips=[("wave", 13)], talk=False), A("bro", 2.2, -6.6, 50, "deadpan", talk=False)],
  cam([0, 4.0, -6.6], [0.6, 4.8, 6.5], push=0.08))   # At breakfast, my brother ignored me.
S("crack1", at(18), "kitchen", [A("bro", *B_, 0, "hollowShock", talk=False)], close(*B_, side=0.6, dist=8.6, push=0.15, shake=IMPACT(0)), vfx=[ICE(*B_, 0), FROST(B_[0] + 1, B_[1])])   # Crack. Ice shoulder.
S("mom", at(21), "kitchen", [A("mom", -2.2, -6.6, 25, "neutralTalk"), A("bro", 2.2, -6.6, 25, "deadpan", talk=False)],
  cam([0, 4.0, -6.6], [0.6, 4.8, 6.5], push=0.08), vfx=[ICE(2.2, -6.6, 25)])   # Then he ignored Mom.
S("crack2", at(25), "kitchen", [A("bro", *B_, 0, "scream", talk=False)], close(*B_, side=0.6, dist=9.4, ty=4.2, push=0.12, shake=IMPACT(0)), vfx=[ICE(*B_, 0, arm=True), FROST(B_[0] + 1, B_[1])])   # Crack. Ice arm.
S("grandma", at(28), "street", [A("grandma", -2.2, -6, 25, "happyArcs", clips=[("reachForward", 30)], talk=False), A("bro", 2.2, -6, 25, "deadpan", faces=[(36, "smug")], talk=False)],
  cam([0, 4.0, -6], [0.6, 4.8, 7.5], push=0.08), vfx=[ICE(2.2, -6, 25, arm=True)], crowds=TOWN(3, walk=0.2))   # Then Grandma asked for a hug, and he ignored her too.
S("snowman", at(39), "street", [A("grandma", -2.4, -6, 25, "hollowShock", talk=False)],
  cam([0.8, 4.2, -6], [0.2, 5.0, 8.5], push=0.1, shake=IMPACT(0)), vfx=[SNOWMAN(2.0, -6), FROST(2.0, -6, 300)], crowds=TOWN(3, walk=0.2, mood="stunned"))   # He turned into a snowman.
S("morning", at(44), "street", [A("bro", 0, -6, 0, "bigHappy", clips=[("wave", 45)]), A("mom", -3.2, -7.5, 20, "laugh", talk=False), A("grandma", 3.2, -7.5, -20, "bigHappy", talk=False)],
  cam([0, 4.0, -6.5], [0.4, 4.8, 8], push=0.08), crowds=TOWN(4, walk=0.4, cheer=0.6))   # Now he says good morning to everyone.
S("you", at(51), "street", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 52)])], close(0, -6, dist=8.0, push=0.05), crowds=TOWN(3, walk=0.3))   # Is someone ignoring you?

story = {"audio": "audio/cold.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
