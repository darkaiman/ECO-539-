#!/usr/bin/env python3
"""Raw clips -> edit-ready proxies: 1080p30, a keyframe every second, speech levelled to -16 LUFS.
  python3 tools/ingest.py            everything in assets/footage and assets/drawings
  python3 tools/ingest.py D_explain  only that one"""
import subprocess, sys, glob, os, json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); want = sys.argv[1:]
for folder in ('assets/footage', 'assets/drawings'):
    os.makedirs(f'{folder}/proxy', exist_ok=True)
    for f in sorted(sum((glob.glob(f'{folder}/*.{e}') for e in ('mp4', 'mov', 'MOV', 'MP4', 'm4v', 'mkv', 'webm')), [])):
        n = os.path.splitext(os.path.basename(f))[0]; out = f'{folder}/proxy/{n}.mp4'
        if (want and n not in want) or (not want and os.path.exists(out) and os.path.getmtime(out) > os.path.getmtime(f)): continue
        info = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', f]))
        aud = any(s['codec_type'] == 'audio' for s in info['streams'])
        v = 'scale=1920:1080:force_original_aspect_ratio=decrease:force_divisible_by=2,setsar=1,fps=30,format=yuv420p'
        cmd = ['ffmpeg', '-v', 'error', '-y', '-i', f, '-map', '0:v:0', '-vf', v, '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast', '-g', '30', '-movflags', '+faststart']
        if aud and folder.endswith('footage'): cmd += ['-map', '0:a:0', '-af', 'highpass=f=80,afftdn=nf=-28,loudnorm=I=-16:TP=-1.5:LRA=9', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k']
        subprocess.run(cmd + [out], check=True); print(f'{n}: {float(info["format"]["duration"]):.1f}s{"" if aud else "  (no sound)"} -> {out}')
