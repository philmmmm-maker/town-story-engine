"""Writes story.json for 'Paper Birds'. usage: python3 projects/paperbirds/make_story.py (from the studio folder)"""
import os, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

NIGHT_K = {"lights": {"hemi": {"sky": "#6a70a0", "ground": "#2a2030", "intensity": 0.35}, "key": {"color": "#ffd8a0", "intensity": 1.0, "from": [-0.55, 0.6, 0.6], "shadow": True}}}
SCENES["kitchenN"] = dict(SCENES["kitchen"], lookOverrides=NIGHT_K)
DRESS["kitchenN"] = DRESS.get("kitchen", [])
PAPER = "#f8f6f0"
def DESK(x, z, pile=1.0, seed=1):
    r = random.Random(seed)
    it = [dict(shape="box", pos=[x, 2.2, z], size=[4.0, 0.25, 2.2], color="#8a5a3a")] + [dict(shape="box", pos=[x + sx, 1.05, z + sz], size=[0.3, 2.1, 0.3], color="#6a4228") for sx in (-1.8, 1.8) for sz in (-0.9, 0.9)]
    n = int(40 * pile)
    for i in range(n):
        h = 2.36 + i * 0.12 * pile ** 0.3
        w = max(0.4, 1.0 - i / max(n, 1) * 0.5)
        it.append(dict(shape="box", pos=[x + r.uniform(-0.3, 0.3) * w, h, z + r.uniform(-0.2, 0.2)], size=[1.3 * w + 0.3, 0.1, 1.0 * w + 0.2], color=PAPER if i % 3 else "#e8e4da", rotY=r.randint(-25, 25)))
    return props(*it)
def FLOCK(x, y, z, n=60, start=0, seed=1, speed=6, up=1.0, spread=1.0):
    r = random.Random(seed); it = []
    for i in range(n):
        a = r.uniform(0, 2 * math.pi)
        it.append(dict(shape="box", pos=[x + r.uniform(-1, 1) * spread, y + r.uniform(0, 1.5), z + r.uniform(-0.6, 0.6)], size=[0.7, 0.03, 0.5], color=PAPER, appear=start + r.randint(0, 8), start=start + r.randint(0, 8),
                       vel=[math.cos(a) * speed * 0.6, speed * up * r.uniform(0.6, 1.2), math.sin(a) * speed * 0.3 + 1], spin=[r.randint(-500, 500), r.randint(-300, 300), r.randint(400, 900)]))
    return props(*it)
def SKY(n=120, seed=7, w=40, drift=1.5):
    r = random.Random(seed)
    return props(*[dict(shape="box", pos=[r.uniform(-w, w) / 2, r.uniform(6, 22), r.uniform(-40, 0)], size=[0.7, 0.03, 0.5], color=PAPER,
                        vel=[drift + r.uniform(-0.5, 0.5), r.uniform(-0.3, 0.6), 0], spin=[r.randint(-400, 400), r.randint(-200, 200), r.randint(300, 800)]) for _ in range(n)])
D = (0.0, -4.4)
MANUAL_SFX.update({0: [{"type": "whoosh_air", "at": 0.3, "gain": 4}, {"type": "whoosh_quick", "at": 0.45}], 24: [{"type": "pop_soft", "at": 0.0}], 27: [{"type": "whoosh_short", "at": 0.0}],
                   38: [{"type": "whoosh_air", "at": 0.0, "gain": 6}, {"type": "riser", "at": 0.0, "gain": -6}], 39: [{"type": "whoosh_air", "at": 0.2}],
                   43: [{"type": "crowd_cheer", "at": 0.2, "dur": "shot", "gain": -12}]})

# 0 In this town, when you finish your homework, the pages fly away like birds.   HOOK: a boy slams his pen down and his pages burst into the sky
S("hook", at(0), "street", [A("ash", -0.4, -6.6, 0, "bigHappy", clips=[("armsUp", 6)], talk=False)], cam([0, 4.6, -6], [0.8, 4.6, 8], push=0.1, shake=IMPACT(8)),
  vfx=[DESK(*D, 0.3), FLOCK(0, 3.0, -4.4, 50, 8, 1), FLOCK(0, 3.0, -4.4, 40, 24, 2)], crowds=TOWN(2, walk=0.2, mood="stunned"))
S("bro", at(14), "kitchen", [A("bro", -2.6, -5.6, 15, "nervous", talk=False)], cam([0, 3.8, -5.5], [0.6, 4.8, 6.5], push=0.08), vfx=[DESK(*D, 0.8)])   # My brother never finished his homework.
S("mountain", at(20), "kitchen", [A("bro", -3.2, -6.2, 20, "worried", talk=False)], cam([0, 6, -5], [1.0, 6.0, 12], push=0.08, rise=1.5), vfx=[DESK(*D, 3.0, 5)])   # His desk was a mountain of paper.
S("mom", at(27), "kitchen", [A("mom", 0, -6.4, 0, "angryTalk", clips=[("handUpQuick", 28)])], close(0, -6.4, side=-0.8, push=0.1, shake=IMPACT(4)))   # Mom was mad.
S("night", at(30), "kitchenN", [A("bro", -2.6, -5.6, 15, "nervous", faces=[(34, "bigHappy")], clips=[("castForward", 31), ("armsUp", 35)], talk=False)],
  cam([0, 3.8, -5.5], [0.6, 4.8, 6.5], push=0.1), vfx=[DESK(*D, 2.2, 6)])   # Then one night, he finished all of it.
S("whoosh", at(38), "kitchenN", [A("bro", -2.4, -5.8, 20, "hollowShock", clips=[("armsUp", 38)], talk=False)], cam([0, 5, -5], [1.0, 5.0, 11], push=0.1, shake=RUMBLE(0, 30)),
  vfx=[DESK(*D, 0.1, 6), FLOCK(0, 3.0, -4.4, 90, 0, 3, 9, 1.0, 1.5)])   # Whoosh.
S("thousand", at(39), "street", [A("grandpa", -2, -6, 15, "hollowShock", talk=False), A("mom", 2, -6, -15, "hollowShock", talk=False)],
  cam([0, 9, -12], [0.5, 3.6, 8], push=0.08), vfx=[SKY(220, 7), FLOCK(0, 4, -14, 80, 0, 8, 7, 1.2, 6)], crowds=TOWN(3, walk=0.0, mood="stunned"))   # A thousand paper birds.
S("friday", at(43), "street", [A("teacher", 0, -6, 0, "laugh", clips=[("cheerLoop", 44)], talk=False)], cam([0, 8, -10], [1.0, 4, 9], push=0.08, rise=1), vfx=[SKY(320, 9)], crowds=SIDES(4, walk=0.2, mood="cheer"))   # Now every Friday, the sky turns white.
S("you", at(50), "street", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 51)])], close(0, -6, dist=8.0, push=0.05), vfx=[SKY(120, 11)], crowds=TOWN(3, walk=0.3))   # Have you finished your homework?

story = {"audio": "audio/paperbirds.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
