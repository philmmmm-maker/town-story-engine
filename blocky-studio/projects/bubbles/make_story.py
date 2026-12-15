"""Writes story.json for 'Hiccup Bubbles'. usage: python3 projects/bubbles/make_story.py (from the studio folder)"""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

TZ = -4.4
TABLE = props(dict(shape="box", pos=[0, 2.15, TZ], size=[7, 0.3, 3], color="#a87a48"), dict(shape="box", pos=[0, 2.32, TZ], size=[6.6, 0.05, 2.6], color="#f2e8d8"),
              *[dict(shape="box", pos=[sx, 1.0, TZ + sz], size=[0.35, 2.0, 0.35], color="#7a5632") for sx in (-3, 3) for sz in (-1.2, 1.2)],
              *[dict(shape="cyl", pos=[x, 2.4, TZ + 0.3], size=[0.85, 0.12], color="#ffffff") for x in (-1.8, 1.8)],
              dict(shape="box", pos=[0, 2.6, TZ], size=[1.6, 0.4, 1.0], color="#c86a30"))
def BUB(pos, n=1, spread=0.0, rise=3.0, size=2.4, period=70):
    return {"type": "steam", "bubble": True, "pos": list(pos), "count": n, "spread": spread, "rise": rise, "size": size, "color": "#d8f2ff", "opacity": 1.0, "period": period}
MOUTH = lambda x, z: (x + 0.9, 4.6, z + 0.8)
BRO, MOM, GP = (-1.8, -7.0), (1.8, -7.0), (1.8, -7.0)
FORK = lambda x, z: props(dict(shape="cyl", pos=[x + 0.9, 4.6, z + 1.2], size=[0.06, 1.2], color="#c8ccd4", rotX=-40))
MANUAL_SFX.update({0: [{"type": "pop", "at": 0.15}], 15: [{"type": "pop", "at": 0}], 18: [{"type": "pop", "at": 0}, {"type": "pop_b", "at": 0.4}],
                   29: [{"type": "pop", "at": 0.3}, {"type": "pop_b", "at": 0.5}, {"type": "pop_c", "at": 0.7}, {"type": "pop", "at": 0.9}],
                   34: [{"type": "riser", "at": 0}], 40: [{"type": "pop", "at": 0.6, "gain": 4}], 46: [{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -10}]})

# 0 In this town, every hiccup blows a giant bubble.   HOOK: a man hiccups, a huge bubble swells out of his mouth
S("hook", at(0), "street", [A("teacher", 0, -6, 10, "hollowShock", clips=[("handUpQuick", 3)], talk=False)],
  med(0, -6, side=1.2, dist=11, ty=4.8, h=5.0, push=0.15, shake=IMPACT(4)), vfx=[BUB((1.0, 5.0, -5.0), 1, 0, 4.5, 4.0, 80), BUB((0.5, 4.2, -5.2), 6, 3, 7, 1.4, 110)],
  crowds=TOWN(1, mood="worried", walk=0.2), sound="hit")
S("dinner", at(9), "kitchen", [A("bro", *BRO, 15, "nervous", talk=False), A("mom", *MOM, -15, "dotSmile", talk=False)],
  cam([0, 3.8, -6], [0.4, 5.0, 4.0], push=0.15), vfx=[TABLE])   # My brother got hiccups at dinner.
S("one", at(15), "kitchen", [A("bro", *BRO, 10, "hollowShock", talk=False)],
  close(BRO[0], BRO[1], side=0.8, dist=8.4, ty=5.0, h=5.0, push=0.05, shake=IMPACT(0)), vfx=[TABLE, BUB(MOUTH(*BRO), 1, 0, 3.0, 2.4, 60)])   # Hic. One bubble.
S("two", at(18), "kitchen", [A("bro", *BRO, 10, "worried", talk=False)],
  close(BRO[0], BRO[1], side=-0.8, dist=8.6, ty=5.0, h=5.0, push=0.05, shake=IMPACT(0)), vfx=[TABLE, BUB(MOUTH(*BRO), 2, 1.5, 3.0, 2.2, 60)])   # Hic. Two bubbles.
S("hold", at(21), "kitchen", [A("mom", *MOM, -10, "angryTalk", clips=[("handUpQuick", 23)], talk=False)],
  close(MOM[0], MOM[1], side=-0.6, dist=8.0, ty=4.4, push=0.08), vfx=[TABLE])   # Mom said, hold your breath.
S("held", at(26), "kitchen", [A("bro", *BRO, 4, "blank", faces=[(27, "nervous")], talk=False)],
  close(BRO[0], BRO[1], side=0.2, dist=7.4, ty=4.6, push=0.1, shake=RUMBLE(0, 40)), vfx=[TABLE])   # He held it.
S("fifty", at(29), "kitchen", [A("bro", *BRO, 10, "scream", talk=False)],
  close(BRO[0], BRO[1], side=0.6, dist=9.0, ty=5.2, h=5.2, push=0.05, shake=RUMBLE(0, 45)), vfx=[TABLE, BUB(MOUTH(*BRO), 40, 5, 7, 1.8, 50)])   # Then he hiccuped fifty times.
S("filled", at(34), "kitchen", [A("bro", *BRO, 15, "scream", talk=False), A("mom", *MOM, -15, "hollowShock", clips=[("armsUp", 35)], talk=False)],
  cam([0, 4.6, -6], [0.6, 6.0, 5.0], push=0.15), vfx=[TABLE, BUB((0, 1.5, -5), 140, 16, 9, 2.0, 90), BUB(MOUTH(*BRO), 20, 3, 6, 1.8, 50)])   # The whole kitchen filled with bubbles.
S("pop", at(40), "kitchen", [A("grandpa", *GP, -10, "smug", faces=[(42, "bigHappy")], clips=[("reachForward", 41)], talk=False)],
  close(GP[0], GP[1], side=-1.0, dist=8.6, ty=4.8, push=0.08), vfx=[TABLE, FORK(*GP), BUB((GP[0] + 1.0, 5.6, GP[1] + 2.0), 1, 0, 0.3, 2.4, 400), BUB((0, 2, -5), 40, 12, 8, 1.8, 90)])   # Grandpa popped one with his fork.
S("best", at(46), "kitchen", [A("bro", *BRO, 15, "laugh", clips=[("cheerLoop", 46)], talk=False), A("grandpa", *GP, -15, "laugh", clips=[("cheerLoop", 47)], talk=False)],
  cam([0, 4.0, -6], [0.4, 5.2, 4.4], push=0.15), vfx=[TABLE, BUB((0, 1.5, -5), 80, 14, 9, 2.0, 90)])   # Best dinner ever.
S("you", at(49), "kitchen", [A("bro", *BRO, 4, "smug", clips=[("handUpQuick", 51)])], close(BRO[0], BRO[1], dist=7.6, push=0.05), vfx=[TABLE, BUB((BRO[0] + 1.2, 3.5, BRO[1] + 0.5), 4, 3, 6, 1.6, 100)])   # What would your hiccups do?

story = {"audio": "audio/bubbles.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
