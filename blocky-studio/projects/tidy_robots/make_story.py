"""Writes story.json for 'Tidy Robots'. usage: python3 projects/tidy_robots/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
RB = ["#9aa4b0", "#7a8fa8", "#b0b8c0", "#8a9aa0"]
def ROBOT(x, z, f, s=1.0, col=0, drop=1.6, vel=None):
    """a small boxy robot facing the camera (+z); it pops down into place at frame f, or marches with `vel`"""
    c = RB[col % len(RB)]
    def it(dx, dy, dz, shape, size, colr, **e):
        d = dict(shape=shape, pos=[x + dx * s, dy * s + drop, z + dz * s], size=[v * s for v in size], color=colr, appear=f, **e)
        if vel: d.update(vel=list(vel), start=f)
        elif drop: d.update(vel=[0, -12, 0], start=f, floor=dy * s)
        return d
    return [it(-0.22, 0.3, 0, "box", [0.26, 0.6, 0.3], "#5a6470"), it(0.22, 0.3, 0, "box", [0.26, 0.6, 0.3], "#5a6470"),
            it(0, 0.95, 0, "box", [0.95, 0.8, 0.6], c), it(0, 0.95, 0.31, "box", [0.4, 0.3, 0.04], "#3a8ae8", glow=0.4),
            it(-0.62, 0.95, 0, "box", [0.2, 0.6, 0.24], c), it(0.62, 0.95, 0, "box", [0.2, 0.6, 0.24], c),
            it(0, 1.65, 0, "box", [0.7, 0.55, 0.55], c), it(-0.16, 1.68, 0.28, "ball", [0.14, 0.14, 0.06], "#7ef0ff", glow=1.0), it(0.16, 1.68, 0.28, "ball", [0.14, 0.14, 0.06], "#7ef0ff", glow=1.0),
            it(0, 2.1, 0, "cyl", [0.05, 0.35, 0.05], "#5a6470"), it(0, 2.3, 0, "ball", [0.14, 0.14, 0.14], "#e8403a", glow=1.0)]
def ARMY(f0, rows=6, cols=7):
    out = []
    for r in range(rows):
        for c in range(cols):
            x = (c - (cols - 1) / 2) * 1.9
            if abs(x) < 1.6 and r < 2: continue
            out += ROBOT(x, -12 - 2.2 * r, f0 + 2 * r, 1.15, r + c, 0, (0, 0, 1.6))
    return out
BEEP = lambda f, g=-5: SND(f, "pop_c", g)
SOCKS = [dict(shape="box", pos=[-1.4, 3.0, -4.6], size=[0.35, 0.9, 0.25], color="#e8403a", rotZ=-20), dict(shape="box", pos=[-1.0, 3.0, -4.6], size=[0.35, 0.9, 0.25], color="#3a8ae8", rotZ=20)]
DISH = [dict(shape="cyl", pos=[2.6, 1.0 + 0.16 * i, -4.6], size=[1.2, 0.12, 1.2], color="#f4f4f0") for i in range(6)]
GARAGE = [dict(shape="box", pos=[-6.5, 2.5, -12], size=[6, 5, 4], color="#c8b8a0"), dict(shape="box", pos=[-6.5, 1.8, -9.9], size=[4.4, 3.4, 0.1], color="#9aa4b0"),
          dict(shape="box", pos=[-3.2, 0.4, -8], size=[1.0, 0.8, 0.8], color="#c8a878"), dict(shape="box", pos=[-3.6, 1.2, -8.2], size=[0.8, 0.8, 0.8], color="#b89868")]
MANUAL_SFX.update({0: [BEEP(fd(0, 11))], 16: [BEEP(fd(16, 22))], 24: [BEEP(fd(24, 29)), BEEP(fd(24, 29) + 7, -7)], 31: [SND(fd(31, 36), "riser", -2)],
                   37: [SND(fd(37, 39), "whoosh_air", -2)] + [SND(fd(37, 39) + 8 * i, "pop_soft", -6) for i in range(6)], 46: [BEEP(fd(46, 48), -3)]})
SK = "street"

# 0 HOOK: a robot pops out next to Ash
S("hook", at(0), SK, [A("ash", -0.6, -6, 6, "bigHappy")], cam([0, 3.8, -6], [1.6, 4.0, 6.5], push=0.1),
  vfx=[props(*ROBOT(2.1, -4.8, fd(0, 11), 1.2))], crowds=TOWN(2, walk=0.2))
# 16 My brother picked up his socks. One robot.
S("socks", at(16), SK, [A("bro", -0.6, -6, 6, "dotSmile", clips=[HELD("presentPlate")])], cam([0, 3.8, -6], [1.6, 4.0, 6.5], push=0.05),
  vfx=[props(*SOCKS, *ROBOT(2.2, -4.6, fd(16, 22), 1.2, 1))])
# 24 Mom washed all the dishes. Two robots.
S("dishes", at(24), SK, [A("mom", -0.4, -6, 6, "dotSmile")], cam([0, 3.8, -6], [1.8, 4.2, 7.5], push=0.05),
  vfx=[props(*DISH, *ROBOT(-2.4, -4.6, fd(24, 29), 1.2, 2), *ROBOT(1.2, -3.6, fd(24, 29) + 7, 1.1, 3))])
# 31 Then Grandpa cleaned the whole garage,
S("garage", at(31), SK, [A("grandpa", 0, -6, 6, "laugh", clips=[("shrugOut", 33)])], cam([-2.0, 3.8, -8], [2.2, 4.6, 8.0], push=0.06), vfx=[props(*GARAGE)])
# 37 and an army of robots marched down the street.
S("army", at(37), SK, [A("grandpa", 0, -6, 6, "hollowShock", talk=False)], cam([0, 3.4, -10], [1.6, 7.0, 9.0], push=0.03),
  vfx=[props(*ARMY(0))], crowds=TOWN(4, walk=0.0, mood="stunned"))
# 46 Now they help him every Saturday.
S("saturday", at(46), SK, [A("grandpa", 0, -6, 6, "bigHappy", clips=[HELD("presentPlate")], talk=False)], cam([0, 4.0, -6], [1.6, 4.6, 8.5], push=0.05),
  vfx=[props(*ROBOT(-2.4, -4.8, -10, 1.2, 0, 0), *ROBOT(2.4, -4.8, -10, 1.2, 1, 0), *ROBOT(-4.0, -6.8, -10, 1.1, 2, 0), *ROBOT(4.0, -6.8, -10, 1.1, 3, 0))])
# 52 Did you clean up today?
S("you", at(52), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 53)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05),
  vfx=[props(*ROBOT(2.2, -4.6, -10, 1.1, 0, 0))], crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/tidy_robots.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
