#!/usr/bin/env python3
"""Join rendered parts and add the theme stings: join.py OUT.mp4 PART1.mp4 PART2.mp4 ... Picture is copied, never re-encoded; sound is joined sample by sample."""
import json, re, subprocess, sys, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); out, parts = sys.argv[1], sys.argv[2:]
def probe(f, s, k): return subprocess.run(['ffprobe', '-v', 'error', '-select_streams', s, '-count_packets', '-show_entries', f'stream={k}', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip().strip(',')
CM = json.load(open('edit/cutmap.json')); st = {m[1]: float(m[2]) for m in re.finditer(r'<div id="(\w+)" data-comp[^>]*data-start="([\d.]+)"', open('index.html').read())}
S = json.load(open('edit/stings.json')); inp = []; fc = ''; tmp = out + '.txt'
open(tmp, 'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts))
for i, p in enumerate(parts):
    n = int(probe(p, 'v:0', 'nb_read_packets')); inp += ['-i', p]
    fc += f'[{i+1}:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=end_sample={n*1600},asetpts=N/SR/TB[p{i}];'
fc += ''.join(f'[p{i}]' for i in range(len(parts))) + f'concat=n={len(parts)}:v=0:a=1[main];'; mix = '[main]'
for i, g in enumerate(S['stings']):
    at = st[g['scene']] + sum(CM[k]['dur'] for k in g.get('after', [])) + g['plus']; d = g['dur']; assert d <= 4
    fc += f"[{len(parts)+1}:a]atrim={g['from']}:{g['from']+d},asetpts=PTS-STARTPTS,volume={g['gain']}dB,afade=t=in:d=0.03,afade=t=out:st={d-.5:.2f}:d=0.5,adelay={round(at*1000)}:all=1[s{i}];"; mix += f'[s{i}]'; print(f'sting at {int(at//60)}:{at%60:04.1f}')
k = len(S['stings']) + 1; fc += f'{mix}amix=inputs={k}:normalize=0:duration=first,alimiter=limit=0.89:level=0[a]'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', tmp, *inp, '-i', S['file'], '-filter_complex', fc, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '224k', '-movflags', '+faststart', out], check=True); os.remove(tmp)
