"""Writes story.json for 'Lie Balloons'. usage: python3 projects/balloons/make_story.py (from the studio folder)"""
import os, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

REDS = ["#e0302a", "#d8241e", "#f04a3a", "#c81c22"]
def BALLOON(x, z, y=7.8, appear=None, vy=0.0, head=5.5, col=0, drift=0.0):
    """a red balloon on a string; head = where the string ends (top of the liar's head)"""
    c = REDS[col % 4]; mv = {} if not (vy or drift) else dict(vel=[drift, vy, 0], start=appear or 0)
    ap = {} if appear is None else dict(appear=appear)
    s = y - 0.55 - head
    return [dict(shape="ball", pos=[x, y, z], size=[1.15, 1.4, 1.15], color=c, **ap, **mv),
            dict(shape="cyl", pos=[x, y - 0.74, z], size=[0.06, 0.16, 0.14], color=c, **ap, **mv),
            dict(shape="cyl", pos=[x, head + s / 2, z], size=[0.025, s], color="#f0f0f0", **ap, **mv)]
def BUNCH(x, z, n, head=5.5, seed=1, appear=None, vy=0.0, stagger=3):
    r = random.Random(seed); it = []
    for i in range(n):
        bx = x + r.uniform(-1.0, 1.0) * min(1, n / 3); by = 7.6 + r.uniform(0, 1.6) * min(1, n / 3)
        it += BALLOON(bx, z + r.uniform(-0.4, 0.4), by, None if appear is None else appear + i * stagger, vy, head, i)
    return it

KIT = (0.0, -6.0)
MANUAL_SFX.update({0: [{"type": "whoosh_air", "at": 0.2, "gain": 2}], 9: [{"type": "pop", "at": 0.5}], 24: [{"type": "pop", "at": 0.05}],
                   33: [{"type": "pop", "at": 0.05}, {"type": "pop_b", "at": 0.35}],
                   47: [{"type": "pop", "at": 0.0}, {"type": "pop_b", "at": 0.1}, {"type": "pop_c", "at": 0.2}, {"type": "pop", "at": 0.3}, {"type": "pop_b", "at": 0.4}, {"type": "pop_c", "at": 0.5}, {"type": "pop", "at": 0.6}],
                   49: [{"type": "whoosh_air", "at": 0.1}], 54: [{"type": "crowd_cheer", "at": 0.3, "dur": "shot", "gain": -16}], 70: [{"type": "pop", "at": 0.2}]})
BX, BZ = 0.0, -6.0

# 0 In this town, every time you tell a lie,   HOOK: a boy already floating up under a bunch of balloons
S("hook", at(0), "street", [A("bro", BX, BZ, 10, "hollowShock", clips=[("armsUp", -1000)], talk=False, lift=[1.0, 0.9, 0])],
  cam([0, 6.5, -6], [1.5, 2.6, 9], push=0.1, rise=2.0), vfx=[dict(props(*BUNCH(BX, BZ, 10, 5.5, 3)), follow=0)], crowds=TOWN(2, walk=0.0, mood="stunned"))
# 9 a red balloon floats out of your head.
S("rule", at(9), "street", [A("ash", 0, -6, 8, "smug", talk=False)], med(0, -6, side=1.5, dist=12, ty=5.0, push=0.06), vfx=[props(*BALLOON(0, -6, 6.6, 8, 1.2))], crowds=TOWN(3, walk=0.3))
# 17 My brother said he brushed his teeth.
S("teeth", at(17), "kitchen", [A("bro", *KIT, 10, "smug")], med(*KIT, side=1.5, dist=12, ty=5.0, push=0.06))
# 24 Pop. One balloon.
S("pop1", at(24), "kitchen", [A("bro", *KIT, 10, "hollowShock", talk=False)], med(*KIT, side=1.5, dist=12, ty=5.4, push=0.05, shake=IMPACT(1)), vfx=[props(*BALLOON(0.1, -6, 6.2, 0, 1.5))])
# 27 He said he did his homework.
S("homework", at(27), "kitchen", [A("bro", *KIT, 10, "smug", clips=[("handUpQuick", 28)])], med(*KIT, side=-1.5, dist=12, ty=5.4, push=0.06), vfx=[props(*BALLOON(0.2, -6, 8.2))])
# 33 Pop, pop.
S("pop2", at(33), "kitchen", [A("bro", *KIT, 10, "nervous", talk=False)], med(*KIT, side=1.5, dist=12.5, ty=5.6, push=0.05, shake=IMPACT(1)),
  vfx=[props(*BALLOON(0.2, -6, 8.2), *BALLOON(-0.6, -6, 6.2, 1, 1.6, col=1), *BALLOON(0.8, -6, 6.2, 10, 1.4, col=2))])
# 35 Then Mom asked, who ate the last cookie?
S("mom", at(35), "kitchen", [A("mom", 2.5, -6.5, -20, "angryTalk", clips=[("pointUp", 38)])], med(2.5, -6.5, side=-2, dist=11, push=0.08))
# 43 Not me, he said.
S("notme", at(43), "kitchen", [A("bro", *KIT, 10, "smug", clips=[("wave", 43)])], med(*KIT, side=1.5, dist=12.5, ty=5.6, push=0.06), vfx=[props(*BUNCH(0, -6, 3, seed=4))])
# 47 Ten balloons.
S("ten", at(47), "kitchen", [A("bro", *KIT, 10, "hollowShock", clips=[("armsUp", 47)], talk=False)], med(*KIT, side=2, dist=14, ty=6.0, push=0.08, shake=RUMBLE(0, 30)),
  vfx=[props(*BUNCH(0, -6, 3, seed=4)), props(*BUNCH(0, -6, 7, seed=5, appear=0, stagger=3))])
# 49 His feet left the ground.
S("lift", at(49), "kitchen", [A("bro", *KIT, 10, "hollowShock", clips=[("armsUp", -1000)], talk=False, lift=[0, 1.4, 4])],
  cam([0, 6.5, -6], [2, 3.2, 12], push=0.06, rise=2.5), vfx=[dict(props(*BUNCH(0, -6, 10, seed=6)), follow=0)])
# 54 Now he floats over the town, still saying, it wasn't me.
S("town", at(54), "street", [A("bro", 0, -8, 15, "smug", clips=[("wave", 60)], lift=[7.0, 0.15, 0])],
  cam([0, 11, -8], [3, 6, 10], push=0.08, rise=1.5), vfx=[dict(props(*BUNCH(0, -8, 10, seed=6)), follow=0)], crowds=SIDES(4, walk=0.1, mood="stunned"))
# 65 Have you ever told a lie?
S("you", at(65), "street", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 66)])], med(0, -6, side=1.2, dist=11.5, ty=5.2, push=0.05), vfx=[props(*BALLOON(0, -6, 6.4, 46, 1.3))], crowds=TOWN(3, walk=0.3))

story = {"audio": "audio/balloons.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
