"""Writes story.json for 'Later Vines'. usage: python3 projects/later_vines/make_story.py (from the studio folder)"""
import os, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
GR = ["#3f9a3a", "#4fb045", "#2f7d2e", "#5cc24e"]
def VINE(x, z, f, tilt=35, y=3.2, fall=None):
    """a vine across the front of an actor at (x, z): stem plus leaves, popping in at f; fall=frame it drops off"""
    k = dict(appear=f); m = {} if fall is None else dict(vel=[0, -7, 0.6], start=fall, floor=0.08, spin=[0, 0, 140])
    it = [dict(shape="box", pos=[x, y, z + 0.8], size=[0.2, 2.8, 0.12], color="#2f6d2a", rotZ=tilt, **k, **m)]
    import math
    for i, t in enumerate((-1.0, -0.35, 0.3, 0.95)):
        dx, dy = -math.sin(math.radians(tilt)) * t, math.cos(math.radians(tilt)) * t
        it.append(dict(shape="box", pos=[x + dx + (0.25 if i % 2 else -0.25), y + dy, z + 0.86], size=[0.45, 0.28, 0.08], color=GR[i % 4], rotZ=tilt + (40 if i % 2 else -40), **k, **m))
    return it
def BUSH(seed, x, z, f0, f1, n=60, fall=None):
    r = random.Random(seed); out = []
    for i in range(n):
        px, py, pz = r.uniform(-2.6, 2.6), r.uniform(0.6, 5.6), r.uniform(-1.6, 1.8)
        if py > 3.7 and abs(px) < 1.6 and pz > -0.6: continue          # keep the face clear
        m = {} if fall is None else dict(vel=[r.uniform(-1.5, 1.5), -8, r.uniform(-0.5, 1.5)], start=fall + r.randint(0, 6), floor=0.5)
        out.append(dict(shape="ball", pos=[x + px, py, z + pz], size=[r.uniform(1.0, 1.7)] * 3, color=GR[r.randrange(4)], appear=r.randint(f0, f1), **m))
    return out
PAPER = lambda x, y, z: [dict(shape="box", pos=[x, y, z], size=[1.1, 0.06, 1.4], color="#f4f4ee", rotX=60), dict(shape="box", pos=[x, y + 0.01, z + 0.02], size=[0.8, 0.07, 0.08], color="#4a6ad0", rotX=60)]
LAUNDRY = lambda x, y, z: [dict(shape="box", pos=[x, y + 0.18 * i, z], size=[1.3, 0.18, 0.9], color=c) for i, c in enumerate(["#e8403a", "#3a8ae8", "#f5d63a", "#f4f4ee"])]
GROW = lambda f, g=-4: SND(f, "pop_soft", g)
MANUAL_SFX.update({0: [GROW(fd(0, 9))], 13: [GROW(fd(13, 16))], 22: [GROW(fd(22, 24) + 5 * i, -6) for i in range(3)],
                   30: [SND(fd(30, 36), "riser", -2)], 36: [GROW(fd(36, 41) + 3 * i, -4 - i) for i in range(5)], 43: [SND(fd(43, 51), "whoosh_air", -2), SND(fd(43, 51) + 8, "pop_c", -4)]})
SK = "street"

# 0 HOOK: Ash says later, a vine grows on him
S("hook", at(0), SK, [A("ash", 0, -6, 0, "deadpan", talk=True)], cam([0, 4.6, -6], [1.2, 4.9, 4], push=0.1),
  vfx=[props(*VINE(0, -6, fd(0, 9)))], crowds=TOWN(2, walk=0.2))
# 13 My brother said later to his homework. One vine.
S("homework", at(13), SK, [A("bro", 0, -6, 0, "deadpan", clips=[HELD("presentPlate")])], cam([0, 4.4, -6], [1.2, 4.8, 3.5], push=0.05),
  vfx=[props(*PAPER(0.4, 3.0, -4.6), *VINE(0, -6, fd(13, 16), tilt=-35, y=3.6))])
# 22 Mom said later to the laundry. Three vines.
S("laundry", at(22), SK, [A("mom", 0, -6, 0, "deadpan", clips=[HELD("presentPlate")])], cam([0, 4.6, -6], [1.2, 5.0, 4.5], push=0.05),
  vfx=[props(*LAUNDRY(0.4, 2.9, -4.6), *VINE(0, -6, fd(22, 24), 35), *VINE(0, -6, fd(22, 24) + 5, -35, 3.4), *VINE(0.2, -6, fd(22, 24) + 10, 10, 2.4))])
# 30 Then Grandpa said later all day,
S("allday", at(30), SK, [A("grandpa", 0, -6, 0, "deadpan")], cam([0, 4.8, -6], [1.2, 5.2, 5], push=0.06),
  vfx=[props(*VINE(0, -6, 0, 35), *VINE(0, -6, fd(30, 33), -35, 3.4), *VINE(0, -6, fd(30, 34), 10, 2.4), *VINE(0, -6, fd(30, 35), -15, 3.0))])
# 36 and he turned into a giant bush.
S("bush", at(36), SK, [A("grandpa", 0, -6, 0, "hollowShock", talk=False)], cam([0, 4.0, -6], [1.6, 5.2, 9], push=0.04),
  vfx=[props(*BUSH(1, 0, -6, 0, fd(36, 41)))], crowds=TOWN(4, walk=0.0, mood="stunned"))
# 43 So he finally got up, and the vines fell right off.
S("off", at(43), SK, [A("grandpa", 0, -6, 0, "bigHappy", faces=[(51, "laugh")], clips=[("armsUp", 49)], talk=False)], cam([0, 4.0, -6], [1.6, 5.2, 9], push=0.04),
  vfx=[props(*BUSH(1, 0, -6, -10, -10, fall=fd(43, 50)))], crowds=TOWN(5, cheer=0.6, walk=0.0))
# 54 What do you say later to?
S("you", at(54), SK, [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 56)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/later_vines.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
