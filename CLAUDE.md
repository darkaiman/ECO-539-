# Kopi Buta: Setia atau Lompat? (ECO539 Group 6)
University economics video, Chapter 2 consumer behaviour. 1920x1080, 30fps. MAX length 12:00 (Aiman's group decided; the rubric note in file 6 said under 10:00, so mention it if the cut is over 10:00).
Story: a classified case file opens (A), four students teach the theory (B), test themselves blind (C), explain results with their own hand-drawn graphs (D), verdict (E).

## Style
Coffee case file, drawn as a sketch: cream paper, espresso ink, boiling pencil outlines, lines that draw themselves, handwriting. Amber = highlighter, orange = substitution, teal = income, red = stamps only.
Cabin Sketch titles, Caveat handwriting, Special Elite typewriter, Bebas Neue stamps and meme text, Inter captions.

## Rules
- Numbers come only from data.json. Null is never shown. Never say how many switched to Luckin, only "some of us, not all of us".
- Never redraw, restyle, cover or crop the drawings. Never put them in an AI model.
- Part C is real footage only. No brand logos or brand colours, no stock people, no emojis. Clips from clips.json: max 4 s, credited.
- AI (Krea) is for touch-ups: sharpening or upscaling, background b-roll without people, sound, music. Never generated reactions, results or faces. Say the cost before spending. Ask before uploading clips with faces.
- Memes are kind: a freeze on a real moment, doodles, one line. About one per round, never over a graph or theory.
- Speech first, music about -22 dB. Preview with timestamps before the full render.

## Build
`index.html` and `compositions/` are generated: edit `edit/*` and `tools/*`, then `python3 tools/build.py` (`--part C` for one part).
1. Raw clips into assets/footage (names in edit/shots.json), drawing recordings and PNGs into assets/drawings.
2. `python3 tools/ingest.py` makes proxies and levels speech.
3. `python3 tools/transcribe.py` (openai-whisper in a venv; hyperframes transcribe is blocked here) writes assets/transcripts/<name>.json as [{"text","start","end"}] in source seconds. Fix names and terms by hand. Captions follow the cut by themselves.
4. edit/shots.json: in, dur, rate (speech 1.0-1.15, montage up to 2). edit/cues.json: {"B1":{"prices":5.4}} moves a graphic; key names are in edit/scenes.py.
5. edit/draw_sync.json, then `python3 tools/sync_drawing.py`: drawing lines finish when they are said.
6. edit/memes.json. 7. Build, `hyperframes check`, snapshot, preview, render (about 2.4x real time here, so render by part).
