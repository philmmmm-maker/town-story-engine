"""Writes story.json for 'Cookie Rain'. usage: python3 projects/cookie_rain/make_story.py (from the studio folder)"""
import os, math, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

def COOKIE(x, z, f=None, r=0.7, floor=None, yaw=0):
    y = r if floor is None else floor
    base = dict(shape="cyl", pos=[x, y, z], size=[2 * r, 0.3 * r], color="#c08a48", rotX=90, rotY=yaw)
    chips = [dict(shape="box", pos=[x + dx * r, y + dy * r, z + 0.17 * r], size=[0.22 * r, 0.22 * r, 0.08], color="#3a2418", rotY=yaw) for dx, dy in ((0.35, 0.3), (-0.4, 0.1), (0.05, -0.45), (-0.1, 0.45))]
    out = [base] + chips
    if f is not None:
        for c in out: c.update(pos=[c["pos"][0], c["pos"][1] + 24, c["pos"][2]], vel=[0, -48, 0], start=f, appear=f, floor=c["pos"][1])
    return out
UMBRELLA = lambda x, z: [dict(shape="cyl", pos=[x, 3.9, z], size=[0.1, 5.4], color="#333"), dict(shape="cyl", pos=[x, 6.7, z], size=[3.4, 0.35], color="#e04848")]
PAPER = lambda x, y, z: [dict(shape="box", pos=[x, y, z], size=[1.8, 1.2, 0.05], color="#efeae0"), dict(shape="box", pos=[x - 0.3, y + 0.25, z + 0.04], size=[0.9, 0.18, 0.02], color="#444")]
SANDWICH = lambda x, y, z: [dict(shape="box", pos=[x, y, z], size=[0.9, 0.12, 0.9], color="#e8c88a"), dict(shape="box", pos=[x, y + 0.1, z], size=[0.95, 0.08, 0.95], color="#5aa84a"), dict(shape="box", pos=[x, y + 0.2, z], size=[0.9, 0.12, 0.9], color="#e8c88a")]
def RAIN(seed, n, f0=0, spread=30):
    r = random.Random(seed); out = []
    for i in range(n): out += COOKIE(r.uniform(-9, 9), r.uniform(-spread, 2), f0 + r.randint(0, 40), r=r.uniform(0.5, 0.9), yaw=r.uniform(-30, 30))
    return out
fdiff = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop", g=0: {"type": t, "at": f, "gain": g}
MANUAL_SFX.update({0: [SND(10, "thud", 2)], 13: [SND(fdiff(13, 16), "whoosh_quick")], 17: [SND(8, "thud", 2)], 22: [SND(8, "thud", 2)], 27: [SND(fdiff(27, 31), "pop_b")],
                   34: [SND(6, "thud"), SND(14, "thud"), SND(22, "thud"), SND(10, "crowd_cheer", -2)]})

# 0 In this town, every time you share,  HOOK: a giant cookie slams down next to ash
S("hook", at(0), "street", [A("ash", -1.2, -6, 15, "hollowShock", faces=[(3, "bigHappy")], talk=False)], med(0, -6, side=1.5, dist=12, ty=3.6, push=0.15, shake=IMPACT(10)), vfx=[props(*COOKIE(2.3, -6.0, 2, r=0.95))])
# 7 a cookie falls from the sky.
S("rule", at(7), "street", [A("ash", -1.2, -6, 15, "bigHappy", clips=[("armsUp", 9)], talk=False)], med(0, -6, side=-1.5, dist=12, ty=4.0, push=0.06), vfx=[props(*COOKIE(2.3, -6.0, r=0.95), *COOKIE(0.4, -5.2, 0, r=0.6))], crowds=TOWN(3, walk=0.3))
# 13 Mom shared her umbrella.
S("umbrella", at(13), "street", [A("mom", -1.4, -6, 25, "dotSmile", clips=[("reachForward", 15)]), A("ash", 1.6, -6.2, -20, "bigHappy", talk=False)], med(0, -6, side=1.0, dist=14, ty=4.6, push=0.05), vfx=[props(*UMBRELLA(0.3, -6))])
# 17 Plop.
S("plop1", at(17), "street", [A("mom", -1.4, -6, 25, "hollowShock", talk=False), A("ash", 1.6, -6.2, -20, "bigHappy", talk=False)], med(0, -6, side=1.0, dist=14, ty=4.6, push=0.05, shake=IMPACT(8)),
  vfx=[props(*UMBRELLA(0.3, -6), *COOKIE(-2.6, -5.0, 0))])
# 18 Grandpa shared his newspaper.
S("paper", at(18), "street", [A("grandpa", -1.4, -6, 25, "dotSmile", clips=[("reachForward", 19)]), A("grandma", 1.6, -6.2, -20, "bigHappy", talk=False)], med(0, -6, side=-1.0, dist=14, ty=4.4, push=0.05), vfx=[props(*PAPER(0.2, 3.4, -5.6))])
# 22 Plop.
S("plop2", at(22), "street", [A("grandpa", -1.4, -6, 25, "hollowShock", talk=False), A("grandma", 1.6, -6.2, -20, "bigHappy", talk=False)], med(0, -6, side=-1.0, dist=14, ty=4.4, push=0.05, shake=IMPACT(8)),
  vfx=[props(*PAPER(0.2, 3.4, -5.6), *COOKIE(-2.4, -4.8, 0))])
# 23 My brother never shares.
S("never", at(23), "street", [A("bro", 0, -6, 6, "smug", clips=[HELD("presentPlate")])], close(0, -6, side=1.2, push=0.08), vfx=[props(*SANDWICH(0.35, 3.25, -4.6))])
# 27 Then he gave Grandma half his sandwich.
S("give", at(27), "street", [A("bro", -1.5, -6, 25, "worried", clips=[("reachForward", 29)]), A("grandma", 1.7, -6.2, -20, "hollowShock", faces=[(31, "bigHappy")], talk=False)], med(0, -6, side=1.0, dist=13, ty=4.4, push=0.05),
  vfx=[props(*SANDWICH(0.1, 3.4, -5.3))])
# 34 It rained cookies on the whole street.
S("rain", at(34), "street", [A("bro", 0, -6, 6, "bigHappy", clips=[("armsUp", 36)], talk=False)], cam([0, 4, -16], [6, 8, 8], push=0.06, shake=RUMBLE(4, 40)), vfx=[props(*RAIN(4, 45))], crowds=TOWN(4, cheer=0.8, walk=0.0))
# 41 What did you share today?
S("you", at(41), "street", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 42)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), vfx=[props(*COOKIE(2.6, -6.4, r=0.7), *COOKIE(-2.6, -6.8, r=0.6))], crowds=TOWN(3, walk=0.3))

story = {"audio": "audio/cookie_rain.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
