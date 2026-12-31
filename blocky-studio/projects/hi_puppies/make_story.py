"""Writes story.json for 'Hi Puppies'. usage: python3 projects/hi_puppies/make_story.py (from the studio folder)"""
import os, random, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
SND = lambda f, t="pop_soft", g=0: {"type": t, "at": f, "gain": g}
FUR = [("#c8874a", "#7a4a22"), ("#f2e6d0", "#a8805a"), ("#5a3a22", "#2a1a10"), ("#e8c070", "#b07a3a")]
CATS = [("#9a9aa2", "#5a5a62"), ("#f2a24a", "#b0601a"), ("#2a2a2e", "#101012")]
def PET(x, z, f, s=1.0, fur=FUR[0], cat=False, vel=(0, 0, 0)):
    """a little puppy (or kitten) facing the camera (+z); pops in at frame f"""
    c, d = fur; k = dict(appear=f, start=f, vel=list(vel))
    out = [dict(shape="box", pos=[x, 0.55 * s, z], size=[0.6 * s, 0.5 * s, 0.9 * s], color=c, **k),
           dict(shape="box", pos=[x, 0.98 * s, z + 0.5 * s], size=[0.56 * s, 0.5 * s, 0.5 * s], color=c, **k),
           dict(shape="box", pos=[x, 0.86 * s, z + 0.78 * s], size=[0.26 * s, 0.18 * s, 0.1 * s], color=c if cat else "#f2e6d0", **k),
           dict(shape="ball", pos=[x, 0.92 * s, z + 0.84 * s], size=[0.1 * s] * 3, color="#ff8aa0" if cat else "#111111", **k),
           dict(shape="box", pos=[x, 0.75 * s, z - 0.52 * s], size=[0.1 * s, 0.1 * s, 0.3 * s], color=d, rotZ=0, **k)]
    out += [dict(shape="ball", pos=[x + dx * s, 1.06 * s, z + 0.76 * s], size=[0.11 * s] * 3, color="#111111", **k) for dx in (-0.13, 0.13)]
    out += [dict(shape="box", pos=[x + dx * s, 0.18 * s, z + dz * s], size=[0.14 * s, 0.36 * s, 0.14 * s], color=d, **k) for dx in (-0.2, 0.2) for dz in (-0.3, 0.3)]
    if cat: out += [dict(shape="box", pos=[x + dx * s, 1.3 * s, z + 0.5 * s], size=[0.16 * s, 0.16 * s, 0.08 * s], color=d, rotZ=45, **k) for dx in (-0.18, 0.18)]
    else:   out += [dict(shape="box", pos=[x + dx * s, 0.95 * s, z + 0.5 * s], size=[0.12 * s, 0.36 * s, 0.26 * s], color=d, **k) for dx in (-0.33, 0.33)]
    return out
def STAMPEDE(seed, n, f0=-10):
    r = random.Random(seed); out = []
    for i in range(n):
        out += PET(r.uniform(-9, 9), r.uniform(-40, -8), f0, r.uniform(1.0, 1.5), r.choice(FUR), vel=(0, 0, r.uniform(3.0, 5.5)))
    return out
MANUAL_SFX.update({0: [SND(fd(0, 10), "pop_c", -3)], 15: [SND(fd(15, 20), "pop_c", -3)],
                   22: [SND(fd(22, 30) + 4 * i, "pop_c", -5 - i * 0.4) for i in range(7)],
                   32: [SND(fd(32, 35) + 8 * i, "pop_soft", -6) for i in range(5)], 43: [SND(fd(43, 44), "riser", -2), SND(fd(43, 47), "whoosh_air", -1)],
                   49: [SND(fd(49, 56) + 5 * i, "pop_soft", -6) for i in range(3)]})
FCAM = lambda push=0.05: cam([0.4, 2.2, -5.5], [1.2, 4.2, 5.0], push=push)

# 0 HOOK: a puppy runs up to Ash
S("hook", at(0), "street", [A("ash", -0.6, -6.5, 8, "bigHappy", clips=[("wave", 7)])], FCAM(0.06),
  vfx=[props(*PET(1.2, -4.8, fd(0, 10), 1.0, FUR[0]))], crowds=TOWN(2, walk=0.2))
# 15 My brother said it once. One puppy.
S("bro", at(15), "street", [A("bro", -0.6, -6.5, 8, "dotSmile")], FCAM(), vfx=[props(*PET(1.2, -4.8, fd(15, 20), 1.0, FUR[1]))])
# 22 Mom said it to everyone at school pickup. Seven puppies.
S("mom", at(22), "plaza", [A("mom", 0, -7, 0, "laugh", clips=[("wave", 24)])], cam([0, 2.4, -6], [1.2, 4.4, 6.0], push=0.04),
  vfx=[props(*[p for i in range(7) for p in PET([-2.4, -1.6, -0.8, 0.8, 1.6, 2.4, 0.0][i], [-5.2, -4.6, -4.2, -4.2, -4.6, -5.2, -3.6][i], fd(22, 30) + 4 * i, 0.85, FUR[i % 4])])],
  crowds=TOWN(3, walk=0.2))
# 32 Then Grandma said hi to every single person at the park,
S("grandma", at(32), "plaza", [A("grandma", 0, -6, 0, "bigHappy", clips=[("wave", 34)])], cam([0, 3.0, -6], [1.6, 4.6, 9.0], push=0.06),
  vfx=[props(*[p for i in range(6) for p in PET([-3, -1.8, 1.8, 3, -2.4, 2.4][i], [-4.5, -3.6, -3.6, -4.5, -6.8, -6.8][i], fd(32, 35) + 9 * i, 0.9, FUR[i % 4])])], crowds=TOWN(4, walk=0.4))
# 43 and a thousand puppies came running.
S("stampede", at(43), "street", [A("grandma", 0, -4, 0, "hollowShock", clips=[HELD("armsUp")], talk=False)], cam([0, 1.5, -12], [2.0, 6.5, 8.0], push=0.06),
  vfx=[props(*STAMPEDE(2, 110))], crowds=TOWN(5, walk=0.0, mood="stunned"))
# 49 Now she says hello instead, and only kittens show up.
S("kittens", at(49), "street", [A("grandma", -0.6, -6.5, 8, "smug", clips=[("wave", 51)])], FCAM(0.04),
  vfx=[props(*[p for i in range(3) for p in PET([0.6, 1.6, 2.4][i], [-4.6, -5.4, -4.4][i], fd(49, 56) + 5 * i, 0.85, CATS[i], cat=True)])])
# 59 Did you say hi today?
S("you", at(59), "street", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 60)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), crowds=TOWN(3, walk=0.2))

story = {"audio": "audio/hi_puppies.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
