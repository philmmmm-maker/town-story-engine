"""Writes story.json for 'Rainbow Laugh'. usage: python3 projects/rainbow/make_story.py (from the studio folder)"""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

BANDS = ["#ff3b3b", "#ff9a2e", "#ffe23a", "#4fd46a", "#3aa0ff", "#7a5cff"]
def RAINBOW(cx, cy, cz, r=1.6, w=0.16, seg=16, yaw=0, glow=0.6):
    """a half-circle rainbow standing up, centred at (cx, cy, cz); outer band red. yaw turns it about the vertical axis"""
    it, cy_, sy = [], math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    for b, col in enumerate(BANDS):
        rr = r - b * w
        for k in range(seg):
            a = math.pi * (k + 0.5) / seg
            dx, dy = rr * math.cos(a), rr * math.sin(a)
            it.append(dict(shape="box", pos=[cx + dx * cy_, cy + dy, cz - dx * sy], size=[rr * math.pi / seg * 1.15, w, w], color=col, rotZ=math.degrees(a) + 90, rotY=yaw, glow=glow))
    return props(*it)
HEADBOW = lambda x, z, r=1.6: RAINBOW(x, 6.0, z, r)
TV = props(dict(shape="box", pos=[-2.8, 2.4, -3.8], size=[3.2, 2.2, 0.6], color="#2a2a30", rotY=55), dict(shape="box", pos=[-2.55, 2.45, -3.62], size=[2.8, 1.8, 0.05], color="#58a8ff", glow=1.2, rotY=55),
           dict(shape="box", pos=[-2.8, 0.65, -3.8], size=[2.4, 1.3, 1.0], color="#7a5632", rotY=55))
GM, GP, BRO = (0.0, -6.4), (0.0, -6.4), (-2.2, -6.6)
MANUAL_SFX.update({0: [{"type": "pop", "at": 0.3}, {"type": "bell_pop", "at": 0.35}], 17: [{"type": "click", "at": 0.1}], 23: [{"type": "whoosh_quick", "at": 0.4}],
                   29: [{"type": "pop_soft", "at": 0.35}], 31: [{"type": "bell_pop", "at": 0.1}], 34: [{"type": "riser_burst", "at": 0.3}, {"type": "pop", "at": 0.9}, {"type": "pop_b", "at": 1.1}, {"type": "pop_c", "at": 1.3}],
                   39: [{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -8}], 45: [{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -12}]})

# 0 In this town, every time you laugh, a rainbow pops over your head.   HOOK: a man bursts out laughing, a rainbow pops over his head
S("hook", at(0), "street", [A("teacher", 0, -6, 10, "laugh", clips=[("armsUp", 0)], talk=False)],
  med(0, -6, side=1.2, dist=11, ty=5.0, h=5.2, push=0.18, shake=IMPACT(8)), vfx=[HEADBOW(0, -6, 2.0)], crowds=TOWN(1, walk=0.3))
S("never", at(13), "kitchen", [A("grandma", *GM, 0, "deadpan", talk=False)], close(GM[0], GM[1], side=0.6, dist=8.0, push=0.08))   # My grandma never laughs.
S("cartoons", at(17), "kitchen", [A("grandma", 0.6, -6.6, -25, "deadpan", talk=False)], cam([-0.8, 4.0, -5.6], [2.4, 4.8, 4.6], push=0.08), vfx=[TV])   # Not at cartoons.
S("jokes", at(20), "kitchen", [A("bro", *BRO, 25, "laugh", clips=[("handUpQuick", 20)], talk=False), A("grandma", 2.2, -6.6, -25, "deadpan", talk=False)],
  cam([0, 4.2, -6.6], [0.3, 4.8, 3.4], push=0.1))   # Not at jokes.
S("dance", at(23), "kitchen", [A("grandpa", *GP, 0, "bigHappy", clips=[("cheerLoop", 25)], talk=False)], med(GP[0], GP[1], side=1.0, dist=10.5, push=0.08))   # Then Grandpa did a silly dance.
S("snort", at(29), "kitchen", [A("grandma", *GM, 0, "deadpan", faces=[(30, "mouthSmall")], talk=False)], close(GM[0], GM[1], side=-0.4, dist=7.2, push=0.25, shake=IMPACT(10)))   # Grandma snorted.
S("tiny", at(31), "kitchen", [A("grandma", *GM, 0, "happyArcs", talk=False)], close(GM[0], GM[1], side=0.3, dist=8.0, ty=5.2, push=0.1), vfx=[RAINBOW(GM[0], 6.1, GM[1], 0.9, 0.1)])   # A tiny rainbow.
S("hard", at(34), "kitchen", [A("grandma", *GM, 0, "laugh", clips=[("armsUp", 36)], talk=False)], close(GM[0], GM[1], side=0.6, dist=10.0, ty=5.8, h=5.4, push=0.05, shake=RUMBLE(0, 40)),
  vfx=[RAINBOW(GM[0], 6.0, GM[1], 2.4), RAINBOW(GM[0] - 2.6, 7.0, GM[1] - 1, 1.4, 0.12), RAINBOW(GM[0] + 2.6, 7.2, GM[1] - 1, 1.4, 0.12)])   # Then she laughed so hard,
S("sky", at(39), "street", [A("grandma", 0, -6, 0, "laugh", clips=[("cheerLoop", 39)], talk=False)], wide(0, -6, side=3, dist=24, h=6, ty=9, push=0.1),
  vfx=[RAINBOW(0, 6.0, -6, 2.4), RAINBOW(-14, 4, -40, 16, 1.6, 24, 0, 0.8), RAINBOW(10, 10, -60, 12, 1.2, 24, 0, 0.8), RAINBOW(-4, 14, -80, 9, 0.9, 20, 0, 0.8)],
  crowds=TOWN(3, cheer=0.6, walk=0))   # the whole sky turned into rainbows.
S("every", at(45), "kitchen", [A("grandpa", -2.2, -6.6, 20, "bigHappy", clips=[("cheerLoop", 45)], talk=False), A("grandma", 2.2, -6.6, -20, "laugh", talk=False)],
  cam([0, 4.6, -6.6], [0.3, 5.4, 4.4], push=0.1), vfx=[RAINBOW(2.2, 6.0, -6.6, 1.5)])   # Now Grandpa dances every day.
S("you", at(50), "kitchen", [A("grandma", *GM, 4, "happyArcs", clips=[("handUpQuick", 52)])], close(GM[0], GM[1], dist=8.4, ty=5.2, push=0.05), vfx=[RAINBOW(GM[0], 6.1, GM[1], 1.4)])   # What makes you laugh?

story = {"audio": "audio/rainbow.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
