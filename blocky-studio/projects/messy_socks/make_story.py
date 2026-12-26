"""Writes story.json for 'Messy Socks'. usage: python3 projects/messy_socks/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
SC = [("#e8403a", "#f4f4ee"), ("#3a8ae8", "#f5d63a"), ("#4cc45a", "#f4f4ee"), ("#9a5ae0", "#f06ab0"), ("#f59a2a", "#3a8ae8"), ("#f4f4ee", "#e8403a")]
def SOCK(x, z, f, s=1.0, col=0, yaw=0, tilt=0, drop=8.0, land=0.0):
    """an L-shaped sock that falls from `drop` above and lands lying flat at height `land`"""
    a, b = SC[col % len(SC)]
    c, sn = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    y = land + 0.2 * s
    def it(lx, lz, size, colr):
        wx, wz = x + lx * c + lz * sn, z - lx * sn + lz * c
        d = dict(shape="box", pos=[wx, y + drop, wz], size=size, color=colr, rotY=yaw, appear=f)
        if drop: d.update(vel=[0, -14, 0], start=f, floor=y)
        return d
    return [it(0, 0, [0.5 * s, 0.4 * s, 1.4 * s], a), it(0, -0.62 * s, [0.54 * s, 0.42 * s, 0.22 * s], b), it(0, -0.3 * s, [0.54 * s, 0.42 * s, 0.14 * s], b),
            it(0.3 * s, 0.58 * s, [1.1 * s, 0.4 * s, 0.5 * s], a), it(0.78 * s, 0.58 * s, [0.2 * s, 0.42 * s, 0.52 * s], b)]
def STORM(seed, n, f0, f1, x0, x1, z0, z1, skip_mid=False):
    r = random.Random(seed); out = []
    for i in range(n):
        x, z = r.uniform(x0, x1), r.uniform(z0, z1)
        if skip_mid and abs(x) < 2.0 and z > -8: continue
        out += SOCK(x, z, r.randint(f0, f1), r.uniform(1.3, 2.2), r.randrange(6), r.uniform(0, 180), 0, r.uniform(8, 16), r.uniform(0, 0.6))
    return out
STACK = lambda x, y, z: [dict(shape="box", pos=[x, y + 0.28 * i, z], size=[1.3, 0.26, 0.8], color=SC[i % 6][0]) for i in range(5)]
JUICE = [dict(shape="cyl", pos=[1.9, 0.03, -4.8], size=[1.1, 0.04], color="#f59a2a"), dict(shape="cyl", pos=[1.6, 0.25, -4.6], size=[0.25, 0.5], color="#d8eef8", rotZ=80)]
SHOES = [dict(shape="box", pos=[-2.4, 0.2, -4.6], size=[0.5, 0.4, 1.0], color="#c84a3a", rotY=30), dict(shape="box", pos=[2.6, 0.2, -4.2], size=[0.5, 0.4, 1.0], color="#c84a3a", rotY=-50)]
FLP = lambda f, g=-6: SND(f, "pop_soft", g)
MANUAL_SFX.update({0: [FLP(fd(0, 10) + 15, -4)], 15: [FLP(fd(15, 20) + 12)], 22: [FLP(fd(22, 27) + 12 + 5 * i, -8) for i in range(3)],
                   29: [SND(fd(29, 34), "riser", -2)], 36: [SND(0, "whoosh_air", 0)], 44: [SND(fd(44, 47), "whoosh_air", -4)], 49: [SND(fd(49, 53), "pop_c", -2)]})
SK = "street"

# 0 HOOK: Ash knocks something over, a sock falls from the sky
S("hook", at(0), SK, [A("ash", -0.6, -6, 6, "worried", clips=[("shrugOut", 7)])], cam([0, 3.8, -6], [1.6, 4.4, 6.5], push=0.1),
  vfx=[props(*SOCK(2.0, -5.0, fd(0, 10), 1.3, 0, 30))], crowds=TOWN(2, walk=0.2))
# 15 My brother spilled his juice. One sock.
S("juice", at(15), SK, [A("bro", -0.6, -6, 6, "worried")], cam([0, 3.8, -6], [1.6, 4.2, 5.5], push=0.05),
  vfx=[props(*JUICE, *SOCK(2.2, -5.2, fd(15, 20), 1.3, 1, -20))])
# 22 Mom left her shoes everywhere. Three socks.
S("shoes", at(22), SK, [A("mom", 0, -6, 6, "worried")], cam([0, 3.8, -6], [1.8, 4.6, 7], push=0.05),
  vfx=[props(*SHOES, *SOCK(-2.2, -5.2, fd(22, 27), 1.3, 2, 40), *SOCK(2.4, -5.4, fd(22, 27) + 5, 1.3, 3, -30), *SOCK(1.4, -4.4, fd(22, 27) + 10, 1.2, 4, 80))])
# 29 Then Grandpa made a mess all week,
S("week", at(29), SK, [A("grandpa", 0, -6, 6, "smug", clips=[("shrugOut", 31)])], cam([0, 4.4, -6], [1.6, 5.0, 6], push=0.06),
  vfx=[props(*SOCK(2.2, -5.2, fd(29, 31), 1.3, 5, 20), *SOCK(-2.3, -5.2, fd(29, 33), 1.3, 0, -40))])
# 36 and a sock blizzard covered the whole street.
S("blizzard", at(36), SK, [A("grandpa", 0, -6, 6, "hollowShock", talk=False)], cam([0, 4.0, -8], [2, 9, 10], push=0.03),
  vfx=[props(*STORM(1, 120, 0, fd(36, 43), -16, 16, -30, 2, skip_mid=True))], crowds=TOWN(4, walk=0.0, mood="stunned"))
# 44 So he finally cleaned up.
S("clean", at(44), SK, [A("grandpa", 0, -6, 6, "dotSmile", clips=[("reachForward", 45)])], cam([0, 4.0, -6], [1.6, 5.0, 9], push=0.05),
  vfx=[props(*STORM(2, 16, -10, -10, -8, 8, -14, -1, skip_mid=True))])
# 49 Now he has a lot of socks.
S("stack", at(49), SK, [A("grandpa", 0, -6, 6, "laugh", clips=[HELD("presentPlate")], talk=False)], cam([0, 4.8, -6], [1.4, 5.4, 6], push=0.05),
  vfx=[props(*STACK(0.4, 2.7, -4.4))], crowds=TOWN(5, cheer=0.4, walk=0.0))
# 56 Do you make messes?
S("you", at(56), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 57)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/messy_socks.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
