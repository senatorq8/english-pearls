"""Add the teacher's own recordings from Voice Studio (docs/studio/) to the books.
Reads one or more .zip files saved by Voice Studio (each holds <key>.webm / .m4a / .ogg + takes.json),
cleans each take and writes docs/voice-t/<key>.mp3 (mono, 24 kHz, 48 kbit/s). A newer take replaces an older one.
Cleaning: low rumble cut, silence trimmed at both ends (a short pause is kept), loudness evened out to match the other voices.
Then run  npm run build  : the books use the teacher's voice wherever a clip exists, and the natural voice (Lily) for the rest.
Usage: python3 tools/voice-own.py voice-takes-20261124-2130.zip [more.zip ...]   (needs ffmpeg)
"""
import glob, json, os, re, subprocess, sys, tempfile, zipfile

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(R, 'docs', 'voice-t'); os.makedirs(OUT, exist_ok=True)
if len(sys.argv) < 2: sys.exit(__doc__)

texts = {}
for f in glob.glob(os.path.join(R, 'tools', 'voice', '*.json')):
    texts.update(json.load(open(f, encoding='utf8')))

# trim silence at the start, reverse, trim the end, reverse back; then even out the loudness
FILTER = ('highpass=f=70,'
          'silenceremove=start_periods=1:start_duration=0.05:start_threshold=-45dB:start_silence=0.12,areverse,'
          'silenceremove=start_periods=1:start_duration=0.05:start_threshold=-45dB:start_silence=0.2,areverse,'
          'loudnorm=I=-18:TP=-1.5:LRA=11')

done = skipped = failed = 0
for z in sys.argv[1:]:
    with zipfile.ZipFile(z) as zf, tempfile.TemporaryDirectory() as tmp:
        names = [n for n in zf.namelist() if re.match(r'^[0-9a-z]+\.(webm|m4a|ogg)$', n)]
        meta = json.loads(zf.read('takes.json')) if 'takes.json' in zf.namelist() else {}
        for n in names:
            key = n.rsplit('.', 1)[0]
            if key not in texts:
                print('  not a book text (texts changed?), skipped:', key, (meta.get(key) or {}).get('text', '')[:60]); skipped += 1; continue
            src = os.path.join(tmp, n); open(src, 'wb').write(zf.read(n))
            dst = os.path.join(OUT, key + '.mp3')
            r = subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', FILTER, '-ac', '1', '-ar', '24000', '-b:a', '48k', dst], capture_output=True, text=True)
            if r.returncode or not os.path.exists(dst) or os.path.getsize(dst) < 800:
                print('  failed:', key, r.stderr.strip()[:200]); failed += 1
                if os.path.exists(dst) and os.path.getsize(dst) < 800: os.remove(dst)
                continue
            done += 1
    print(z + ':', len(names), 'takes')
print(done, 'clips written to docs/voice-t,', skipped, 'skipped,', failed, 'failed.', len(glob.glob(os.path.join(OUT, '*.mp3'))), 'clips in the teacher\'s voice in total.')
print('Now run: npm run build')
