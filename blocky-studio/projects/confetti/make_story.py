"""Writes story.json for 'Clap Confetti'. usage: python3 projects/confetti/make_story.py (from the studio folder)"""
import os, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

PAIRS = [("#ff4fa0", "#ffd23a"), ("#4fb8ff", "#5ae07a"), ("#ff8a2a", "#b07aff")]
COLS = ["#ff4fa0", "#ffd23a", "#4fb8ff", "#5ae07a", "#ff8a2a", "#b07aff"]
def DUST(c, box, n=240, rise=1.2, size=0.18):
    return [{"type": "embers", "count": n // 3, "box": list(box), "centre": list(c), "rise": rise, "size": size, "hot": h, "cool": k, "gain": 1.0, "wind": [0.3, 0.2]} for h, k in PAIRS]
def BURST(x, y, z, start=0, n=26, seed=1, speed=7):
    r = random.Random(seed); it = []
    for i in range(n):
        a = r.uniform(0, 2 * math.pi); up = r.uniform(0.3, 1.0)
        it.append(dict(shape="box", pos=[x, y, z], size=[0.32, 0.03, 0.22], color=COLS[i % 6], appear=start, start=start,
                       vel=[math.cos(a) * speed * (1 - up * 0.5), up * speed, math.sin(a) * speed * 0.6 + 2], spin=[r.randint(200, 700), r.randint(100, 600), r.randint(200, 700)]))
    return props(*it)
def RAIN(cx, cz, n=60, seed=3, w=12, h=10):
    r = random.Random(seed)
    return props(*[dict(shape="box", pos=[cx + r.uniform(-w, w) / 2, r.uniform(2, 2 + h), cz + r.uniform(-4, 4)], size=[0.32, 0.03, 0.22], color=COLS[i % 6],
                        vel=[r.uniform(-0.6, 0.6), -r.uniform(1.0, 2.0), 0], spin=[r.randint(100, 400), r.randint(100, 400), r.randint(100, 400)]) for i in range(n)])
def PILE(cx, cz, w=10, d=3, seed=5, n=120):
    r = random.Random(seed)
    return props(*[dict(shape="box", pos=[cx + r.uniform(-w, w) / 2, r.uniform(0.05, 1.6), cz + r.uniform(-d, d) / 2], size=[0.32, 0.05, 0.22], color=COLS[i % 6],
                        rotX=r.randint(0, 90), rotY=r.randint(0, 180)) for i in range(n)])
STAGE = props(dict(shape="box", pos=[0, 0.3, -12], size=[16, 0.6, 6], color="#7a4a2e"), dict(shape="box", pos=[0, 6, -15], size=[16, 12, 0.5], color="#a3222a"),
              dict(shape="box", pos=[-7.2, 6, -14.6], size=[1.6, 12, 0.6], color="#7a161c"), dict(shape="box", pos=[7.2, 6, -14.6], size=[1.6, 12, 0.6], color="#7a161c"),
              dict(shape="box", pos=[0, 11.6, -14.5], size=[16, 1.2, 0.6], color="#d8b03a"),
              dict(shape="cyl", pos=[3.6, 2.6, -13], size=[0.5, 4.4], color="#7a4a2e"), dict(shape="cyl", pos=[3.6, 5.8, -13], size=[1.8, 3.0], color="#3a9a4a"))   # a cardboard tree
CLAP = ("cheerLoop", None)
GP, GM = (0.0, -6.0), (0.0, -6.0)
MANUAL_SFX.update({0: [{"type": "pop", "at": 0.25, "gain": 6}, {"type": "crowd_cheer", "at": 0.3, "dur": "shot", "gain": -12}], 18: [{"type": "pop", "at": 0.0, "gain": 6}, {"type": "pop_b", "at": 0.1}],
                   24: [{"type": "pop", "at": 0.0, "gain": 6}, {"type": "pop_c", "at": 0.1}], 27: [{"type": "pop", "at": 0.3}, {"type": "pop_b", "at": 0.4}, {"type": "pop_c", "at": 0.5}, {"type": "crowd_cheer", "at": 0.2, "dur": "shot", "gain": -8}],
                   32: [{"type": "pop_soft", "at": 0.2}]})

# 0 In this town, when you clap, confetti blasts out of your hands.   HOOK: grandpa claps and confetti explodes from his hands
S("hook", at(0), "plaza", [A("grandpa", *GP, 0, "laugh", clips=[("cheerLoop", 1)], talk=False)],
  cam([0, 4.4, -6], [0.6, 4.8, 8], push=0.12, shake=IMPACT(8)), vfx=[BURST(0, 4.2, -4.8, 8, 30, 1), BURST(0, 4.2, -4.8, 26, 24, 2)] + DUST((0, 6, -4), (8, 6, 4)), crowds=TOWN(2, walk=0.2, cheer=0.6))
S("play", at(12), "plaza", [A("ash", 0, -10.5, 0, "bigHappy", clips=[("wave", 13)], talk=False)], cam([0, 5, -12], [0.5, 5.4, 4], push=0.08), vfx=[STAGE])   # At my school play,
S("gpa", at(16), "plaza", [A("grandpa", *GP, 0, "bigHappy", faces=[(18, "laugh")], clips=[("cheerLoop", 17)], talk=False)],
  close(*GP, side=0.4, dist=9, ty=4.4, push=0.1, shake=IMPACT(12)), vfx=[BURST(0, 4.2, -4.8, 12, 30, 3)])   # Grandpa clapped. Pop.
S("everywhere", at(19), "plaza", [A("grandpa", -2.2, -6, 15, "laugh", talk=False), A("mom", 2.2, -6, -15, "hollowShock", talk=False)],
  cam([0, 4.4, -6], [0.6, 5.2, 9], push=0.08), vfx=[RAIN(0, -5, 70, 4)] + DUST((0, 7, -5), (14, 8, 6), rise=-1.0), crowds=TOWN(3, walk=0.1))   # Confetti everywhere.
S("gma", at(21), "plaza", [A("grandma", *GM, 0, "smug", faces=[(24, "laugh")], clips=[("cheerLoop", 23)], talk=False)],
  close(*GM, side=-0.4, dist=9, ty=4.4, push=0.1, shake=IMPACT(30)), vfx=[BURST(0, 4.2, -4.8, 30, 30, 5)])   # Then Grandma clapped. Pop.
S("more", at(25), "plaza", [A("grandpa", -2.2, -6, 15, "laugh", talk=False), A("grandma", 2.2, -6, -15, "bigHappy", talk=False)],
  cam([0, 4.4, -6], [0.6, 5.2, 9], push=0.08), vfx=[RAIN(0, -5, 110, 6), PILE(0, -4, 12, 6, 7, 60)] + DUST((0, 7, -5), (14, 8, 6), n=360, rise=-1.0), crowds=TOWN(3, walk=0.1))   # More confetti.
S("crowd", at(27), "plaza", [A("teacher", 0, -6, 0, "laugh", clips=[("cheerLoop", 27)], talk=False)],
  cam([0, 5, -14], [2, 8, 10], push=0.1, rise=2, shake=RUMBLE(6, 40)), vfx=[RAIN(0, -12, 160, 8, 26, 14), PILE(0, -8, 26, 12, 9, 120)] + DUST((0, 8, -14), (30, 12, 20), n=600, rise=-0.6),
  crowds=SIDES(4, walk=0.0, mood="cheer"))   # Then the whole crowd clapped.
S("stage", at(32), "plaza", [A("ash", 0, -10.5, 0, "deadpan", talk=False)], cam([0, 5, -12], [0.5, 5.4, 4], push=0.05),
  vfx=[STAGE, PILE(0, -8.5, 16, 3, 11, 260), RAIN(0, -9, 120, 12, 16, 10)] + DUST((0, 5, -8), (16, 8, 4), n=900, rise=-0.8, size=0.24))   # Nobody could see the stage.
S("waves", at(37), "plaza", [A("grandpa", -2.2, -6, 15, "happyArcs", clips=[("wave", 37)], talk=False), A("grandma", 2.2, -6, -15, "bigHappy", clips=[("wave", 38)], talk=False)],
  cam([0, 4.4, -6], [0.6, 5.2, 9], push=0.08), vfx=[PILE(0, -4, 12, 6, 13, 60)], crowds=TOWN(5, walk=0.1))   # Now everyone just waves.
S("you", at(41), "plaza", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 42)])], close(0, -6, dist=8.0, push=0.05), vfx=[PILE(0, -3, 8, 4, 15, 40)], crowds=TOWN(3, walk=0.3))   # Do you clap really loud?

story = {"audio": "audio/confetti.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
