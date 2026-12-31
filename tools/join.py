#!/usr/bin/env python3
"""Join rendered parts: join.py OUT.mp4 SOUND.wav PART1.mp4 PART2.mp4 ... Picture is copied, never re-encoded; sound comes from tools/mix.py."""
import subprocess, sys, os
out, snd, parts = sys.argv[1], sys.argv[2], sys.argv[3:]; tmp = out + '.txt'; open(tmp, 'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', tmp, '-i', snd, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '224k', '-movflags', '+faststart', out], check=True); os.remove(tmp)
