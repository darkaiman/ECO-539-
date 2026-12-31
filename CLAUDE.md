# Kopi Buta: Setia atau Lompat? (ECO539 Group 6)
University economics video, Chapter 2 consumer behaviour. 1920x1080, 30fps. MAX length 12:00 (Aiman's group decided; the rubric note in file 6 said under 10:00, so mention it if the cut is over 10:00).
Story: a classified case file opens (A), four students teach the theory (B), test themselves blind (C), explain results with their own hand-drawn graphs (D), verdict (E).

## Style
Coffee case file, drawn as a sketch: cream paper, espresso ink, boiling pencil outlines, lines that draw themselves, handwriting. Amber = highlighter, orange = substitution, teal = income, red = stamps only.
Cabin Sketch titles, Caveat handwriting, Special Elite typewriter, Bebas Neue stamps and meme text, Inter captions.

## Rules
- Numbers come only from data.json. Null is never shown. Never say how many switched to Luckin, only "some of us, not all of us".
- Never redraw, restyle, cover or crop the drawings. Never put them in an AI model. Exceptions, to match the reference graphs Aiman sent: Graph 1's Y numbers (12, 8, 5, 3, 2, zero at the origin) and points A to E, made by `tools/fix_g1.py` (run once after every `sync_drawing.py D1`), and Graph 4's point A moved onto KM like his reference graph, made by `tools/fix_g4.py` (run once after `sync_drawing.py D3b`), and `tools/fix_g2_g5.py` (once after D2 and D3c): J label and JK legend on Graph 2, points 18, 6, 2 at their true height on Graph 5. The final graphs must show the reference answers.
- Part C is real footage only. No brand logos or brand colours, no stock people, no emojis. Clips from clips.json: max 4 s, credited (except the comedy clip before the end card: full length, Aiman's choice).
- AI (Krea) is for touch-ups: sharpening or upscaling, background b-roll without people, sound, music. Never generated reactions, results or faces. Say the cost before spending. Ask before uploading clips with faces.
- Memes are kind: a freeze on a real moment, doodles, one line. About one per round, never over a graph or theory. Six short clips from Aiman's meme compilation (Messi, penguin, cat; in the conclusion a dancing dog, crying cats and the penguin again; type `klip` in edit/memes.json) sit in a small taped photo that never hides a face.
- The intro (A2) is a detective mystery: cartoon Sherlock hat on Aiman, dark foggy room, louder mystery bed, until he says his name (`tools/detective/`).
- Speech first, music soft but audible under it (Aiman: about 11 dB below the voice). Preview with timestamps before the full render.

## Build
`index.html` and `compositions/` are generated: edit `edit/*` and `tools/*`, then `python3 tools/build.py` (`--part C` for one part). All cue times are seconds in the one original recording, so they follow the cut.
1. The recording (H.264 1080p30) goes to assets/footage/_utama.mp4. It is not in this public repo: faces.
2. `edit/cut.json` = which seconds to keep, crop, rate; `edit/words.json` = hand-corrected words. `python3 tools/cut.py` writes the clips, captions and edit/cutmap.json.
3. `edit/draw_sync.json` = which second of the drawing plays and when it is said. `python3 tools/sync_drawing.py` skips the app's colour windows (`tools/find_popups.py` finds them; run it on assets/drawings/synced/*.mp4, it must say clean).
4. `python3 tools/make_music.py` (original music). `edit/scenes.py` = the scenes, `edit/memes.json` = the memes.
5. Build, `hyperframes check`, snapshot, then render in parts with `--start/--end` on frame boundaries. `python3 tools/mix.py SOUND.wav` makes the whole soundtrack from the build (all voices levelled, music ducks under speech; music plan in `edit/stings.json`: the Pink Panther theme the group chose leads the teaser and the end card, original mystery bed elsewhere (`tools/make_mystery.py`), serious piano for the graphs (`tools/make_presentation.py`); beds sit about 11 dB under speech so they stay audible on a phone). `tools/join.py OUT.mp4 SOUND.wav PARTS...` joins them. A render uses about half the machine, so run two at once.
6. Teaser (A1, under 20 s) never gives the result away. AI coffee shots are `assets/footage/ai_*.mp4` (Krea, MiniMax H3 Max Turbo, 1080p, 222 units per 5 s): use the `ai()` helper. Aiman does not want an "AI-generated visual" label on screen; Krea is credited on the end card. The comedy clip sits just before the end card.
