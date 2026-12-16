"""Writes story.json for 'Yawn Wind'. usage: python3 projects/yawn/make_story.py (from the studio folder)"""
import os, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

SCENES["dinner"] = dict(set="kitchen", setParams={"chairs": [], "table": None}, look="INTERIOR_NEUTRAL", lookOverrides=KITCH_L, shadow={"focus": [-4, 3, -3], "extent": 26})
DRESS["dinner"] = KITCHEN_DRESS
TZ = -4.4
def TABLE(napkins=True, pizza=True):
    it = [dict(shape="box", pos=[0, 2.15, TZ], size=[7, 0.3, 3], color="#a87a48"), dict(shape="box", pos=[0, 2.32, TZ], size=[6.6, 0.05, 2.6], color="#f2e8d8"),
          *[dict(shape="box", pos=[sx, 1.0, TZ + sz], size=[0.35, 2.0, 0.35], color="#7a5632") for sx in (-3, 3) for sz in (-1.2, 1.2)],
          dict(shape="cyl", pos=[1.8, 2.4, TZ + 0.3], size=[0.8, 0.12], color="#ffffff"), dict(shape="cyl", pos=[-1.8, 2.4, TZ + 0.3], size=[0.8, 0.12], color="#ffffff")]
    if napkins: it += [dict(shape="box", pos=[x, 2.4, TZ + 0.9], size=[0.7, 0.05, 0.7], color="#e84a5a") for x in (-2.6, -0.9, 0.9, 2.6)]
    if pizza: it += PIZZA(0, 2.45, TZ + 0.2)
    return props(*it)
def PIZZA(x, y, z, **mv): return [dict(shape="cyl", pos=[x, y, z], size=[1.0, 0.12], color="#e0a040", **mv), dict(shape="cyl", pos=[x, y + 0.07, z], size=[0.85, 0.04], color="#d8452a", **mv)]
def FLY_NAPKINS(start=0, seed=1):
    r = random.Random(seed)
    return props(*[dict(shape="box", pos=[x, 2.4 + r.random(), TZ + 0.9], size=[0.7, 0.05, 0.7], color="#e84a5a", start=start + r.randint(0, 4),
                        vel=[7 + r.random() * 4, 2 + r.random() * 3, r.random() * 4 - 2], spin=[r.randint(200, 600), r.randint(100, 500), r.randint(200, 700)]) for x in (-2.6, -0.9, 0.9, 2.6, -1.8, 1.8)])
def GUST(x, y, z, dx=1, n=320, big=1.0):
    return {"type": "embers", "count": n, "box": [5 * big, 1.6 * big, 1.6 * big], "centre": [x + dx * 2.8 * big, y, z], "rise": 0.3, "size": 0.14, "hot": "#ffffff", "cool": "#bfe2ff", "gain": 0.55, "wind": [dx * 9, 0.0]}
G, ME, BRO = (0, -6.8), (-2.6, -6.8), (2.6, -6.8)
MANUAL_SFX.update({0: [{"type": "whoosh_air", "at": 0.15, "gain": 4}, {"type": "whoosh_quick", "at": 0.3}], 21: [{"type": "whoosh_air", "at": 0.5, "gain": 3}],
                   24: [{"type": "whoosh_quick", "at": 0.0}, {"type": "pop_soft", "at": 0.2}], 29: [{"type": "whoosh_air", "at": 0.5, "gain": 3}],
                   33: [{"type": "whoosh_quick", "at": 0.0}, {"type": "pop", "at": 0.3}], 37: [{"type": "whoosh_air", "at": 0.6, "gain": 6}, {"type": "riser", "at": 0.0, "gain": -6}],
                   44: [{"type": "whoosh_air", "at": 0.0, "gain": 4}, {"type": "crowd_panic", "at": 0.1, "gain": -12}]})

# 0 In this town, when you yawn, a big gust of wind comes out.   HOOK: a boy yawns and the dinner table is blasted clean
S("hook", at(0), "dinner", [A("ash", -2.0, -6.6, 30, "scream", clips=[("armsUp", 1)], talk=False)],
  cam([0, 3.4, -5], [-1.0, 4.6, 7], push=0.08, shake=RUMBLE(6, 40)), vfx=[GUST(-1.4, 4.6, -6.0, n=420), TABLE(napkins=False, pizza=False), FLY_NAPKINS(6), props(*PIZZA(0, 2.45, TZ + 0.2, start=8, vel=[16, 4, 1], spin=[0, 720, 200]))])
S("dinner", at(13), "dinner", [A("ash", *ME, 20, "deadpan", talk=False), A("grandpa", *G, 0, "neutralTalk"), A("bro", *BRO, -20, "blank", talk=False)],
  cam([0, 3.6, -6], [0, 5.0, 8], push=0.1), vfx=[TABLE()])   # At dinner, Grandpa told his longest story ever.
S("me", at(21), "dinner", [A("ash", *ME, 15, "eyesClosedTalk", faces=[(22, "scream")], clips=[("armsUp", 22)], talk=False)],
  close(ME[0], ME[1], side=-1.0, dist=8.4, push=0.1, shake=IMPACT(14)), vfx=[GUST(ME[0] + 0.6, 4.6, ME[1] + 0.8, n=320) | {"centre": [ME[0] + 3.4, 4.6, ME[1] + 0.8]}, TABLE()])   # I yawned. Whoosh.
S("napkins", at(24), "dinner", [A("grandpa", *G, 0, "neutralTalk"), A("bro", *BRO, -20, "hollowShock", talk=False)],
  cam([0.5, 3.4, -5], [-1.0, 4.8, 7.5], push=0.05), vfx=[TABLE(napkins=False), FLY_NAPKINS(0, 3), GUST(-2.6, 3.4, -4.6, n=260)])   # All the napkins flew away.
S("bro", at(29), "dinner", [A("bro", *BRO, -15, "eyesClosedTalk", faces=[(31, "scream")], clips=[("armsUp", 31)], talk=False)],
  close(BRO[0], BRO[1], side=1.0, dist=8.4, push=0.1, shake=IMPACT(14)), vfx=[GUST(BRO[0] - 0.6, 4.6, BRO[1] + 0.8, dx=-1, n=320), TABLE(napkins=False)])   # My brother yawned. Whoosh.
S("pizza", at(33), "dinner", [A("grandpa", *G, 0, "neutralTalk", clips=[("reachForward", 35)]), A("ash", *ME, 20, "hollowShock", talk=False)],
  cam([0, 3.4, -5], [0.6, 4.8, 7.5], push=0.05), vfx=[TABLE(napkins=False, pizza=False), props(*PIZZA(0, 2.45, TZ + 0.2, start=2, vel=[-8, 3, 1], spin=[200, 900, 0])), GUST(2.2, 3.4, -4.6, dx=-1, n=260)])   # The pizza flew away.
S("gpa", at(37), "dinner", [A("grandpa", *G, 0, "neutralTalk", faces=[(39, "scream")], clips=[("armsUp", 39)])],
  med(G[0], G[1], side=0.3, dist=12, push=0.1, shake=RUMBLE(16, 40)), vfx=[GUST(G[0], 4.6, G[1] + 3.2, n=220) | {"box": [3.0, 1.0, 3], "centre": [0, 3.6, -4.2], "wind": [0, 6], "gain": 0.4}, TABLE(napkins=False, pizza=False)])   # Then Grandpa yawned at his own story.
S("mom", at(44), "dinner", [A("mom", -6, -2.6, 90, "scream", clips=[("runLeaning", -1000)], path=[{"u": 0, "pos": [-6, -2.6]}, {"u": 1, "pos": [10, -2.6]}], talk=False),
                            A("grandpa", *G, 0, "hollowShock", talk=False)],
  cam([1, 3.8, -4], [1.0, 5.0, 12], push=0.05), vfx=[TABLE(napkins=False, pizza=False), GUST(-6, 4.4, -2.6, n=260)])   # Mom flew out the window.
S("you", at(49), "dinner", [A("ash", *ME, 10, "smug", clips=[("handUpQuick", 51)])], close(ME[0], ME[1], dist=8.0, push=0.05), vfx=[TABLE(napkins=False, pizza=False)])   # Do you yawn at dinner?

story = {"audio": "audio/yawn.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
