"""Writes story.json for 'Angry Hands'. usage: python3 projects/angry_hands/make_story.py (from the studio folder)"""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

COLD_L = {"post": NIGHT_POST, "lights": {"hemi": {"sky": "#6a7aa8", "ground": "#1a2030", "intensity": 1.5}, "key": {"color": "#d8e4ff", "intensity": 2.4, "from": [0.35, 0.6, 0.8], "shadow": True}}}
NSH = {"focus": [0, 0, -8], "extent": 44}
SCENES.update({
    "cold":   dict(set="fireStreet", setParams={"houses": {"lit": 0.0}, "flames": False}, look="NIGHT_EMBER", lookOverrides=COLD_L, shadow=NSH),
    "warm":   dict(set="fireStreet", setParams={"houses": {"lit": 0.85}}, look="NIGHT_EMBER", lookOverrides=NIGHT_L, shadow=NSH),
})
DRESS.update({"cold": STREET_DRESS, "warm": STREET_DRESS})

def HANDS(x, z, up=True, size=0.9, follow=None):
    """a flame on each hand: arms up (castUpBoth) or down by the sides"""
    dx, y = (2.05, 5.9) if up else (1.45, 2.0)
    out = []
    for s in (-1, 1):
        v = {"type": "flame", "pos": [x + s * dx, y, z + 0.7], "size": size, "light": 6}
        if follow is not None: v["follow"] = follow
        out.append(v)
    return out
BREATH = lambda x, z: STEAM((x, 4.6, z + 0.8), n=6, size=1.2, color="#f2efe9", op=0.3)
SHOES = lambda x, y, z: props(dict(shape="box", pos=[x, y, z], size=[0.9, 0.5, 1.5], color="#f2f0ee"), dict(shape="box", pos=[x + 1.0, y, z], size=[0.9, 0.5, 1.5], color="#f2f0ee"))
GREEN_HW = props(dict(shape="box", pos=[-1.6, 2.95, -3], size=[1.6, 0.05, 2.1], color="#3ac04a", rotY=12), dict(shape="box", pos=[-1.3, 2.97, -3.2], size=[1.6, 0.05, 2.1], color="#2fa83c", rotY=-8),
                 dict(shape="box", pos=[-1.6, 1.4, -3], size=[4, 2.8, 2.6], color="#a87a48"))
TOY = props(dict(shape="box", pos=[0.9, 0.35, -3.2], size=[1.0, 0.7, 1.0], color="#d83a3a", rotY=30), dict(shape="box", pos=[0.9, 0.9, -3.2], size=[0.5, 0.4, 0.5], color="#3a6ad8"))
CARDS = props(*barrel(1.6, -5.2), dict(shape="box", pos=[1.6, 1.86, -5.2], size=[2.2, 0.08, 2.2], color="#7a5a3c"),
              *[dict(shape="box", pos=[1.0 + k * 0.45, 1.93, -4.9 - (k % 2) * 0.3], size=[0.42, 0.04, 0.62], color="#f4f2ee" if k % 2 else "#e04040", rotY=k * 17) for k in range(5)])
COOKIE = lambda x, y, z: props(dict(shape="cyl", pos=[x, y, z], size=[0.55, 0.16], color="#b07a3c", rotX=90), dict(shape="box", pos=[x + 0.1, y + 0.1, z + 0.1], size=[0.14, 0.14, 0.06], color="#3a2418"),
                               dict(shape="box", pos=[x - 0.2, y - 0.15, z + 0.1], size=[0.14, 0.14, 0.06], color="#3a2418"))
JAR = props(dict(shape="cyl", pos=[-4.6, 9.2, -10.2], size=[0.7, 1.4], color="#c8dce8"), dict(shape="cyl", pos=[-4.6, 10.0, -10.2], size=[0.75, 0.2], color="#c8382c"),
            dict(shape="box", pos=[-4.6, 8.4, -10.4], size=[3, 0.2, 1], color="#6a4a30"))
MANUAL_SFX.update({0: [{"type": "fire", "at": 0, "dur": "shot", "gain": 2}], 68: [{"type": "hiss", "at": 0}], 105: [{"type": "pop_soft", "at": 0}],
                   129: [{"type": "riser_burst", "at": 0, "lead": 1.0}], 146: [{"type": "crowd_cheer", "at": 0, "dur": "shot"}]})

# 0 In this world, when you get angry, your hands catch fire.   HOOK: Ash raging, both hands on fire
S("hook", at(0), "dusk", [A("ash", 0, -6, 0, "grittedAngry", clips=[("castUpBoth", 0)], talk=False)],
  close(0, -6, side=0, dist=10, ty=4.6, push=0.1, shake=IMPACT(0)), vfx=HANDS(0, -6) + [EMBERS((0, 8, -8), 160, 0.2)], crowds=TOWN(1, mood="worried", walk=0), sound="hit")
S("kitchen", at(11), "kitchen", [A("mom", -5, -2, 25, "scream", faces=[(17, "hollowShock")], clips=[("armsUp", 13)], talk=False)],
  cam([-3, 4.2, -3], [4, 4.8, 7], push=0.12), vfx=flames([(-1.5, 2.9, -4.5), (0.5, 2.9, -4.2)], size=2.0, light=6) + [props(*DINNER(-0.5, -4.4, dish=False))])   # one bad mood can burn down a kitchen
S("calm", at(21), "street", [A("teacher", -1.6, -6, 25, "happyArcs"), A("grandpa", 1.6, -6, -25, "dotSmile")], med(0, -6, side=0, push=0.2), crowds=TOWN(2, mood="calm"))   # So everyone in my town stays calm.
S("count", at(28), "street", [A("grandpa", 0, -6, 5, "eyesClosedTalk", faces=[(32, "dotSmile")], clips=[("handUpQuick", 29)])], close(0, -6, push=0.15), crowds=TOWN(3))   # Grandpa counts to ten
S("teacher", at(36), "plaza", [A("teacher", -1.8, 0, 20, "bigHappy", faces=[(39, "dotSmile")], clips=[("presentPlate", 38)]), A("ash", 1.8, 0, -25, "blank", talk=False)],
  med(0, 0, side=0, push=0.2), vfx=[props(dict(shape="box", pos=[-0.4, 3.3, 0.9], size=[1.4, 1.8, 0.06], color="#f4f2ee"), dict(shape="box", pos=[-0.4, 3.5, 0.95], size=[0.7, 0.9, 0.04], color="#d83030"))])   # Teachers smile, even when we fail.
S("me", at(42), "street", [A("ash", 0, -6, 8, "smug", faces=[(46, "happyArcs")])], med(0, -6, whip=-9, push=0.22), crowds=TOWN(4), sound="whoosh")   # And me? I'm the calmest kid who ever lived.
S("shoes", at(51), "kitchen", [A("bro", -4, -3, 20, "laugh", clips=[HELD("presentPlate")], talk=False)], cam([-3.5, 3.6, -3], [3, 4.0, 6], push=0.15), vfx=[SHOES(-2.7, 3.0, -1.9)])   # My little brother hides my shoes.
S("smile1", at(57), "street", [A("ash", 0, -6, 8, "dotSmile", talk=False)], close(0, -6, push=0.1), crowds=TOWN(5))   # I just smile.
S("paint", at(60), "kitchen", [A("bro", -4.4, -3.4, 30, "smug", faces=[(62, "laugh")], clips=[("reachForward", 61)], talk=False)], cam([-2.8, 3.4, -3], [3.6, 4.2, 6], push=0.15), vfx=[GREEN_HW])   # He paints my homework green.
S("smile2", at(65), "street", [A("ash", 0, -6, 8, "dotSmile", faces=[(67, "nervous")], talk=False)], close(0, -6, side=-1.6, push=0.1), crowds=TOWN(5))   # I just smile.
S("winter", at(68), "cold", [], wide(0, -12, side=5, dist=26, h=6, push=0.2), vfx=[STEAM((-7.6, 2.6, -4 - 16 * k), n=6, size=3, color="#9a9aa4", op=0.35) for k in range(3)], crowds=TOWN(6, mood="worried", walk=0.2))   # Then winter came, and one freezing night,
S("out", at(75), "cold", [A("grandpa", 0, -6, 10, "hollowShock", faces=[(80, "worried")], talk=False)], med(0, -6, side=-3, push=0.2), vfx=[STEAM((-7.6, 2.6, -4), n=6, size=2.4, color="#9a9aa4", op=0.35), BREATH(0, -6)], crowds=TOWN(6, mood="worried", walk=0))   # every fire in town went out at once.
S("bowl", at(83), "cold", [], cam([-7.6, 2.4, -4], [-3.2, 4.2, 3], push=0.1), vfx=[STEAM((-7.6, 2.6, -4), n=8, size=2.2, color="#9a9aa4", op=0.4)], dress=False)   # The bowls went cold.
S("dark", at(87), "cold", [], cam([-17, 6, -30], [4, 6, 2], push=0.1))   # The houses went dark.
S("shiver", at(91), "cold", [A("ash", -1.6, -6, 20, "nervous", faces=[(95, "worried")], talk=False), A("mom", 1.6, -6, -20, "worried")],
  med(0, -6, side=0, push=0.2, shake=[{"f0": 0, "f1": 80, "ampDeg": [0.1, 0.1], "mode": "alt"}]), vfx=[BREATH(-1.6, -6), BREATH(1.6, -6)], crowds=TOWN(7, mood="worried", walk=0))   # We were all shivering in the street.
S("someone", at(98), "cold", [A("grandpa", -1.6, -6, 25, "angryTalk", faces=[(102, "nervous")]), A("teacher", 1.6, -6, -25, "worried")], med(0, -6, side=0, push=0.2), crowds=TOWN(8, mood="worried", walk=0))   # Someone had to get angry, and fast.
S("toy", at(105), "cold", [A("mom", 0, -3, 10, "scream", clips=[("armsUp", 106)], talk=False)], med(0, -3, push=0.15, shake=IMPACT(0)), vfx=[TOY])   # Mom stepped on a toy.
S("nothing1", at(110), "cold", [A("mom", 0, -3, 10, "deadpan", clips=[HELD("armsUp")], talk=False)], close(0, -3, push=0.05))   # Nothing.
S("cards", at(111), "cold", [A("grandpa", -0.6, -6.6, 25, "angryFrown", clips=[("castUpBoth", 112)], talk=False)], cam([0.6, 3.2, -5.6], [2.6, 5.2, 3.4], push=0.12), vfx=[CARDS])   # Grandpa lost at cards.
S("nothing2", at(115), "cold", [A("grandpa", -0.6, -6.6, 25, "deadpan", clips=[HELD("castUpBoth")], talk=False)], close(-0.6, -6.6, push=0.05), vfx=[CARDS])   # Nothing.
S("cookie", at(116), "cold", [A("bro", 0, -6, 0, "smug", faces=[(119, "laugh")], clips=[HELD("presentPlate")], talk=False)], close(0, -6, ty=4.0, push=0.1), vfx=[COOKIE(0.35, 3.3, -4.6)], sound="whoosh")   # Then my brother ate my last cookie,
S("slowly", at(123), "cold", [A("ash", 0, -6, 4, "blank", faces=[(125, "angryFrown"), (128, "grittedAngry")], talk=False)], close(0, -6, push=0.18, shake=RUMBLE(fr(126) - fr(123), 30)))   # right in front of me, slowly.
S("torches", at(129), "cold", [A("ash", 0, -6, 0, "grittedAngry", clips=[("castUpBoth", 129)], talk=False)],
  cam([0, 4.6, -6], [0, 4.4, 5.5], push=0.1, shake=IMPACT(0)), vfx=HANDS(0, -6, size=1.2) + [EMBERS((0, 8, -8), 220, 0.25)], sound="hit")   # My hands lit up like torches.
S("run", at(135), "cold", [A("ash", 1.5, -34, None, "grittedAngry", clips=[("runLeaning", -1000), ("castUpBoth", 135)], path=[{"u": 0, "pos": [1.5, -34]}, {"u": 1, "pos": [1.5, -14]}], talk=False)],
  track([1.5, 3.6, -34], [3.0, 4.6, -24], [0, 0, 20]), vfx=HANDS(1.5, -34, follow=0), crowds=SIDES(9, mood="worried", walk=0))   # I ran down the street
S("lit", at(140), "warm", [A("ash", -4.6, -6, -60, "bigHappy", clips=[("castForward", 141)], talk=False)], cam([-6, 3.4, -6], [2.5, 4.4, 4], push=0.15), vfx=HANDS(-4.6, -6, up=False) + [EMBERS((-7.6, 6, -10), 120, 0.2)])   # and lit every fire in town.
S("cheer", at(146), "warm", [A("ash", 0, -6, 0, "laugh", clips=[("cheerLoop", 146)], talk=False)], med(0, -6, side=0, dist=14, push=0.2), vfx=[EMBERS((0, 10, -14), 200, 0.2)], crowds=TOWN(10, cheer=0.9, mood="cheer", walk=0))   # Everyone cheered.
S("hide", at(148), "kitchen", [A("mom", -4.6, -3.6, 15, "smug", faces=[(152, "happyArcs")], clips=[("pointUp", 150)]), A("bro", -1.4, -3.4, -15, "laugh", talk=False)],
  cam([-3, 5.2, -4], [2.6, 5.2, 7], push=0.12), vfx=[JAR])   # Now every winter, they hide my cookies.
S("you", at(155), "warm", [A("ash", 0, -6, 4, "smug", clips=[("handUpQuick", 156)])], close(0, -6, dist=7.6, push=0.12), vfx=[{"type": "flame", "pos": [1.2, 5.3, -5.0], "size": 0.7, "light": 4}])   # What would make you that angry?

story = {"audio": "audio/angry_hands.wav", "names": ["Ash", "Mom", "Grandpa"], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
