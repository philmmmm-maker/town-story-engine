"""Writes story.json for 'Don't Yell Near The Volcano'. usage: python3 projects/volcano/make_story.py (from the studio folder)"""
import os
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "_helpers.py")).read())

VOLC_SHADOW = {"focus": [0, 0, -200], "extent": 260}
SCENES.update({
    "volcano":   dict(set="volcano", setParams={"erupt": False}, look="DAY_SUN", lookOverrides=FOG, shadow=VOLC_SHADOW),
    "volcanoE":  dict(set="volcano", setParams={"erupt": True}, look="DAY_SUN", lookOverrides=FOG, shadow=VOLC_SHADOW),
    "volcanoN":  dict(set="volcano", setParams={"erupt": False, "lavaGlow": 3, "houses": {"lit": 0.8}}, look="NIGHT_EMBER", lookOverrides=NIGHT_L, shadow={"focus": [0, 0, -8], "extent": 40}),
    "volcanoNE": dict(set="volcano", setParams={"erupt": True, "lavaGlow": 3, "houses": {"lit": 0.8}}, look="NIGHT_EMBER", lookOverrides=NIGHT_L, shadow={"focus": [0, 0, -8], "extent": 40}),
})
UP = lambda x=0, z=0, **kw: cam([x, 30, -240], [x + 2, 3.2, z + 14], push=0.06, **kw)       # low, looking up at the cone
BABY = lambda x, z: [dict(shape="cyl", pos=[x, 3.0, z], size=[0.55, 1.3], color="#f4f0e6", rotZ=90), dict(shape="box", pos=[x + 0.85, 3.05, z], size=[0.6, 0.6, 0.6], color="#e8b896")]
TOE_BOX = props(dict(shape="box", pos=[0.9, 0.5, -5.2], size=[1.6, 1.0, 1.2], color="#8a6a48", rotY=15))
BALL = props(dict(shape="cyl", pos=[2.6, 0.5, -1.5], size=[0.5, 1.0], color="#f4f2ee"), dict(shape="box", pos=[-1, 2.2, -12], size=[8, 0.3, 0.3], color="#f4f2ee"),
             dict(shape="box", pos=[-5, 1.1, -12], size=[0.3, 2.2, 0.3], color="#f4f2ee"), dict(shape="box", pos=[3, 1.1, -12], size=[0.3, 2.2, 0.3], color="#f4f2ee"))
ROOF = props(dict(shape="box", pos=[0, -1.2, 0.5], size=[14, 2.4, 9], color="#a83a2a", rotX=-12), dict(shape="box", pos=[0, -0.05, -3.6], size=[14.4, 0.3, 0.6], color="#7a2a1e"))
FIREBALLS = lambda: {"type": "fireballs", "count": 8, "from": [-30, 13, -32], "velocity": [0.8, 0.02, 0.0], "spread": [4, 6, 10], "size": 3.0, "every": 5}
FIREWORKS = lambda: [{"type": "embers", "count": 600, "box": [60, 30, 20], "centre": [0, 30, -70], "size": 0.45, "gain": 3.0},
                     {"type": "fireballs", "count": 8, "from": [0, 12, -70], "velocity": [0.0, 0.9, 0.0], "spread": [26, 6, 8], "size": 2.6, "every": 4}]
MANUAL_SFX.update({0: [{"type": "thunder", "at": 0, "gain": 2}], 33: [{"type": "thunder", "at": 0}], 72: [{"type": "thunder", "at": 0, "gain": -3}],
                   85: [{"type": "crowd_panic", "at": 0, "dur": "shot", "gain": 2}], 89: [{"type": "crowd_panic", "at": 0, "dur": "shot", "gain": -2}],
                   63: [{"type": "crowd_cheer", "at": 0, "gain": -2}], 129: [{"type": "riser_burst", "at": 0, "lead": 1.2}, {"type": "crowd_cheer", "word": 133}],
                   134: [{"type": "crowd_cheer", "at": 0, "dur": "shot", "gain": -4}], 21: [{"type": "pop_soft", "at": 0}], 44: [{"type": "pop_b", "at": 0}]})

# 0 In this world, if you yell, the volcano erupts.      HOOK: Boom screams, the volcano blows behind him
S("yell", at(0), "volcanoE", [A("boom", 0, 0, 0, "scream", clips=[("pointUp", 0)], talk=False)],
  cam([0, 6, -40], [0, 3.4, 11], push=0.12, shake=RUMBLE(fr(7), 40)), vfx=[EMBERS((0, 10, -12), 260, 0.3)], sound="hit")
S("cone", at(9), "volcano", [], UP(), sound="whoosh")                                              # You see, it hears everything.
S("whisper", at(14), "street", [A("grandpa", -1.4, -6, 50, "worried", talk=[14, 16]), A("teacher", 1.4, -6, -50, "neutralTalk", faces=[(16, "worried")])],
  med(0, -6, side=0, push=0.2), crowds=TOWN(1))                                                     # So everyone whispers.
S("teacher", at(17), "plaza", [A("teacher", 0, 0, 10, "worried", clips=[("handUpQuick", 17)])], med(0, 0, push=0.2),
  crowds=[crowd([-9, -14, 9, -8], 10, "water", 0, 0, 3)])                                            # Teachers whisper.
S("grandpa", at(19), "street", [A("grandpa", 0, -6, -10, "dotSmile")], close(0, -6, push=0.2), crowds=TOWN(2))   # Grandpas whisper.
S("baby", at(21), "kitchen", [A("mom", -4, -3, 20, "worried", faces=[(23, "nervous")], clips=[HELD("presentPlate")], talk=False)],
  cam([-3.6, 3.9, -3], [3.5, 4.6, 6], push=0.15), vfx=[props(*BABY(-2.6, -2.2))])                   # Even babies cry in whispers.
S("me", at(26), "street", [A("boom", 0, -6, 8, "smug")], med(0, -6, whip=-9, push=0.22), crowds=TOWN(3), sound="whoosh")   # Then there's me.
S("born", at(29), "kitchen", [A("boom", -4, -3, 15, "scream", talk=False), A("mom", 0.2, -1.8, 230, "hollowShock")],
  cam([-3.4, 4.2, -3], [1.6, 4.4, 6.5], push=0.15, shake=IMPACT(fr(32) - fr(29))), sound="hit")     # I was born screaming.
S("blew", at(33), "volcanoE", [], UP(shake=RUMBLE(0, 60)))                                            # The volcano blew its top
S("noname", at(38), "kitchen", [A("mom", -4, -3, 15, "hollowShock", faces=[(41, "blank")])], close(-4, -3, push=0.1),
  vfx=[EMBERS((-4, 10, -8), 120, 0.15)])                                                            # before I even had a name.
S("boomname", at(44), "kitchen", [A("mom", -2.2, -4, 20, "dotSmile", talk=[44, 47]), A("boom", 2.2, -4, -20, "deadpan", talk=False)],
  cam([0, 4.1, -4], [0.6, 4.5, 8.5], push=0.14))                                                     # Mom calls me Boom.
S("holdit", at(48), "street", [A("boom", 0, -6, 8, "nervous", faces=[(51, "grittedAngry")])], close(0, -6, push=0.2), crowds=TOWN(4))   # Every day, I hold it in.
S("toe", at(54), "street", [A("boom", -3, -6, None, "neutralTalk", faces=[(56, "grittedAngry")], clips=[("walk", -1000)], path=[{"word": 54, "pos": [-3, -6]}, {"word": 56, "pos": [0, -6]}], talk=False)],
  cam([-0.5, 2.6, -6], [1.5, 2.8, 4], push=0.1, shake=IMPACT(fr(56) - fr(54))), vfx=[TOE_BOX], crowds=TOWN(5), sound="hit")   # When I stub my toe,
S("in1", at(59), "street", [A("boom", 0, -6, 8, "grittedAngry", faces=[(61, "nervous")])], close(0, -6, side=-1.6, push=0.1), crowds=TOWN(5))   # I hold it in.
S("soccer", at(63), "plaza", [A("pal", -2.6, -1, 25, "bigHappy", clips=[("cheerLoop", 63)], talk=False), A("boom", 0.8, -1, -10, "nervous", clips=[("armsUp", 65)])],
  med(-0.8, -1, side=0, dist=13, push=0.2), vfx=[BALL], crowds=[crowd([-12, -9, 12, -4], 14, "fire", 0, 0.8, 7, mood="cheer")])   # When we win at soccer,
S("in2", at(68), "plaza", [A("boom", 0.8, -1, -10, "happyArcs", faces=[(70, "nervous")], clips=[HELD("armsUp")])], close(0.8, -1, push=0.08))   # I hold it in.
S("rumble", at(72), "volcanoN", [], UP(shake=RUMBLE(fr(77) - fr(72), 70)))                            # Then one night, the volcano started rumbling on its own.
S("nobody", at(82), "night", [A("grandpa", -1.6, -6, 30, "worried", look=[0, -0.05]), A("teacher", 1.6, -6, -30, "blank", faces=[(84, "worried")], look=[0, -0.05])],
  med(0, -6, side=0, push=0.2), crowds=TOWN(6, mood="worried"))                                     # Nobody had yelled.
S("panic", at(85), "night", [A("mom", 0, -4, 0, "scream", clips=[("armsUp", 86)], talk=False)], wide(0, -10, side=6, dist=24, h=7, push=0.25),
  crowds=TOWN(7, mood="panic", walk=0.9, run=True))                                                 # The whole town panicked.
S("fireballs", at(89), "night", [], cam([2, 12, -30], [4, 3, 8], push=0.1, shake=RUMBLE(0, 50)), vfx=[FIREBALLS(), EMBERS((0, 14, -20))],
  crowds=TOWN(8, mood="panic", walk=0.9, run=True))                                                 # Fireballs flew over the houses.
S("realize", at(94), "night", [A("boom", 0, -6, 8, "blank", faces=[(96, "worried")], look=[0.03, -0.03])], close(0, -6, push=0.15), vfx=[EMBERS((0, 12, -12), 160, 0.15)])   # And I realized something.
S("notangry", at(98), "volcanoN", [], UP(x=-4))                                                      # It wasn't angry.
S("lonely", at(101), "night", [A("boom", 0, -6, 8, "worried")], close(0, -6, side=-1.6, push=0.12))  # It was lonely.
S("heard", at(104), "night", [A("boom", 0, -6, 8, "neutralTalk", faces=[(111, "worried")])], med(0, -6, push=0.2), crowds=TOWN(9, mood="worried", walk=0))   # It only ever heard us when we yelled.
S("roof", at(112), "volcanoN", [A("boom", 0, 0, 0, "worried", faces=[(119, "scream")], clips=[("armsUp", 120)], talk=False)],
  cam([0, 6, -20], [1.5, 2.2, 10], push=0.12, shake=IMPACT(fr(120) - fr(112))), vfx=[ROOF], sound="hit")   # So I climbed onto the roof, and I yelled the loudest hello in history.
S("stopped", at(126), "volcanoN", [], UP(x=3))                                                      # The rumbling stopped.
S("fireworks", at(129), "volcanoN", [A("boom", 0, 0, 20, "bigHappy", clips=[("cheerLoop", 131)], talk=False)], cam([0, 9, -40], [0, 3.4, 12], push=0.1), vfx=FIREWORKS() + [ROOF])   # And the volcano shot fireworks.
S("friday", at(134), "volcanoN", [A("mom", -2.4, -2, 15, "scream", clips=[("armsUp", 140)], talk=False), A("boom", 2.4, -2, -15, "laugh", clips=[("cheerLoop", 141)], talk=False)],
  cam([0, 8, -30], [0.6, 3.2, 12], push=0.15), vfx=FIREWORKS(), crowds=[crowd([-14, -12, 14, -5], 30, "fire", 0, 0.9, 11, mood="cheer")])   # Now every Friday night, the whole town yells together.
S("momloud", at(143), "volcanoN", [A("mom", 0, -2, 10, "scream", clips=[("armsUp", -990)], talk=False)], close(0, -2, push=0.08), vfx=FIREWORKS()[:1])   # Mom yells the loudest.
S("you", at(147), "night", [A("boom", 0, -6, 4, "smug", clips=[("handUpQuick", 148)])], close(0, -6, dist=7.6, push=0.12))   # What would you yell?

story = {"audio": "audio/volcano.wav", "names": ["Boom", "Mom"], "sfx": ["BOOM"], "endHoldFrames": 32, "shots": shots}
json.dump(story, open(os.path.join(HERE, "story.json"), "w", encoding="utf-8"), indent=1)
print(len(shots), "shots")
