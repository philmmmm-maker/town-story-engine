"""Writes story.json for 'Fib Bounce'. usage: python3 projects/fib_bounce/make_story.py (from the studio folder)"""
import os, math, random
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

fd = lambda a, b: int((W[b]["t"] - W[a]["t"]) * 30)
dur = lambda a, b: W[b]["t"] - W[a]["t"]
SND = lambda f, t="pop_b", g=0: {"type": t, "at": f, "gain": g}
PLATE = lambda x, y, z: [dict(shape="ball", pos=[x, y, z], size=[1.7, 0.14, 1.7], color="#f4f2ee"), dict(shape="ball", pos=[x - 0.3, y + 0.1, z + 0.2], size=[0.2, 0.1, 0.2], color="#6a3a22")]
TOOTHBRUSH = lambda x, y, z: [dict(shape="box", pos=[x, y, z], size=[0.14, 1.1, 0.14], color="#3aa0e0"), dict(shape="box", pos=[x, y + 0.6, z + 0.08], size=[0.18, 0.25, 0.14], color="#f4f2ee")]
MANUAL_SFX.update({0: [SND(fd(0, 8), "whoosh_quick", 2), SND(fd(0, 8) + 2)], 9: [SND(fd(9, 10), "pop_b", 2)], 18: [SND(1, "pop_b", 3), SND(3, "whoosh_quick")],
                   25: [SND(1, "pop_b", 3), SND(fd(25, 26), "pop_b", 3), SND(fd(25, 26) + 2, "whoosh_quick")], 35: [SND(1, "whoosh_air", 2), SND(4, "crowd_panic", -4)],
                   41: [SND(fd(41, 43), "ding")], 48: [SND(fd(48, 51) + 6, "thud")]})

# 0 In this town, every time you tell a fib,  HOOK: brother springs up into the air
S("hook", at(0), "street", [A("bro", 0, -6, 6, "hollowShock", clips=[("armsUp", -1000)], talk=False, lift=[0.4, 2.6, 0])], med(0, -6, side=1.5, dist=13, ty=4.8, push=0.12, rise=3, shake=IMPACT(4)),
  crowds=TOWN(2, walk=0.3))
# 9 you bounce.
S("rule", at(9), "street", [A("ash", 0, -6, 8, "hollowShock", talk=False, lift=[0, 4.0, fd(9, 10) - 2])], med(0, -6, side=-1.5, dist=13, ty=4.6, push=0.05, rise=1.5, shake=IMPACT(fd(9, 10))),
  crowds=TOWN(3, walk=0.3))
# 11 My brother said he brushed his teeth.
S("teeth", at(11), "street", [A("bro", 0, -6, 6, "smug", clips=[("presentPlate", 13)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.06), vfx=[props(*TOOTHBRUSH(1.3, 4.0, -4.4))], crowds=TOWN(4, walk=0.3))
# 18 Boing!
S("boing1", at(18), "street", [A("bro", 0, -6, 6, "hollowShock", clips=[("armsUp", 1)], talk=False, lift=[0, 7.0, 1])], med(0, -6, side=1.2, dist=13, ty=5.2, push=0.03, rise=3, shake=IMPACT(1)))
# 19 He said he did his homework.
S("homework", at(19), "street", [A("bro", 0, -6, 6, "smug", clips=[("handUpQuick", 22)], lift=[2.2, 0, 0])], med(0, -6, side=-1.2, dist=13, ty=6.4, h=6.0, push=0.05), crowds=TOWN(5, walk=0.0, mood="stunned"))
# 25 Boing, boing!
S("boing2", at(25), "street", [A("bro", 0, -6, 6, "hollowShock", clips=[("armsUp", 1)], talk=False, lift=[2.2, 8.0, 1])], med(0, -6, side=1.4, dist=15, ty=7.5, h=6.0, push=0.03, rise=5, shake=IMPACT(1)))
# 27 Then he said he never ate the cake.
S("cake", at(27), "street", [A("bro", 0, -6, 6, "smug", clips=[("shrugOut", 30)], lift=[5.0, 0, 0])], med(0, -6, side=-1.2, dist=13, ty=9.2, h=8.6, push=0.05))
# 35 He bounced right over the houses.
S("houses", at(35), "street", [A("bro", 0, -8, 6, "hollowShock", clips=[("armsUp", -1000)], talk=False, lift=[5.0, 12.0, 0])], cam([0, 12, -8], [14, 6, 22], push=0.02, rise=10, fov=58),
  crowds=TOWN(6, walk=0.0, mood="stunned"))
# 41 Mom just held up the empty plate.
S("plate", at(41), "street", [A("mom", 0, -6, 6, "angryTalk", clips=[("presentPlate", 43)], talk=False)], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.06), vfx=[props(*PLATE(0, 3.5, -4.7))])
# 48 He floated back down.
S("down", at(48), "street", [A("bro", 1.4, -6.4, -15, "blank", talk=False, lift=[8.0, -8.0 / dur(48, 51), 0]), A("mom", -1.6, -6, 20, "angryTalk", talk=False, clips=[HELD("presentPlate")])],
  med(0, -6, side=1.0, dist=15, ty=6.0, h=5.0, push=0.03, rise=-1.5), vfx=[props(*PLATE(-1.6, 3.5, -4.7))])
# 52 Would you bounce today?
S("you", at(52), "street", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 53)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), crowds=TOWN(3, walk=0.3))

story = {"audio": "audio/fib_bounce.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
