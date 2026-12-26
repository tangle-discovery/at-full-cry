#!/usr/bin/env python3
"""Skies and ground textures for the place around the engine: all from Poly Haven (polyhaven.com), all CC0 (public domain).
Nothing of the engine comes from here.  python renders/found.py  fetches them into renders/found/ and writes renders/found.json: file, where from, licence, sha256.
The files are taken from copies of the Poly Haven library on huggingface.co; Poly Haven's licence page says every asset it publishes is CC0."""
import hashlib, json, os, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = HERE + '/found'; os.makedirs(OUT, exist_ok=True)
HF = 'https://huggingface.co/datasets/'
SKIES = ['overcast_soil_puresky', 'kloofendal_overcast', 'rogland_overcast', 'autumn_field_puresky', 'kloppenheim_06_puresky', 'overcast_soil_2']
GROUND = ['withered_grass', 'winter_leaves', 'forest_leaves_03', 'leafy_grass', 'dry_decay_leaves', 'gravel_floor_02', 'gravel_ground_01', 'brown_mud_leaves_01', 'brown_mud_03',
          'tree_bark_03', 'japanese_zelkova_bark', 'weathered_planks', 'dark_wood', 'burned_ground_01', 'rusty_metal_02', 'brown_brick_02', 'concrete_floor_damaged_01']
want = [(f'{s}_4k.exr', f'{HF}ZhengGuangze/HDRI/resolve/main/{s}_4k.exr', s) for s in SKIES]
want += [(f'{g}_{k}_1k.{e}', f'{HF}hanshuo123i/polyhaven-textures-1k/resolve/main/{g}/{g}_{k}_1k.{e}', g) for g in GROUND for k, e in (('diff', 'jpg'), ('nor_gl', 'jpg'), ('rough', 'jpg'), ('disp', 'png'))]
rec = []
for name, url, asset in want:
    f = f'{OUT}/{name}'
    if not os.path.exists(f):
        try: urllib.request.urlretrieve(url, f + '.part'); os.replace(f + '.part', f)
        except Exception as e: print('not there:', name, e); continue
    rec.append(dict(file='found/' + name, asset=asset, page='https://polyhaven.com/a/' + asset, licence='CC0 1.0', got_from=url, sha256=hashlib.sha256(open(f, 'rb').read()).hexdigest()))
json.dump(rec, open(HERE + '/found.json', 'w'), indent=1); print(len(rec), 'of', len(want), 'files')
