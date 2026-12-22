"""Writes story.json for 'Snack Footprints'. usage: python3 projects/footprints/make_story.py (from the studio folder)"""
import os, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

CYAN = "#5ae0ff"
def STEPS(p0, p1, n, f0=None, every=5, col=CYAN, side=0.28):
    """n glowing footprints from p0 to p1 (x, z), left/right; f0 = frame the first appears (None: already there)"""
    (x0, z0), (x1, z1) = p0, p1
    dx, dz = x1 - x0, z1 - z0; L = math.hypot(dx, dz) or 1; nx, nz = dz / L, -dx / L
    yaw = math.degrees(math.atan2(dx, dz)); it = []
    for i in range(n):
        t = i / max(1, n - 1); s = side * (1 if i % 2 else -1)
        d = dict(shape="box", pos=[x0 + dx * t + nx * s, 0.1, z0 + dz * t + nz * s], size=[0.45, 0.04, 0.9], rotY=yaw, color=col, glow=1.4)
        if f0 is not None: d["appear"] = f0 + i * every
        it.append(d)
    return it
JAR = [dict(shape="box", pos=[3.2, 1.6, -4.8], size=[1.6, 3.2, 1.4], color="#8a6040"),
       dict(shape="cyl", pos=[3.2, 4.0, -4.8], size=[0.6, 1.4], color="#cfe8f0", opacity=0.5), dict(shape="cyl", pos=[3.2, 4.8, -4.8], size=[0.65, 0.2], color="#c05030")] + \
      [dict(shape="cyl", pos=[3.2 + dx, 3.6 + dy, -4.8], size=[0.32, 0.1], rotX=80, color="#c8904a") for dx, dy in [(-0.2, 0), (0.2, 0.25), (0, 0.55)]]
TIP = lambda f0, n, every: [{"type": ["pop_soft", "click"][i % 2], "at": (f0 + i * every) / 30, "gain": -6} for i in range(n)]
NIGHTK = {"lookOverrides": {"lights": {"hemi": {"sky": "#4a5a8a", "ground": "#20202a", "intensity": 1.2}, "key": {"color": "#9ab0ff", "intensity": 1.8, "from": [-0.55, 0.6, 0.6], "shadow": True}}}}
MANUAL_SFX.update({0: TIP(4, 10, 6), 9: TIP(2, 6, 4), 13: TIP(6, 8, 6), 44: TIP(4, 8, 6)})

# 0 In this town, every time you sneak a snack,   HOOK: he tiptoes across a dark kitchen, steps lighting up behind him
S("hook", at(0), "kitchen", [A("bro", -5, -6, 90, "nervous", clips=[("walk", -1000)], talk=False, path=[{"f": 0, "pos": [-5, -6]}, {"f": 75, "pos": [2.5, -6]}])],
  cam([-1, 2.5, -6], [-1, 5.5, 6], push=0.06), vfx=[props(*STEPS((-5.6, -6), (2.2, -6), 13, 4, 6))], **NIGHTK)
# 9 you leave glowing footprints.
S("rule", at(9), "kitchen", [A("bro", 1.5, -8, 160, "nervous", talk=False)], cam([0, 0.6, -5], [1.2, 2.4, 3], push=0.05), vfx=[props(*STEPS((-0.4, 1.0), (1.4, -7.5), 8, 2, 4))], **NIGHTK)
# 13 Last night, my brother sneaked into the kitchen.
S("sneak", at(13), "kitchen", [A("bro", -6, -3, 60, "nervous", clips=[("walk", -1000)], path=[{"f": 0, "pos": [-6, -3]}, {"f": 70, "pos": [-1, -6]}])],
  cam([-3, 3.5, -5], [1, 5, 6], push=0.06), vfx=[props(*STEPS((-6.4, -2.8), (-1.4, -5.8), 9, 6, 7))], **NIGHTK)
# 21 Glowing steps, all the way to the cookie jar.
S("jar", at(21), "kitchen", [A("bro", 2.0, -5.0, 90, "smug", clips=[("reachForward", 25)])], cam([1.5, 3.5, -5], [-1.5, 5.5, 9], push=0.06),
  vfx=[props(*STEPS((-6, -2), (1.4, -5.0), 12), *JAR)], **NIGHTK)
# 30 He said he was sleepwalking.
S("sleepwalk", at(30), "kitchen", [A("bro", 0, -6, 10, "eyesClosedTalk", clips=[("castForward", 30)])], med(0, -6, side=1.5, dist=12, ty=4.6, push=0.06), vfx=[props(*STEPS((-1, -2), (0.3, -5.6), 6))], **NIGHTK)
# 35 But the footprints went back and forth ten times.   (high view: the floor is covered in glowing steps)
S("tenx", at(35), "kitchen", [A("bro", 2.4, -5.4, -90, "nervous", talk=False)], cam([-1, 0, -5], [-1, 13, 4], push=0.04),
  vfx=[props(*sum([STEPS((-6, -2 - 0.6 * k), (2.0, -4.6 - 0.25 * k), 12, 2 + 3 * k, 1, side=0.24) for k in range(6)], []), *JAR)], **NIGHTK)
# 44 Mom just followed them to his room.
S("mom", at(44), "kitchen", [A("mom", 0.5, -10, 0, "angryFrown", clips=[("walk", -1000)], talk=False, path=[{"f": 0, "pos": [0.5, -10]}, {"f": 42, "pos": [-0.5, -4.5]}])],
  cam([0, 3.0, -5], [2.5, 4.8, 6], push=0.06), vfx=[props(*STEPS((0.5, -10.5), (-0.6, -2.0), 12))], **NIGHTK)
# 51 Do you sneak snacks at night?
S("you", at(51), "night", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 52)])], med(0, -5, side=1.2, dist=12, ty=3.8, push=0.05), vfx=[props(*STEPS((-0.6, -1.5), (0, -5.6), 6, 4, 4))])

story = {"audio": "audio/footprints.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
