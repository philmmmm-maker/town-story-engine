"""Writes story.json for 'Snack Ants'. usage: python3 projects/snack_ants/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
def ANT(x, z, f=-10, s=1.0, yaw=0, mv=None):
    """a chunky cartoon ant on the ground facing yaw (0 = toward +z)"""
    k = dict(appear=f, **(mv or {}))
    fx, fz = math.sin(math.radians(yaw)), math.cos(math.radians(yaw))
    sx, sz = fz, -fx
    out = [dict(shape="ball", pos=[x - 0.45 * s * fx, 0.32 * s, z - 0.45 * s * fz], size=[0.55 * s, 0.45 * s, 0.7 * s], color="#1c1a1e", rotY=yaw, **k),
           dict(shape="ball", pos=[x, 0.3 * s, z], size=[0.35 * s, 0.35 * s, 0.4 * s], color="#262428", rotY=yaw, **k),
           dict(shape="ball", pos=[x + 0.38 * s * fx, 0.38 * s, z + 0.38 * s * fz], size=[0.4 * s] * 3, color="#1c1a1e", **k)]
    for side in (-1, 1):
        out.append(dict(shape="box", pos=[x + side * 0.28 * s * sx, 0.14 * s, z + side * 0.28 * s * sz], size=[0.06 * s, 0.06 * s, 0.75 * s], color="#111", rotY=yaw + 90, **k))
        out.append(dict(shape="box", pos=[x + 0.5 * s * fx + side * 0.12 * s * sx, 0.62 * s, z + 0.5 * s * fz + side * 0.12 * s * sz], size=[0.04 * s, 0.4 * s, 0.04 * s], color="#111", rotZ=side * 25, **k))
    return out
def COOKIE(x, y, z, r=0.5, rx=90):
    return [dict(shape="cyl", pos=[x, y, z], size=[r, 0.3 * r], color="#c08a48", rotX=rx)] + [dict(shape="box", pos=[x + dx * r, y + dy * r, z + 0.16 * r], size=[0.2 * r, 0.2 * r, 0.06], color="#3a2418") for dx, dy in ((0.35, 0.3), (-0.4, 0.1), (0.05, -0.45))]
CHIPS = lambda x, y, z: [dict(shape="box", pos=[x, y, z], size=[0.9, 1.2, 0.35], color="#e84a3a"), dict(shape="box", pos=[x, y + 0.7, z], size=[0.7, 0.25, 0.3], color="#f5d63a")]
STEP = lambda f, g=-8: SND(f, "pop_soft", g)
MANUAL_SFX.update({0: [STEP(fd(0, 10), -4)], 14: [STEP(fd(14, 19))], 21: [STEP(fd(21, 25) + 5 * i, -8) for i in range(3)],
                   27: [SND(fd(27, 33), "riser", -2)], 33: [SND(0, "whoosh_air", -2)], 43: [SND(fd(43, 53), "pop_c", -2)]})
SK = "street"

# 0 HOOK: Ash sneaks a snack, an ant appears and follows
S("hook", at(0), SK, [A("ash", -0.6, -6, 6, "smug", clips=[HELD("presentPlate")])], cam([0, 3.6, -6], [1.6, 4.4, 6.5], push=0.1),
  vfx=[props(*COOKIE(-0.2, 3.1, -4.7), *ANT(2.0, -5.2, fd(0, 10), 1.3, -60, dict(vel=[-0.5, 0, 0.0], start=fd(0, 10))))], crowds=TOWN(2, walk=0.2))
# 14 My brother sneaked a cookie. One ant.
S("cookie", at(14), SK, [A("bro", -0.6, -6, 6, "smug", clips=[HELD("presentPlate")])], cam([0, 3.6, -6], [1.6, 4.2, 5.5], push=0.05),
  vfx=[props(*COOKIE(-0.2, 3.0, -4.7), *ANT(2.0, -5.2, fd(14, 19), 1.3, -60))])
# 21 Mom sneaked some chips. Three ants.
S("chips", at(21), SK, [A("mom", 0, -6, 6, "smug", clips=[HELD("presentPlate")])], cam([0, 4.0, -6], [1.8, 4.6, 7], push=0.05),
  vfx=[props(*CHIPS(0.4, 3.4, -4.7), *ANT(-2.4, -5.0, fd(21, 25), 1.3, 60), *ANT(2.6, -5.0, fd(21, 25) + 5, 1.3, -60), *ANT(1.2, -4.4, fd(21, 25) + 10, 1.2, 180))])
# 27 Then Grandpa sneaked snacks all day,
S("allday", at(27), SK, [A("grandpa", 0, -6, 6, "smug", clips=[HELD("presentPlate")])], cam([0, 4.4, -6], [1.6, 5.0, 6], push=0.06),
  vfx=[props(*COOKIE(-0.6, 3.1, -4.7), *CHIPS(0.7, 3.4, -4.7), *ANT(2.3, -5.2, fd(27, 29), 1.3, -60), *ANT(-2.4, -5.2, fd(27, 31), 1.3, 60))])
# 33 and a giant ant parade followed him down the street.
L = fd(33, 43) / 30.0; V = 14.0 / L
S("parade", at(33), SK, [A("grandpa", 1.0, -10, None, "hollowShock", clips=[("runLeaning", -1000)], path=[{"u": 0, "pos": [1.0, -10]}, {"u": 1, "pos": [1.0, 4]}], talk=False)],
  cam([1, 3.5, -2], [8, 5, 13], push=0.02),
  vfx=[props(*sum([ANT(1.0 + 0.6 * math.sin(i * 1.7), -12.5 - 1.6 * i, -10, 1.2, 0, dict(vel=[0, 0, V], start=0)) for i in range(26)], []))], crowds=TOWN(4, walk=0.0, mood="stunned", z0=-40, z1=-14))
# 43 So he shared his snacks, and the ants had a picnic.
PICNIC = [dict(shape="box", pos=[0, 0.04, -3.2], size=[5.5, 0.08, 3.6], color="#d03a3a"), dict(shape="box", pos=[0, 0.05, -3.2], size=[5.6, 0.07, 0.4], color="#f4f4ee"), dict(shape="box", pos=[0, 0.05, -3.2], size=[0.4, 0.07, 3.7], color="#f4f4ee")]
S("picnic", at(43), SK, [A("grandpa", 0, -6.4, 6, "bigHappy", faces=[(48, "laugh")], clips=[("castForward", 45)])], cam([0, 3.4, -5], [1.4, 5.6, 7], push=0.04),
  vfx=[props(*PICNIC, *COOKIE(-1.2, 0.2, -3.0, 0.6, 0), *COOKIE(1.4, 0.2, -3.6, 0.6, 0), *COOKIE(0.2, 0.2, -2.2, 0.6, 0),
             *sum([ANT(2.6 * math.cos(a), -3.2 + 1.9 * math.sin(a), -10, 1.0, math.degrees(math.atan2(-math.cos(a), -math.sin(a)))) for a in [i * 0.52 for i in range(12)]], []))], crowds=TOWN(5, cheer=0.5, walk=0.0))
# 54 What snack would you sneak?
S("you", at(54), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 55)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/snack_ants.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
