#!/usr/bin/env python3
"""Word timings for captions, per source clip. Needs: pip install openai-whisper
  python3 tools/transcribe.py [name ...] [--model small] [--language en]"""
import whisper, json, glob, os, argparse
ap = argparse.ArgumentParser(); ap.add_argument('names', nargs='*'); ap.add_argument('--model', default='small'); ap.add_argument('--language', default=None); A = ap.parse_args()
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); M = whisper.load_model(A.model)
HINT = 'Kopi buta, setia atau lompat. ZUS, Kenangan, Luckin, ringgit, budget line, indifference curve, MRS, substitution effect, income effect, price-consumption curve, marginal utility, utils. Aiman, Ainin, Neesa, Iskandar.'
for f in ([f'assets/footage/proxy/{n}.mp4' for n in A.names] or sorted(glob.glob('assets/footage/proxy/*.mp4'))):
    n = os.path.basename(f)[:-4]; out = f'assets/transcripts/{n}.json'
    if not A.names and os.path.exists(out): continue
    r = M.transcribe(f, word_timestamps=True, language=A.language, initial_prompt=HINT, condition_on_previous_text=False, fp16=False)
    w = [{'text': x['word'].strip(), 'start': round(float(x['start']), 3), 'end': round(float(x['end']), 3)} for s in r['segments'] if s['no_speech_prob'] < .8 for x in s['words']]
    json.dump(w, open(out, 'w'), ensure_ascii=False); print(f'{n} [{r["language"]}]: ' + r['text'].strip()[:200])
