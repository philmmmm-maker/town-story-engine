"""Writes story.json for 'Hiccup Float'. usage: python3 projects/hiccups/make_story.py (from the studio folder)"""
import os, math
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

WATER, DEEP = "#4a9ee0", "#2f78c4"
def FENCE(z, x0=-6, x1=6):
    return [dict(shape="box", pos=[x, 1.6, z], size=[0.35, 3.2, 0.35], color="#f4efe6") for x in range(x0, x1 + 1, 2)] + \
           [dict(shape="box", pos=[(x0 + x1) / 2, y, z], size=[x1 - x0, 0.3, 0.2], color="#f4efe6") for y in (1.0, 2.5)]
POND = lambda x, z, r: [dict(shape="cyl", pos=[x, 0.04, z], size=[2 * r, 0.08], color=WATER), dict(shape="cyl", pos=[x, 0.05, z], size=[r, 0.08], color=DEEP)]
CUP = lambda x, y, z: [dict(shape="cyl", pos=[x, y, z], size=[0.45, 0.7], color="#bfe2ff")]
POP = lambda *fs, t="pop", g=0: [{"type": t, "at": f, "gain": g} for f in fs]
MANUAL_SFX.update({0: POP(6, 30), 5: POP(4, t="pop_b"), 16: POP(0, g=3), 26: POP(0, g=3), 33: POP(22, t="whoosh_quick"), 42: POP(0, t="whoosh_air"),
                   46: [{"type": "splash", "at": 0, "gain": 3}], 39: POP(4, t="pop_soft")})
BX, BZ = 0, -6

# 0 In this town, every hiccup  HOOK: brother already floating up, jolted by hiccups
S("hook", at(0), "street", [A("bro", BX, BZ, 6, "hollowShock", clips=[("armsUp", -1000)], talk=False, lift=[0.6, 1.3, 0])], med(BX, BZ, side=1.5, dist=12, ty=4.6, push=0.15, rise=2, shake=IMPACT(6)))
# 5 makes you float a little higher.
S("rule", at(5), "street", [A("ash", 0, -6, 8, "worried", talk=False, lift=[0, 0.7, 4])], med(0, -6, side=-1.5, dist=12, ty=4.2, push=0.06, shake=IMPACT(4)), crowds=TOWN(3, walk=0.3))
# 11 My brother got the hiccups.
S("got", at(11), "street", [A("bro", BX, BZ, 6, "worried")], close(BX, BZ, side=1.2, push=0.08))
# 16 Hic.
S("hic1", at(16), "street", [A("bro", BX, BZ, 6, "hollowShock", talk=False, lift=[0, 3.0, 0])], med(BX, BZ, side=1.2, dist=12, ty=5.6, push=0.05, shake=IMPACT(0)))
# 17 He floated over the fence.
S("fence", at(17), "street", [A("bro", BX, BZ, 6, "nervous", clips=[("armsUp", -1000)], talk=False, lift=[1.8, 1.4, 0])], med(BX, BZ, side=2.0, dist=13, ty=5.0, push=0.05), vfx=[props(*FENCE(BZ + 1.8))])
# 22 Mom gave him water.
S("water", at(22), "street", [A("mom", -1.8, -6, 25, "worried", clips=[("reachForward", 23)]), A("bro", 1.8, -6.5, -20, "nervous", talk=False, lift=[3.4, 0.2, 0])],
  med(0, -6, side=1.0, dist=14, ty=5.2, push=0.05), vfx=[props(*CUP(-0.6, 3.6, -5.2))])
# 26 Hic.
S("hic2", at(26), "street", [A("bro", BX, BZ, 6, "hollowShock", talk=False, lift=[3.6, 5.0, 0])], med(BX, BZ, side=1.2, dist=14, ty=8.6, h=6.5, push=0.05, shake=IMPACT(0)))
# 27 Now he was above the roofs.
S("roofs", at(27), "street", [A("bro", -9, -26, 30, "hollowShock", clips=[("armsUp", -1000)], talk=False, lift=[17, 0.4, 0])], cam([-9, 20, -26], [4, 12, -2], push=0.05), crowds=TOWN(4, walk=0.2, mood="stunned"))
# 33 Grandpa jumped out and yelled boo.
S("boo", at(33), "street", [A("grandpa", 0, -6, 0, "angryTalk", faces=[(38, "scream")], clips=[("armsUp", 38)], lift=[0, 0, 0])], close(0, -6, side=-1.2, push=0.1, shake=IMPACT(int((W[38]["t"] - W[33]["t"]) * 30))))
# 39 The hiccups stopped.
S("stopped", at(39), "street", [A("bro", -9, -26, 30, "deadpan", talk=False, lift=[19, 0, 0])], cam([-9, 22, -26], [-4, 21, -14], push=0.05))
# 42 And he fell
S("fall", at(42), "street", [A("bro", 0, -6, 10, "scream", clips=[("armsUp", -1000)], talk=False, lift=[14, -24, 0])], cam([0, 8, -6], [3, 5, 12], push=0.0))
# 46 into the river.
S("splash", at(46), "street", [A("bro", 0, -6, 10, "hollowShock", talk=False, lift=[-2.6, 0, 0])], med(0, -6, side=1.5, dist=12, ty=2.4, h=3.4, push=0.05, shake=IMPACT(0)),
  vfx=[props(*POND(0, -6, 5)), STEAM((0, 0.6, -6), 18, 3, color="#e8f4ff", op=0.8)])
# 49 What stops your hiccups?
S("you", at(49), "street", [A("ash", 0, -6, 6, "smug", clips=[("handUpQuick", 50)])], med(0, -6, side=1.2, dist=12, ty=4.4, push=0.05), crowds=TOWN(3, walk=0.3))

story = {"audio": "audio/hiccups.wav", "names": [], "sfx": [], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
