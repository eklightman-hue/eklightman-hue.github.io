# Writes media/manifest.json: size of each video/cover and its light version, so cards get their shape before anything loads
import json, os, subprocess
os.chdir(os.path.join(os.path.dirname(__file__), '..'))
out = {}
for f in sorted(os.listdir('media')):
    p = 'media/' + f
    n, ext = os.path.splitext(f)
    if ext.lower() not in ('.mp4', '.jpg', '.jpeg', '.png'): continue
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', p], capture_output=True, text=True).stdout.strip().split('\n')[0]
    try: w, h = map(int, r.split(','))
    except ValueError: continue
    e = {'w': w, 'h': h}
    light = 'media/web/' + n + ('.mp4' if ext.lower() == '.mp4' else '.webp')
    if os.path.exists(light): e['web'] = light
    out[p] = e
json.dump(out, open('media/manifest.json', 'w'), separators=(',', ':'))
print(len(out), 'entries')
