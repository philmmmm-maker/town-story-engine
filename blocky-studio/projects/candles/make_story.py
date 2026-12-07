"""Writes story.json for 'One Hundred Candles'. usage: python3 projects/candles/make_story.py (from the studio folder)"""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

PARTY_L = {"lights": {"hemi": {"sky": "#e6d2c2", "ground": "#7a5a4a", "intensity": 1.2}, "key": {"color": "#ffd6a8", "intensity": 2.0, "from": [-0.55, 0.6, 0.6], "shadow": True}}}
SCENES["party"] = dict(set="kitchen", setParams={"chairs": [], "table": None}, look="INTERIOR_NEUTRAL", lookOverrides=PARTY_L, shadow={"focus": [0, 3, -4], "extent": 26})
DRESS["party"] = KITCHEN_DRESS
TZ = -4.4                                   # table centre (z); the table top is at y 2.3
CX = -1.7                                   # the cake sits left of centre so people behind the table stay in view

def TABLE(): return props(dict(shape="box", pos=[0, 2.15, TZ], size=[7, 0.3, 3], color="#a87a48"), dict(shape="box", pos=[0, 2.32, TZ], size=[6.6, 0.05, 2.6], color="#f2e8f0"),
                          *[dict(shape="box", pos=[sx, 1.0, TZ + sz], size=[0.35, 2.0, 0.35], color="#7a5632") for sx in (-3, 3) for sz in (-1.2, 1.2)])
def CAKE(x, y, z, r=1.25, n=14, big=False):
    """a two-layer pink cake with a ring of candles; returns (props, candle tip positions)"""
    it = [dict(shape="cyl", pos=[x, y + 0.45, z], size=[r, 0.9], color="#f4c8d8"), dict(shape="cyl", pos=[x, y + 0.92, z], size=[r + 0.04, 0.08], color="#fff4f8"),
          dict(shape="cyl", pos=[x, y + 1.3, z], size=[r * 0.72, 0.7], color="#f8d8e4"), dict(shape="cyl", pos=[x, y + 1.66, z], size=[r * 0.74, 0.07], color="#fff4f8"),
          dict(shape="cyl", pos=[x, y + 0.04, z], size=[r + 0.3, 0.08], color="#e8e8ec")]
    tips = []
    for k in range(n):
        a = 2 * math.pi * k / n; rr = r * (0.82 if k % 2 else 0.5)
        cx, cz = x + rr * math.cos(a), z + rr * math.sin(a)
        cy = y + (0.96 if k % 2 else 1.7)
        it.append(dict(shape="cyl", pos=[cx, cy + 0.28, cz], size=[0.06, 0.56], color=("#5aa0e8", "#f0c030", "#e8508a")[k % 3]))
        tips.append([cx, cy + 0.66, cz])
    return props(*it), tips
def FLAMES(tips, size=0.35, light=4):
    out = [{"type": "flame", "pos": t, "size": size, "light": 0} for t in tips]
    if out: out[0]["light"] = light
    return out
SMOKES = lambda tips: [STEAM(t, n=3, size=0.5, color="#9a9aa0", op=0.4) for t in tips[::3]]
def BREATH(a, b, n=4):
    """a gust from a mouth (a) to a point (b): small white puffs along the line"""
    return [STEAM([a[i] + (b[i] - a[i]) * k / (n - 1) for i in range(3)], n=3, size=0.6 + 0.3 * k, color="#f6f6f8", op=0.35) for k in range(n)]
HATS = lambda *heads: props(*[dict(shape="cyl", pos=[h[0], h[1], h[2]], size=[0.02, 1.2, 0.55], color=c) for h, c in zip(heads, ("#e8508a", "#5aa0e8", "#f0c030", "#3ac04a"))])
cake, TIPS = CAKE(CX, 2.35, TZ)
small, STIPS = CAKE(CX + 0.4, 2.35, TZ, r=0.8, n=5)
MANUAL_SFX.update({0: [{"type": "fire", "at": 0, "dur": "shot", "gain": -2}], 26: [{"type": "fire", "at": 0, "dur": "shot", "gain": 2}], 38: [{"type": "whoosh_air", "at": 0}],
                   39: [{"type": "hiss", "at": 0}], 46: [{"type": "riser_fear", "at": 0, "lead": 0.3}], 55: [{"type": "whoosh_air", "at": 0}], 60: [{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -4}]})
G = (1.0, -7.2)                                # grandpa behind the table, facing us
HEAD = lambda x, z: [x, 5.85, z]              # party hat on a standing head

# 0 In this world, a birthday wish only comes true   HOOK: a roaring cake, grandpa grinning behind it
S("hook", at(0), "party", [A("grandpa", G[0], G[1], 0, "bigHappy", clips=[("cheerLoop", 0)], talk=False)],
  cam([-0.4, 3.6, TZ - 1], [0.6, 4.4, 4.2], push=0.18, shake=IMPACT(0)), vfx=[TABLE(), cake, HATS(HEAD(*G))] + FLAMES(TIPS, size=0.6, light=8) + SMOKES(TIPS), sound="hit")
S("rule", at(9), "party", [A("bro", 1.0, -7.0, -25, "hollowShock", clips=[("reachForward", -1000)], talk=False)],
  cam([-0.3, 3.5, TZ - 1], [1.4, 4.2, 3.6], push=0.12), vfx=[TABLE(), small, HATS(HEAD(1.0, -7.0))] + BREATH([0.7, 4.5, -6.0], [CX + 0.4, 3.6, TZ]) + SMOKES(STIPS))   # if you blow out every candle in one breath.
S("hundred", at(18), "party", [A("grandpa", -1.8, -7.2, 15, "happyArcs", clips=[("pointUp", 19)]), A("mom", 1.8, -7.2, -15, "bigHappy", talk=False)],
  cam([0, 4.3, -6], [1.0, 4.8, 5], push=0.15), vfx=[TABLE(), HATS(HEAD(-1.8, -7.2), HEAD(1.8, -7.2))])   # Grandpa turned one hundred today.
S("candles", at(23), "party", [], cam([CX, 3.5, TZ], [CX + 1.4, 5.8, 0.2], push=0.08), vfx=[TABLE(), cake] + FLAMES(TIPS, size=0.45, light=6))   # One hundred candles.
S("bonfire", at(26), "party", [A("mom", 2.0, -6.2, -30, "hollowShock", faces=[(29, "scream")], clips=[("armsUp", 28)], talk=False)],
  cam([0.2, 3.6, TZ - 0.5], [-2.2, 4.4, 5.0], push=0.15), vfx=[TABLE(), cake] + flames([(CX, 4.0, TZ), (CX - 0.6, 3.6, TZ + 0.3), (CX + 0.6, 3.6, TZ - 0.3)], size=2.6, light=10) + [EMBERS((CX, 6, TZ), 120, 0.18)])   # The cake was basically a bonfire.
S("blew", at(32), "party", [A("grandpa", G[0], G[1], 0, "deadpan", faces=[(37, "hollowShock")], clips=[("reachForward", 37)], talk=False)],
  close(G[0] - 0.8, G[1], side=-0.6, dist=8.5, ty=4.2, push=0.1), vfx=[TABLE(), cake, HATS(HEAD(*G))] + FLAMES(TIPS, size=0.45, light=6))   # He took a huge breath, and blew.
S("out", at(39), "party", [], cam([CX, 3.5, TZ], [CX + 1.6, 5.0, 0.4], push=0.08), vfx=[TABLE(), cake] + SMOKES(TIPS[1:]) + FLAMES(TIPS[:1], size=0.45, light=4))   # Ninety nine went out.
S("lit", at(43), "party", [], cam(TIPS[0], [TIPS[0][0] + 0.8, TIPS[0][1] + 0.6, TIPS[0][2] + 3.2], push=0.04), vfx=[TABLE(), cake] + FLAMES(TIPS[:1], size=0.55, light=4), dress=False)   # One stayed lit.
S("gasp", at(46), "party", [A("mom", -1.8, -7.2, 20, "hollowShock", talk=False), A("teacher", 1.8, -7.2, -20, "scream", talk=False)],
  cam([0, 4.3, -6], [1.0, 4.8, 5], push=0.15, shake=IMPACT(0)), vfx=[TABLE(), HATS(HEAD(-1.8, -7.2), HEAD(1.8, -7.2))])   # Everyone gasped.
S("leaned", at(48), "party", [A("bro", 0.6, -6.4, -35, "smug", clips=[("reachForward", 52)], talk=False)],
  cam([-0.6, 3.4, TZ - 0.8], [2.2, 4.2, 3.0], push=0.12), vfx=[TABLE(), cake, HATS(HEAD(0.6, -6.4))] + FLAMES(TIPS[:1], size=0.45, light=4))   # Then my little brother leaned in
S("last", at(54), "party", [A("bro", 0.6, -6.4, -35, "hollowShock", faces=[(59, "bigHappy")], clips=[HELD("reachForward")], talk=False)],
  close(-0.2, -6.0, side=1.4, dist=7.6, ty=4.0, push=0.08), vfx=[TABLE(), cake, HATS(HEAD(0.6, -6.4))] + SMOKES(TIPS) + BREATH([0.2, 4.5, -5.6], [TIPS[0][0], TIPS[0][1], TIPS[0][2]]))   # and blew out the last one.
S("true", at(60), "party", [A("grandpa", G[0], G[1], 0, "laugh", clips=[("cheerLoop", 60)], talk=False)],
  med(G[0], G[1], side=0, dist=11, push=0.2), vfx=[TABLE(), cake, HATS(HEAD(*G)), EMBERS((0, 7, -6), 160, 0.16)] + SMOKES(TIPS))   # Grandpa's wish came true.
S("second", at(64), "party", [A("mom", 2.6, -6.0, -20, "bigHappy", clips=[HELD("presentPlate")], talk=False), A("grandpa", -0.2, -7.2, 15, "laugh", talk=False)],
  cam([0.6, 3.8, -6], [1.4, 4.6, 5], push=0.15), vfx=[TABLE(), cake, CAKE(2.4, 2.0, -4.6, r=0.5, n=0)[0], HATS(HEAD(2.6, -6.0), HEAD(-0.2, -7.2))] + SMOKES(TIPS))   # He wished for a second cake.
S("you", at(70), "party", [A("bro", 0, -6.4, 4, "smug", clips=[("handUpQuick", 72)])], close(0, -6.4, dist=7.4, push=0.12), vfx=[TABLE(), HATS(HEAD(0, -6.4))])   # What would you wish for?

story = {"audio": "audio/candles.wav", "names": ["Grandpa", "Mom"], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
