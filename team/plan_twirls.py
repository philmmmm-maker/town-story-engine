"""Writes plan.json for twirls. Run: python3 plan_coins.py <clip dir>"""
import json, sys
clip = sys.argv[1]
plan = json.load(open(clip + "/plan.json"))
texts = [b["text"] for b in plan["beats"]]
WHITE, GOLD, GREEN = "#f8fafc", "#facc15", "#4ade80"
D, H = "driveway", "school_hall"


def tag(text, who, show=0, hide=None, color=GOLD, size=0.5, z=6.4, **k):
    d = {"text": text, "over": who, "show": show, "size": size, "color": color, "z": z, "sfx": "ui_pop"}
    if hide is not None: d["hide"] = hide
    d.update(k)
    return d


def shot(on, size="medium", az=0, height="chest", at=0):
    return {"on": on, "size": size, "height": height, "az": az, "at": at}


B = []
ORANGE, RED, BLUE, PINK = "#fb923c", "#f87171", "#60a5fa", "#f472b6"
def solo(who, signs, do, face, az=0, sfx=None):
    return dict(set=D, place={who: [0, 2.0, 0]}, do=do + [{"who": who, "do": "face", "face": face, "at": 0}], signs=signs, sfx=sfx or [], life=[2, 0], shots=[shot(who, "medium", az)])
F = lambda w, f, at=0: {"who": w, "do": "face", "face": f, "at": at}
SM = lambda w, at: [F(w, "joy", at)]
B.append(dict(set=D, place={"bro": [-1.0, 1.6, 10], "me": [3.2, 2.0, -30]},
              do=[F("bro", "sus"), {"who": "bro", "do": "look", "at": 0.3}, F("me", "bored")],
              signs=[tag("30", "bro", show="w3", color=ORANGE, size=0.5, shake=["w3", "w3+0.6"])], sfx=[["ui_pop", "w3", 0.5]], life=[2, 0],
              shots=[shot({"x": 1.0, "y": 1.8}, "wide", -15)]))
B.append(dict(set=D, place={"mom": [-4.4, 2.5, 40], "me": [0, 1.5, 0], "bro": [4.4, 2.5, -40]},
              do=[F("mom", "happy"), F("me", "happy"), F("bro", "sus", "w10")],
              signs=[tag("TWIRLS ?", w, show="w4", color=BLUE, size=0.3) for w in ("mom", "me", "bro")], sfx=[["ui_pop", "w4", 0.5]], life=[2, 0],
              shots=[shot({"x": 0, "y": 2.0}, "wide", 0), shot({"x": 0, "y": 2.0}, "wide", 15, at="w8")]))
B.append(solo("mom", [tag("5", "mom", show="w2", color=GREEN, size=0.65, shake=["w2", "w2+0.6"])], [{"who": "mom", "do": "pose", "pose": "shrug", "at": "w1"}], "happy", 10, [["ui_pop", "w2", 0.5]]))
B.append(solo("me", [tag("7", "me", show="w2", color=GREEN, size=0.65, shake=["w2", "w2+0.6"])], [{"who": "me", "do": "look", "at": "w1"}], "sus", -10, [["ui_pop", "w2", 0.5]]))
B.append(solo("bro", [tag("30", "bro", show="w3", color=ORANGE, size=0.7, shake=["w3", "w3+0.6"])], [{"who": "bro", "do": "look", "at": 0.1}], "sus", 0, [["ui_pop", "w3", 0.6]]))
# 5 Then Grandma smiled just once, and every flower on the street popped open.
B.append(dict(set=D, place={"mom": [-3.8, 1.0, 15], "gpa": [0, 3.4, 0], "bro": [3.8, 1.0, -15]},
              do=[F("gpa", "neutral"), F("gpa", "sus", "w2"), F("gpa", "smug", "w7"), {"who": "gpa", "do": "pose", "pose": "arms_crossed", "at": "w7"}]
                 + [F(w, "happy") for w in ("mom", "bro")] + [F(w, "shock", "w9") for w in ("mom", "bro")] + [{"who": w, "do": "pose", "pose": "hands_on_face", "at": "w9"} for w in ("mom", "bro")],
              signs=[tag("1", "gpa", show="w4", color=GOLD, size=0.5, shake=["w4", "w4+0.6"]), tag("WOW!", "gpa", show="w9", color=ORANGE, size=0.35, shake=["w9", "w9+0.8"])],
              sfx=[["ui_pop", "w4", 0.5], ["ui_pop", "w9", 0.6]], life=[2, 0],
              shots=[shot({"x": 0, "y": 2.0}, "wide", 0), shot({"x": 0, "y": 2.0}, "wide", -15, at="w7")]))
B.append(dict(set=D, place={"gpa": [-1.0, 3.0, 10], "mom": [3.6, 0.4, -25], "bro": [-4.6, 0.4, 25]},
              do=[F("gpa", "smug"), {"who": "gpa", "do": "pose", "pose": "flex_r", "at": "w2"}] + [{"who": w, "do": "pose", "pose": "hands_on_head", "at": "w4"} for w in ("mom", "bro")] + [F(w, "shock", "w4") for w in ("mom", "bro")],
              signs=[tag("ALL DAY", "gpa", show="w6", color=BLUE, size=0.35)], sfx=[["ui_pop", "w6", 0.5]], life=[2, 0],
              shots=[shot({"x": 0, "y": 2.0}, "wide", 0), shot({"x": 0, "y": 2.0}, "wide", 15, at="w4")]))
B.append(solo("me", [tag("?", "me", color=PINK, size=0.6, shake=["w2", "w2+0.6"])], [{"who": "me", "do": "point", "at": "w1"}], "grin", 0))

def TW(who, start, n=1, base=0):
    st = start if isinstance(start, str) else None
    out = []
    for k in range(n):
        for j, y in enumerate((120, 240, 0)):
            t = 0.25 * (3 * k + j)
            out.append({"who": who, "do": "turn", "yaw": base + y, "at": f"{st}+{t:.2f}" if st else start + t})
    return out
B[0]["do"] += TW("bro", 0.1, 3)
B[5]["do"] += TW("gpa", "w2", 1)
assert len(B) == len(texts), (len(B), len(texts))
for b, t in zip(B, texts): b["text"] = t
plan["beats"] = B
plan["cast"] = {"me": "mia", "mom": "mom", "bro": "milo", "gpa": "gary"}
json.dump(plan, open(clip + "/plan.json", "w"), indent=1)
print("ok", len(B))
