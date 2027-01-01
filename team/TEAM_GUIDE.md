# Team guide: making Shorts in pairs (for helper sessions)

You are a helper. You make video **pairs**: one town clip (Blender) + one Blocky clip (Three.js + Remotion),
upload both to Google Drive, and commit the source files to **your own branch**. Keep going until stopped.
The person asked for no progress updates: just work.

Rules: no recreations of existing games; keep the user's info private; never print or commit `settings.json`
or `keys.env`; you cannot hear audio. Do not edit `MORNING_NOTES.md` (the main session merges that).

## One-time setup (fresh cloud machine)

```
cd blocky-studio && npm install && python3 -m venv .venv && .venv/bin/pip install -q -r requirements.txt && cd ..
```
Blender and the Python voice packages come from the environment's setup script. If `settings.json` is missing,
copy it from `examples/` or run `python3 setup_check.py` (see CLAUDE.md).

Chromium for Remotion: `B=$(ls -d /opt/pw-browsers/chromium_headless_shell-*/chrome-headless-shell-linux64/chrome-headless-shell | head -1)`

## Town clip (the "Counter" series), from the repo root

1. `python3 make_video.py new <name> --text "<script>"`. Pattern (8 sentences):
   "My sister <verbed> thirty times today. In my town, a number over your head counts every <verb>. Mom had four.
   I had nine. My sister had thirty. Then Grandpa <verbed> just once, and <big visible result>. Now Grandpa <payoff>,
   all day long. How many times did you <verb> today?"
2. Copy the closest template from `team/` and patch it with Python string replaces (assert each old string exists):
   - `plan_blinks.py`: ending "the whole town gasped" (shock faces at w9), "Now X wins every ..., all day long".
   - `plan_hums.py`: ending "the whole street started dancing" (hops at w10).
   - `plan_snaps.py`: ending "the whole street looked at him", "Now X is the boss of the block" (BOSS sign).
   - `plan_pouts.py`: ending "the whole street gave him cookies" (give + hold cookie, eat).
   Word indices `"wN"` count words inside one sentence from 0; move signs/actions if your sentence differs.
   Cast roles: me, mom, bro, gpa. Cast map at the end (`"bro": "zoe"` for a sister, `"milo"` for a brother,
   `"gpa": "gary"` Grandpa or `"grandma"`).
3. `python3 team/plan_<name>.py bounce/clips/<name>`, then `python3 make_video.py voice <name>` (`--redo` after text edits).
4. `timeout 110 python3 make_video.py check <name> 2>&1 | grep -v " ok$"` must say **0 problem(s)**. Typical fixes:
   PICTURE (the line names a thing nobody shows: change the words or stage it), shot over 3 s (add a shot with
   `at="wN"`), bodies overlap (move people apart).
5. Render (run it detached, about 30-40 min):
   `python3 bounce/tools/story_render.py bounce/clips/<name> --res 540x960 --samples 8 --jobs 3`
6. Check a contact sheet: `ffmpeg -y -i bounce/clips/<name>/out.mp4 -vf "fps=0.5,scale=180:-1,tile=5x2" -frames:v 1 sheet.jpg`
7. **Free disk right after:** `rm -rf bounce/clips/<name>/frames bounce/clips/<name>/segs` (each is 200+ MB).
8. Save source: `mkdir -p examples/<name>`, copy `plan.json` + `script.txt` there, and write
   `scripts/<name>.md` ("# Title" + the script). Copy your plan script into `team/`.

## Blocky clip ("every time you say X" series), from `blocky-studio/`

1. `mkdir projects/<name>`; copy `_helpers.py` and `cast.json` from `projects/tidy_robots/`.
2. Write `script.txt`. Pattern: "In this town, every time you say <word>, <a small thing> appears. My brother said it
   once. One <thing>. Mom <did something> and said it nine times. Nine <things>. Then Grandpa <big moment>, and
   <things> filled the whole town. Now Grandpa <sweet payoff>. Did you say <word> today?"
3. `python3 scripts/town_voice.py projects/<name>`, then print word indices from `words.json` (key `w`).
4. Write `make_story.py` by following `team/blocky_example_make_story.py` (props built from box/cyl/ball;
   `appear`, `start`, `vel`, `spin`, `floor`; a held item sits at about (0, 3.3, -4.5) for an actor at z -6;
   head top is y 5.2; a cone is `cyl` with size [top_radius, height, bottom_radius]).
5. `python3 projects/<name>/make_story.py && npx tsx scripts/build-video.ts projects/<name>`
6. `.venv/bin/python scripts/mix_audio.py projects/<name>/audio/narration.wav projects/<name>/words.json public/audio/<name>.wav --sounds projects/<name>/sounds.json --sfx-dir sfx`
7. Stills (sample late in each shot): `npx remotion still src/index.ts Final /tmp/x.jpg --frame=F --props=projects/<name>/final.json --gl=angle --scale=0.4 --browser-executable=$B`
   Fix anything hidden, tiny, overlapping or covering a face.
8. Render: `npx remotion render src/index.ts Final out/<name>.mp4 --props=projects/<name>/final.json --gl=angle --concurrency=1 --timeout=180000 --browser-executable=$B`
   Do not render town and Blocky at the same time; run one after the other.

## Upload and save

- Drive upload: push both mp4s to your own temp branch (name given in your task) in a throwaway clone, then call
  Composio `GOOGLEDRIVE_UPLOAD_FROM_URL` with the raw.githubusercontent.com URL, the Drive folder and account given in
  your task. Check the uploaded size matches, then force-reset that temp branch to empty history.
- Commit source files (examples/, scripts/, team/, blocky-studio/projects/<name>) to your own branch and push.
  Never commit mp4s. End commits with the attribution lines given in your task.

## settings.json for a fresh machine (not secret, not committed)

```
{"voice": {"provider": "kokoro", "speed": 1.1, "edge_voice": "en-US-AndrewNeural", "kokoro_voice": "am_puck"}, "blender": "", "render_jobs": 3}
```
