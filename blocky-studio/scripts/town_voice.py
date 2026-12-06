"""Voice a Blocky project with the town-story-engine's free voice and word timings (no download needed).

    python3 scripts/town_voice.py projects/<name> [--target SECONDS]

Writes projects/<name>/audio/narration.wav and projects/<name>/words.json (the same format as align.py).
It makes a helper clip bounce/clips/_blocky_<name> in the parent town-story-engine folder.
"""
import argparse, json, os, shutil, subprocess, sys

ap = argparse.ArgumentParser()
ap.add_argument("project")
ap.add_argument("--target", type=float, default=None)
a = ap.parse_args()

proj = os.path.abspath(a.project)
name = os.path.basename(proj.rstrip("/"))
town = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
clip = os.path.join(town, "bounce", "clips", "_blocky_" + name)
text = open(os.path.join(proj, "script.txt"), encoding="utf-8").read().strip()

shutil.rmtree(clip, ignore_errors=True)
run = lambda *args: subprocess.run([sys.executable, "make_video.py", *args], cwd=town, check=True)
run("new", "_blocky_" + name, "--text", text)
run("voice", "_blocky_" + name, *(["--target", str(a.target)] if a.target else []))

os.makedirs(os.path.join(proj, "audio"), exist_ok=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(clip, "audio", "vo.wav"), "-ac", "1", "-ar", "48000",
                os.path.join(proj, "audio", "narration.wav")], check=True)
t = json.load(open(os.path.join(clip, "timings.json")))
words = [{"w": w, "t": round(s, 3), "end": round(e, 3)} for w, (s, e) in zip(t["words"], t["times"])]
json.dump({"speech_end": round(words[-1]["end"], 3), "words": words},
          open(os.path.join(proj, "words.json"), "w", encoding="utf-8"), indent=1)
print(f"{len(words)} words, speech ends at {words[-1]['end']:.2f} s -> {proj}/audio/narration.wav, words.json")
