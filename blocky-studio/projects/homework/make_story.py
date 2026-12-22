"""Writes story.json for 'Homework Monster'. usage: python3 projects/homework/make_story.py (from the studio folder)"""
import os, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

COLS = ["#d9534f", "#4a7fd0", "#e8b33a", "#4caf6a", "#9a5fc4", "#e07a3a"]
def BOOKS(x, z, n0, n1, appear=None, step=0, h=0.35, w=1.6, d=1.2, scale=1.0, y0=0.0):
    """books n0..n1-1 stacked at (x, z); each new one pops in `step` frames after `appear`"""
    out = []
    for i in range(n0, n1):
        k = {} if appear is None else dict(appear=appear + (i - n0) * step)
        jx = 0.12 * math.sin(i * 2.3) * scale
        out.append(dict(shape="box", pos=[x + jx, y0 + (i + 0.5) * h * scale, z], size=[w * scale, h * scale * 0.92, d * scale], color=COLS[i % 6], **k))
    return out
POP = lambda *fs, g=2: [{"type": "pop", "at": f / 30, "gain": g} for f in fs]
PX, PZ = 2.0, -5.0
MANUAL_SFX.update({0: POP(6, 12, 18, 24, 30), 21: POP(0, 4, 8, g=3), 30: POP(0, 3, 6, 9, 12, g=4), 38: [{"type": "riser", "at": 0.0, "gain": -4}], 50: POP(2, g=-2)})

# 0 In this town, every time you make an excuse,   HOOK: books slam onto the pile one after another
S("hook", at(0), "street", [A("bro", -1.2, -6, 10, "hollowShock", clips=[("armsUp", 18)], talk=False)], med(0.4, -5.5, side=1.5, dist=13, ty=3.6, push=0.15, shake=IMPACT(24)),
  vfx=[props(*BOOKS(PX, PZ, 0, 3), *BOOKS(PX, PZ, 3, 8, 6, 6))])
# 9 your homework pile gets taller.
S("rule", at(9), "street", [A("ash", -1.2, -6, 10, "worried", talk=False)], med(0.4, -5.5, side=-1.5, dist=13, ty=3.6, push=0.06), vfx=[props(*BOOKS(PX, PZ, 0, 3), *BOOKS(PX, PZ, 3, 6, 20, 6))], crowds=TOWN(3, walk=0.3))
# 14 My brother said the dog ate it.
S("dog", at(14), "street", [A("bro", -1.2, -6, 10, "nervous", clips=[("handUpQuick", 18)])], med(0.2, -5.5, side=1.2, dist=11, ty=3.6, push=0.08), vfx=[props(*BOOKS(PX, PZ, 0, 3))])
# 21 Three more books.
S("three", at(21), "street", [A("bro", -1.2, -6, 10, "hollowShock", talk=False)], med(0.4, -5.5, side=-1.5, dist=12, ty=3.6, push=0.05, shake=IMPACT(8)), vfx=[props(*BOOKS(PX, PZ, 0, 3), *BOOKS(PX, PZ, 3, 6, 0, 4))])
# 24 He said he was too tired.
S("tired", at(24), "street", [A("bro", -1.2, -6, 10, "eyesClosedTalk")], med(0.4, -5.5, side=1.5, dist=12, ty=3.8, push=0.06), vfx=[props(*BOOKS(PX, PZ, 0, 6))])
# 30 Ten more books.
S("ten", at(30), "street", [A("bro", -1.2, -6, 10, "hollowShock", clips=[("armsUp", 2)], talk=False)], med(0.6, -5.5, side=1.5, dist=16, ty=4.6, push=0.05, shake=IMPACT(12)), vfx=[props(*BOOKS(PX, PZ, 0, 6), *BOOKS(PX, PZ, 6, 16, 0, 2))])
# 33 Then he said he forgot.
S("forgot", at(33), "street", [A("bro", -1.2, -6, 10, "nervous", clips=[("handUpQuick", 34)])], med(0.6, -5.5, side=-1.5, dist=16, ty=4.6, push=0.06), vfx=[props(*BOOKS(PX, PZ, 0, 16))])
# 38 The pile was taller than the school.
S("school", at(38), "plaza", [A("bro", -2.5, -4, 20, "hollowShock", clips=[("armsUp", 40)], talk=False)], cam([2, 10, -12], [-6, 4, 12], push=0.06, shake=RUMBLE(0, 40)),
  vfx=[props(*BOOKS(3.5, -12, 0, 22, scale=3.0))], crowds=SIDES(4, walk=0.0, mood="stunned"))
# 45 Grandma just did her homework.
S("gma", at(45), "kitchen", [A("grandma", -0.8, -5.5, 10, "dotSmile", clips=[("reachForward", 46)])], med(0, -5, side=1.5, dist=12, ty=4.4, push=0.06), vfx=[props(*DINNER(0, -3.6, dish=False), *BOOKS(1.4, -3.6, 0, 3, scale=0.6, y0=3.05))])
# 50 Her pile was gone.
S("gone", at(50), "kitchen", [A("grandma", -0.8, -5.5, 10, "bigHappy", clips=[("cheerLoop", 52)], talk=False)], med(0, -5, side=-1.5, dist=12, ty=4.4, push=0.05), vfx=[props(*DINNER(0, -3.6, dish=False)), STEAM((1.4, 3.3, -3.6), 8, 2, color="#fff6c8", op=0.6)])
# 54 What is your best excuse?
S("you", at(54), "street", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 55)])], med(0, -6, side=1.2, dist=12, ty=4.8, push=0.05), vfx=[props(*BOOKS(2.2, -5.0, 0, 4))], crowds=TOWN(3, walk=0.3))

story = {"audio": "audio/homework.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
