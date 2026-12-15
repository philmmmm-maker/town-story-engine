"""Writes story.json for 'Bucket Tears'. usage: python3 projects/tears/make_story.py (from the studio folder)"""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

SCENES["wet"] = dict(set="waterStreet", look="DAY_SUN", lookOverrides=FOG, shadow={"focus": [0, 0, -8], "extent": 44})
DRESS["wet"] = STREET_DRESS
def WATER(y): return {"type": "water", "pos": [5, y, -100], "size": [70, 400]}
def TEARS(x, z, n=24, yaw=0):
    """two streams of tears from the eyes down to the ground (the face looks toward +z)"""
    return [{"type": "rain", "count": n, "box": [0.18, 4.4, 0.25], "centre": [x + dx, 2.3, z + 0.62], "length": 0.45, "width": 0.05, "opacity": 0.9, "color": "#8fd0ff"} for dx in (-0.32, 0.32)]
def BUCKET(x, z, full=1.0, s=1.0):
    return [dict(shape="cyl", pos=[x, 0.55 * s, z], size=[0.6 * s, 1.1 * s, 0.5 * s], color="#8c95a0"), dict(shape="cyl", pos=[x, 1.12 * s, z], size=[0.62 * s, 0.06 * s], color="#5c6570")] + \
           ([dict(shape="cyl", pos=[x, 1.06 * s * full, z], size=[0.55 * s, 0.05], color="#4aa8e8")] if full else [])
SPLASH = lambda x, z, n=10, y=1.0: STEAM((x, y, z), n=n, size=2.0, color="#f2fbfc", op=0.5)
CONE = lambda x, z: [dict(shape="cyl", pos=[x, 0.06, z], size=[0.9, 0.08], color="#f08aa8"), dict(shape="cyl", pos=[x + 0.7, 0.2, z + 0.2], size=[0.3, 0.9, 0.04], color="#d8a050", rotZ=80)]
MOP = lambda x, z: [dict(shape="cyl", pos=[x, 2.6, z], size=[0.09, 4.6], color="#a87a48", rotZ=-12), dict(shape="box", pos=[x - 0.45, 0.4, z], size=[1.0, 0.5, 0.5], color="#e8e2d4")]
ROD = lambda x, z: [dict(shape="cyl", pos=[x + 2.2, 5.0, z + 0.6], size=[0.07, 6.0], color="#4a3020", rotZ=-50), dict(shape="cyl", pos=[x + 4.5, 4.6, z + 0.6], size=[0.015, 4.6], color="#f2f2f2"),
                    dict(shape="box", pos=[x + 4.5, 2.2, z + 0.6], size=[0.7, 0.32, 0.12], color="#e8b040")]
B = (0, -6.4)
MANUAL_SFX.update({0: [{"type": "splash", "at": 0.3}], 15: [{"type": "splash", "at": 0.9, "gain": -6}], 25: [{"type": "splash", "at": 0, "gain": 4}],
                   26: [{"type": "rain_heavy", "at": 0.1, "dur": "shot", "gain": -8}], 30: [{"type": "splash", "at": 0}, {"type": "rain_heavy", "at": 0, "dur": "shot", "gain": -10}]})

# 0 In this town, every tear you cry fills a whole bucket.   HOOK: a man sobs, tears pour into a row of buckets that overflow
S("hook", at(0), "street", [A("teacher", 0, -6, 0, "worried", faces=[(4, "scream")], talk=False)],
  med(0, -6, side=1.2, dist=10.5, ty=3.4, h=4.4, push=0.18, shake=IMPACT(4)), vfx=TEARS(0, -6, 40) + [props(*BUCKET(-0.3, -5.0), *BUCKET(1.4, -4.6), *BUCKET(-1.8, -4.8))],
  crowds=TOWN(1, mood="worried", walk=0.2), sound="hit")
S("indoors", at(11), "kitchen", [A("mom", -1.8, -7.0, 15, "deadpan", talk=False), A("bro", 1.8, -7.0, -15, "dotSmile", talk=False)],
  cam([0, 3.8, -6.5], [0.4, 4.6, 4.0], push=0.15))   # So nobody cries indoors.
S("dropped", at(15), "kitchen", [A("bro", *B, 10, "bigHappy", faces=[(19, "hollowShock")], clips=[("reachForward", 19)], talk=False)],
  med(B[0], B[1], side=1.4, dist=10.5, ty=3.2, h=4.0, push=0.12), vfx=[props(*CONE(0.9, -4.6))])   # Then my little brother dropped his ice cream.
S("onetear", at(23), "kitchen", [A("bro", *B, 0, "worried", talk=False)],
  close(B[0], B[1], side=0.2, dist=7.0, ty=4.3, push=0.05), vfx=[{"type": "rain", "count": 3, "box": [0.18, 4.4, 0.25], "centre": [-0.32, 2.3, B[1] + 0.62], "length": 0.45, "width": 0.06, "opacity": 0.95, "color": "#8fd0ff"}])   # One tear.
S("splash", at(25), "kitchen", [A("bro", *B, 0, "hollowShock", talk=False)],
  cam([0.6, 1.0, -5.2], [2.4, 2.4, 0.5], push=0.05, shake=IMPACT(0)), vfx=[props(*BUCKET(0.6, -5.2), *CONE(1.5, -4.4)), SPLASH(0.6, -5.2, 12, 1.2)])   # Splash.
S("cried", at(26), "kitchen", [A("bro", *B, 0, "scream", talk=False)],
  close(B[0], B[1], side=0.4, dist=8.0, ty=4.0, push=0.06, shake=RUMBLE(0, 40)), vfx=TEARS(*B, 160) + [WATER(0.4), SPLASH(0, -5.6, 10, 0.6)])   # Then he really cried.
S("flooded", at(30), "kitchen", [A("bro", -1.6, -6.4, 15, "scream", talk=False), A("mom", 2.0, -6.4, -20, "hollowShock", clips=[("armsUp", 31)], talk=False)],
  cam([0, 3.0, -6.4], [0.6, 4.8, 5.0], push=0.12), vfx=TEARS(-1.6, -6.4, 160) + [WATER(1.5), SPLASH(-1.6, -5.6, 10, 1.6)])   # The kitchen flooded.
S("mop", at(33), "kitchen", [A("mom", 0, -6.4, 0, "angryFrown", clips=[("reachForward", 34)], talk=False)],
  med(0, -6.4, side=-1.2, dist=10, push=0.1), vfx=[WATER(1.5), props(*MOP(-1.5, -5.6))])   # Mom grabbed a mop.
S("rod", at(37), "kitchen", [A("grandpa", 0, -6.4, 0, "smug", faces=[(40, "bigHappy")], talk=False)],
  cam([0.8, 4.2, -6.4], [-1.6, 4.6, 5.0], push=0.1), vfx=[WATER(1.5), props(*ROD(0, -6.4))])   # Grandpa grabbed a fishing rod.
S("river", at(42), "wet", [A("bro", -2.2, -6, 15, "worried", faces=[(45, "scream")], talk=False), A("mom", 0.4, -6.4, 0, "dotSmile", talk=False), A("grandpa", 3.0, -6, -15, "bigHappy", talk=False)],
  med(0.4, -6.2, side=0, dist=14, push=0.15), vfx=TEARS(-2.2, -6, 120) + [WATER(0.4), props(*ROD(3.0, -6))], crowds=TOWN(2, walk=0.2))   # Now we go cry at the river.
S("you", at(49), "wet", [A("bro", 0, -6, 4, "smug", clips=[("handUpQuick", 51)])], close(0, -6, dist=7.6, push=0.05), vfx=[WATER(0.3), props(*BUCKET(1.6, -5.0))], crowds=TOWN(3, walk=0.3))   # What would make you cry a bucket?

story = {"audio": "audio/tears.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
