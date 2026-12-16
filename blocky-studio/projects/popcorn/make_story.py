"""Writes story.json for 'Popcorn Ears'. usage: python3 projects/popcorn/make_story.py (from the studio folder)"""
import os, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

TZ = -4.4
TABLE = props(dict(shape="box", pos=[0, 2.15, TZ], size=[7, 0.3, 3], color="#a87a48"), dict(shape="box", pos=[0, 2.32, TZ], size=[6.6, 0.05, 2.6], color="#f2e8d8"),
              *[dict(shape="box", pos=[sx, 1.0, TZ + sz], size=[0.35, 2.0, 0.35], color="#7a5632") for sx in (-3, 3) for sz in (-1.2, 1.2)])
def POP(x, z, n=40, w=2.4, rise=3.0):
    """popcorn bursting up out of a head at (x, z)"""
    return {"type": "embers", "count": n, "box": [w, 3.5, w], "centre": [x, 6.4, z], "rise": rise, "size": 0.42, "hot": "#fffdf0", "cool": "#ffe08a", "gain": 0.8, "wind": [0.6, 0.3]}
def PILE(cx, cz, n=60, r=3.0, seed=1):
    """popcorn lying on the floor and table"""
    rnd = random.Random(seed)
    return props(*[dict(shape="box", pos=[cx + rnd.uniform(-r, r), 0.12 + rnd.random() * 0.1, cz + rnd.uniform(-r, r)], size=[0.28, 0.24, 0.28], color=rnd.choice(["#fff8e0", "#ffeeb0", "#fff3c8"]),
                        rotY=rnd.uniform(0, 90), rotX=rnd.uniform(0, 40)) for _ in range(n)])
ICECREAM = lambda x, z: props(dict(shape="cyl", pos=[x - 0.9, 3.9, z + 1.2], size=[0.22, 0.9, 0.05], color="#d8a050"), dict(shape="cyl", pos=[x - 0.9, 4.5, z + 1.2], size=[0.32, 0.4], color="#ff9ac0"))
BRO, MOM, GP = (-1.8, -7.0), (1.8, -7.0), (0.0, -6.4)
MANUAL_SFX.update({0: [{"type": "pop", "at": 0.3}, {"type": "pop_b", "at": 0.45}, {"type": "pop_c", "at": 0.6}, {"type": "pop", "at": 0.8}, {"type": "pop_b", "at": 1.0}],
                   22: [{"type": "pop", "at": 0.05, "gain": 3}], 23: [{"type": "pop_b", "at": 0.05, "gain": 3}],
                   30: [{"type": "pop", "at": 0}, {"type": "pop_b", "at": 0.15}, {"type": "pop_c", "at": 0.3}, {"type": "pop", "at": 0.45}, {"type": "pop_b", "at": 0.6}, {"type": "pop_c", "at": 0.75}, {"type": "crowd_cheer", "at": 0.2, "dur": "shot", "gain": -12}],
                   32: [{"type": "pop_soft", "at": 0.4}, {"type": "pop_soft", "at": 0.8}], 41: [{"type": "pop", "at": 0.5}]})

# 0 In this town, when you get excited, popcorn pops out of your ears.   HOOK: a kid jumps with joy and popcorn bursts out of his head
S("hook", at(0), "street", [A("ash", 0, -6, 10, "bigHappy", clips=[("armsUp", 0)], talk=False)],
  med(0, -6, side=1.2, dist=11, ty=5.0, h=5.0, push=0.18, shake=IMPACT(8)), vfx=[POP(0, -6, 80, 3.0), PILE(0, -5, 30, 2.5, 3)], crowds=TOWN(1, walk=0.3))
S("movies", at(13), "kitchen", [A("bro", *BRO, 15, "blank", faces=[(18, "bigHappy")], talk=False), A("mom", *MOM, -15, "dotSmile", clips=[("handUpQuick", 18)], talk=False)],
  cam([0, 3.8, -6], [0.4, 5.0, 4.0], push=0.15), vfx=[TABLE])   # My brother heard we were going to the movies.
S("pop1", at(22), "kitchen", [A("bro", *BRO, 10, "hollowShock", talk=False)], close(BRO[0], BRO[1], side=0.8, dist=8.4, ty=5.2, push=0.1, shake=IMPACT(0)), vfx=[TABLE, POP(BRO[0], BRO[1], 6, 1.4)])   # Pop.
S("pop2", at(23), "kitchen", [A("bro", *BRO, 10, "bigHappy", talk=False)], close(BRO[0], BRO[1], side=-0.8, dist=8.4, ty=5.2, push=0.1, shake=IMPACT(0)), vfx=[TABLE, POP(BRO[0], BRO[1], 14, 1.8)])   # Pop.
S("icecream", at(24), "kitchen", [A("mom", *MOM, -10, "bigHappy", clips=[("reachForward", 26)], talk=False)], close(MOM[0], MOM[1], side=-0.8, dist=8.4, ty=4.6, push=0.08), vfx=[TABLE, ICECREAM(*MOM)])   # Then Mom said, ice cream too.
S("everywhere", at(30), "kitchen", [A("bro", *BRO, 15, "laugh", clips=[("armsUp", 30)], talk=False), A("mom", *MOM, -15, "hollowShock", talk=False)],
  cam([0, 4.8, -6], [0.6, 6.0, 5.0], push=0.12, shake=RUMBLE(0, 40)), vfx=[TABLE, POP(BRO[0], BRO[1], 220, 6.0, 5.0), PILE(0, -5, 90, 5.0, 4)])   # Popcorn everywhere.
S("grandpa", at(32), "kitchen", [A("grandpa", *GP, 0, "bigHappy", faces=[(34, "smug")], clips=[("handUpQuick", 33)], talk=False)],
  med(GP[0], GP[1], side=0.8, dist=10.0, push=0.1), vfx=[PILE(GP[0], GP[1] + 1, 80, 3.5, 5)])   # Grandpa ate it all.
S("snacks", at(36), "kitchen", [A("bro", *BRO, 15, "deadpan", talk=False), A("mom", *MOM, -15, "smug", talk=False)], cam([0, 3.8, -6], [0.4, 5.0, 4.0], push=0.1), vfx=[TABLE])   # We never even bought snacks.
S("you", at(41), "kitchen", [A("bro", *BRO, 4, "smug", clips=[("handUpQuick", 43)])], close(BRO[0], BRO[1], dist=7.8, ty=5.0, push=0.05), vfx=[TABLE, POP(BRO[0], BRO[1], 10, 1.8)])   # What makes you pop?

story = {"audio": "audio/popcorn.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
