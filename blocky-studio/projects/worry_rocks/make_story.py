"""Writes story.json for 'Worry Rocks'. usage: python3 projects/worry_rocks/make_story.py (from the studio folder)"""
import os, math, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="thud", g=0: {"type": t, "at": f, "gain": g}
HY = 5.3  # top of a head
GRAYS = ["#7a7a84", "#8a8478", "#6a6e78", "#9a948a"]
def ROCKS(x, z, n, f0=None, step=6, times=None, roll=None, gap=6):
    """a wobbly pile of gray rocks on a head. f0/step or times: when each rock appears. roll=(frame, ...): rocks roll off one by one, top first"""
    r = random.Random(7); out = []; y = HY
    for i in range(n):
        w = r.uniform(1.25, 1.6); h = r.uniform(0.8, 1.0); y += h / 2
        p = dict(shape="ball", pos=[x + r.uniform(-0.18, 0.18), y, z], size=[w, h, w * 0.9], color=GRAYS[i % 4], rotZ=r.uniform(-15, 15))
        if times is not None: p["appear"] = times[i]
        elif f0 is not None: p["appear"] = f0 + i * step
        if roll is not None:
            sd = 1 if i % 2 else -1; p.update(vel=[sd * r.uniform(5, 7), -1.5, r.uniform(0.5, 2)], spin=[0, 0, -sd * 360], start=roll + (n - 1 - i) * gap)
        out.append(p); y += h / 2 - 0.08
    return out
PAPER = lambda x, y, z: [dict(shape="box", pos=[x, y, z], size=[1.3, 1.6, 0.05], color="#fbfbf4"), dict(shape="box", pos=[x, y + 0.55, z + 0.03], size=[0.9, 0.12, 0.02], color="#3a3a48"),
                         dict(shape="box", pos=[x - 0.1, y + 0.2, z + 0.03], size=[0.7, 0.08, 0.02], color="#8a8a94"), dict(shape="box", pos=[x - 0.1, y - 0.05, z + 0.03], size=[0.7, 0.08, 0.02], color="#8a8a94")]
PLOPS = [fd(19, 19) + 2, fd(19, 20) + 2, fd(19, 21) + 2]
ROLL = fd(38, 38) + 4
MANUAL_SFX.update({0: [SND(fd(0, 9) + 2 + 5 * i, "thud", -4 + i) for i in range(3)], 19: [SND(f, "thud", 0) for f in PLOPS], 22: [SND(4 + 4 * i, "pop_soft", -6) for i in range(4)],
                   28: [], 32: [], 38: [SND(ROLL + 6 * i, "whoosh_quick", -4) for i in range(8)], 45: [SND(fd(45, 48), "ding", -2)], 49: []})

SK = "street"
# 0 In this town, every worry turns into a little rock on your head.  HOOK: three rocks plop onto Ash's head
S("hook", at(0), SK, [A("ash", 0, -6, 6, "worried", faces=[(9, "hollowShock")], talk=False)], cam([0, 6.0, -6], [1.4, 5.0, 10], push=0.12, rise=2, shake=IMPACT(fd(0, 9) + 2)),
  vfx=[props(*ROCKS(0, -6, 3, f0=fd(0, 9) + 2, step=5))], crowds=TOWN(2, walk=0.3))
# 13 My brother had a test tomorrow.
S("test", at(13), SK, [A("bro", 0, -6, 6, "worried", clips=[HELD("presentPlate")])], med(0, -6, side=1.2, dist=11, ty=4.6, push=0.08), vfx=[props(*PAPER(0, 2.9, -4.9))], crowds=TOWN(3, walk=0.3))
# 19 Plop, plop, plop!
S("plop", at(19), SK, [A("bro", 0, -6, 6, "hollowShock", talk=False)], cam([0, 6.2, -6], [1.0, 5.4, 9.5], push=0.04, shake=IMPACT(PLOPS[0])), vfx=[props(*ROCKS(0, -6, 3, times=PLOPS))])
# 22 His rocks piled up so high,
S("high", at(22), SK, [A("bro", 0, -6, 6, "worried", talk=False)], cam([0, 7.5, -6], [2, 4.5, 15], push=0.03, rise=4), vfx=[props(*ROCKS(0, -6, 3), *ROCKS(0, -6, 8, f0=2, step=4)[3:])], crowds=TOWN(4, walk=0.0, mood="stunned"))
# 28 he could barely walk.
S("walk", at(28), SK, [A("bro", 0, -6, 30, "worried", clips=[("walk", -1000)], talk=False)], cam([0, 7, -6], [-3, 4.5, 13], push=0.04, shake=RUMBLE(0, 40)), vfx=[props(*ROCKS(0, -6, 8))])
# 32 Then he told Mom about it.
S("told", at(32), SK, [A("bro", 1.2, -6, -30, "neutralTalk"), A("mom", -1.4, -6, 30, "dotSmile", talk=False)], cam([0, 7, -6], [0, 5.0, 11.5], push=0.05), vfx=[props(*ROCKS(1.2, -6, 8))])
# 38 One by one, the rocks rolled away.
S("roll", at(38), SK, [A("bro", 1.2, -6, -10, "bigHappy", talk=False), A("mom", -1.4, -6, 30, "bigHappy", talk=False)], cam([0, 7, -6], [0, 5.0, 12], push=0.03), vfx=[props(*ROCKS(1.2, -6, 8, roll=ROLL, gap=5))])
# 45 Now he walks tall.
S("tall", at(45), SK, [A("bro", 0, -6, 20, "bigHappy", clips=[("walk", -1000)], talk=False)], cam([0, 5, -6], [-1.5, 3.2, 10], push=0.06, rise=2), crowds=TOWN(5, walk=0.3))
# 49 What worry would you tell someone?
S("you", at(49), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 51)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), crowds=TOWN(3, walk=0.3))

story = {"audio": "audio/worry_rocks.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
