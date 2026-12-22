"""Writes story.json for 'Brag Hat'. usage: python3 projects/brag_hat/make_story.py (from the studio folder)"""
import os, math, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

HY = 5.3  # top of a head
def TALLHAT(x, z, n, col="#3a3a48", band="#c83a3a", f0=None, step=6, fly=None):
    """a brim and n stacked blocks; with f0 the blocks pop in one by one every `step` frames; with fly they all shoot up and away from that frame"""
    out = [dict(shape="box", pos=[x, HY, z], size=[1.7, 0.12, 1.7], color=col), dict(shape="box", pos=[x, HY + 0.2, z], size=[1.12, 0.22, 1.12], color=band)]
    for i in range(n):
        p = dict(shape="box", pos=[x, HY + 0.31 + 0.45 + i * 0.9, z], size=[1.1, 0.9, 1.1], color=col)
        if f0 is not None and i > 0: p["appear"] = f0 + (i - 1) * step
        if fly is not None and i > 0: p.update(vel=[random.uniform(-3, 3), 22 + i, random.uniform(-2, 2)], spin=[0, 200, 90], start=fly)
        out.append(p)
    return out
def BIKE(x, z, col="#d83a3a"):
    w = lambda dx: dict(shape="ball", pos=[x + dx, 0.9, z], size=[1.8, 1.8, 0.25], color="#222228")
    return [w(-1.3), w(1.3), dict(shape="box", pos=[x, 1.6, z], size=[2.6, 0.22, 0.22], color=col), dict(shape="box", pos=[x - 0.5, 2.3, z], size=[0.22, 1.3, 0.22], color=col),
            dict(shape="box", pos=[x - 0.5, 3.0, z], size=[0.8, 0.18, 0.4], color="#222228"), dict(shape="box", pos=[x + 1.1, 2.6, z], size=[0.2, 1.8, 0.2], color="#aaaab0"),
            dict(shape="box", pos=[x + 1.1, 3.5, z], size=[0.2, 0.2, 1.2], color="#222228")]
fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop", g=0: {"type": t, "at": f, "gain": g}
MANUAL_SFX.update({0: [SND(2), SND(8, "pop_b"), SND(14), SND(20, "pop_b")], 7: [SND(fd(7, 9), "pop_soft"), SND(fd(7, 9) + 8, "pop_soft")], 18: [SND(fd(18, 20) - 2, "pop_b", 2)],
                   26: [SND(fd(26, 27) - 2, "pop", 2), SND(fd(26, 27) + 6, "pop_b", 2)], 29: [SND(fd(29, 35), "riser", -2)], 38: [SND(2, "whoosh_air", 2), SND(fd(38, 40), "thud")],
                   49: [SND(fd(49, 51) - 2, "whoosh_quick", 2)]})
random.seed(4)

# 0 In this town, every time you brag,  HOOK: the hat shoots up block by block
S("hook", at(0), "street", [A("bro", 0, -6, 6, "smug", clips=[("armsUp", -1000)], talk=False)], med(0, -6, side=1.5, dist=13, ty=6.4, h=5.4, push=0.15),
  vfx=[props(*TALLHAT(0, -6, 6, f0=2, step=6))], crowds=TOWN(2, walk=0.3))
# 7 your hat grows taller.
S("rule", at(7), "street", [A("ash", 0, -6, 8, "dotSmile", clips=[("pointUp", 9)])], med(0, -6, side=-1.5, dist=13, ty=5.6, h=5.2, push=0.06),
  vfx=[props(*TALLHAT(0, -6, 3, col="#2a5a8a", band="#f4f2ee", f0=fd(7, 9), step=8))], crowds=TOWN(3, walk=0.3))
# 11 My brother bragged about his new bike.
S("bike", at(11), "street", [A("bro", -1.6, -6, 20, "smug", clips=[("presentPlate", 13)])], med(0, -6, side=1.0, dist=13, ty=4.4, push=0.06),
  vfx=[props(*TALLHAT(-1.6, -6, 1), *BIKE(2.0, -6.2))], crowds=TOWN(4, walk=0.3))
# 18 His hat grew.
S("grew", at(18), "street", [A("bro", 0, -6, 6, "smug", talk=False)], med(0, -6, side=1.2, dist=12, ty=5.2, h=5.0, push=0.04),
  vfx=[props(*TALLHAT(0, -6, 2, f0=fd(18, 20) - 6, step=6))])
# 21 He bragged about his shoes.
S("shoes", at(21), "street", [A("bro", 0, -6, 6, "smug", clips=[("reachForward", 23)])], med(0, -6, side=-1.4, dist=13, ty=4.6, push=0.06),
  vfx=[props(*TALLHAT(0, -6, 2))], crowds=TOWN(5, walk=0.3))
# 26 It grew again.
S("again", at(26), "street", [A("bro", 0, -6, 6, "smug", talk=False)], med(0, -6, side=1.0, dist=15, ty=6.0, h=5.2, push=0.04),
  vfx=[props(*TALLHAT(0, -6, 4, f0=fd(26, 27) - 12, step=6))])
# 29 Then he said he was the best at everything.
S("best", at(29), "street", [A("bro", 0, -6, 6, "smug", clips=[("armsUp", 35)])], cam([0, 8, -6], [3, 5, 12], push=0.1, rise=3),
  vfx=[props(*TALLHAT(0, -6, 10, f0=fd(29, 33), step=5))], crowds=TOWN(6, walk=0.0, mood="stunned"))
# 38 His hat hit the clouds.
S("clouds", at(38), "street", [A("bro", 0, -6, 6, "hollowShock", talk=False)], cam([0, 15, -6], [5, 3.5, 17], push=0.03, rise=5, fov=60, shake=IMPACT(fd(38, 40))),
  vfx=[props(*TALLHAT(0, -6, 28)), cloud(0, -6, kind="mid", pos=[0, 30, -6], dark=0.0, size=9, rain=0.0)], crowds=SIDES(6, mood="stunned", walk=0.0))
# 43 Then he said thank you instead.
S("thanks", at(43), "street", [A("bro", -1.4, -6, 25, "dotSmile", clips=[("wave", 45)]), A("grandma", 1.8, -6.4, -25, "dotSmile", talk=False)], med(0, -6, side=0.8, dist=14, ty=6.0, h=5.6, push=0.05),
  vfx=[props(*TALLHAT(-1.4, -6, 8))])
# 49 His hat shrank right back.
S("shrank", at(49), "street", [A("bro", 0, -6, 6, "hollowShock", faces=[(52, "dotSmile")], talk=False)], med(0, -6, side=1.2, dist=13, ty=6.4, h=5.6, push=0.05),
  vfx=[props(*TALLHAT(0, -6, 8, fly=fd(49, 51) - 2))])
# 54 What would you brag about?
S("you", at(54), "street", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 55)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), vfx=[props(*TALLHAT(0, -6, 1, col="#2a5a8a", band="#f4f2ee"))],
  crowds=TOWN(3, walk=0.3))

story = {"audio": "audio/brag_hat.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
