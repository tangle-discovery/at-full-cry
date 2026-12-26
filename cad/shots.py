#!/usr/bin/env python
"""Photograph the GLB with a plain three.js GLTFLoader + MeshoptDecoder.  shots.py OUTDIR [view ...]"""
import sys, os, json, shutil, threading, http.server, functools
from playwright.sync_api import sync_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
# view: camera (x forward, y left, z up, inches), target, field of view, nodes hidden (prefix), cut on/off
V = dict(section=((190, -250, 62), (180, 0, 54), 34, ['cylinders', 'running', 'steam_pipes', 'injectors'], 0), k343=((-120, -2600, 90), (-190, 0, 75), 15, [], 0), right=((-180, -900, 110), (-180, 0, 80), 42, [], 0), front34=((520, -330, 130), (60, 0, 85), 40, [], 0), left=((-180, 900, 110), (-180, 0, 80), 42, [], 0), rear34=((-900, -420, 240), (-250, 0, 80), 40, [], 0),
         gear=((80, -230, 75), (80, -45, 52), 42, [], 0), gear2=((230, -170, 95), (70, -45, 50), 38, [], 0), main=((-10, -170, 60), (0, -40, 40), 36, [], 0), cyl=((290, -190, 90), (184, -30, 60), 40, [], 0),
         cut=((-20, -620, 150), (-20, 0, 105), 40, [], 1), cutfb=((-170, -260, 120), (-170, 0, 100), 45, [], 1), cutsm=((195, -200, 125), (190, 0, 110), 45, [], 1), cab=((-330, -20, 125), (-240, 0, 112), 70, ['tender'], 0), cabside=((-330, -330, 170), (-250, 0, 105), 40, [], 0), top=((60, -120, 420), (0, 0, 80), 50, [], 0), nozzle=((184, -20, 128), (184, 0, 96), 36, ['stack', 'smokebox', 'superheater', 'steam_pipes', 'dry'], 0), under=((60, -260, 12), (0, 0, 40), 45, [], 0), wheel=((83, -160, 42), (83, 0, 40), 36, ['mainrod', 'ecc', 'link', 'radius', 'comb', 'piston', 'union', 'lift', 'guides'], 0), tender=((-480, -420, 160), (-485, 0, 70), 42, [], 0), nose=((420, -110, 120), (230, 0, 95), 42, [], 0))
HTML = '''<!doctype html><style>body{margin:0}</style><script type="importmap">{"imports":{"three":"/cad/node_modules/three/build/three.module.js"}}</script><script type="module">
window.addEventListener('unhandledrejection',e=>console.error('REJECT '+e.reason)); import * as T from 'three'; import {GLTFLoader} from '/cad/node_modules/three/examples/jsm/loaders/GLTFLoader.js'; import {MeshoptDecoder} from '/cad/node_modules/three/examples/jsm/libs/meshopt_decoder.module.js'; import {RoomEnvironment} from '/cad/node_modules/three/examples/jsm/environments/RoomEnvironment.js';
const r=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true}); r.setSize(innerWidth,innerHeight); document.body.append(r.domElement); const s=new T.Scene(); s.background=new T.Color(0xb9c0c6); s.environment=new T.PMREMGenerator(r).fromScene(new RoomEnvironment(),.03).texture; r.toneMapping=T.ACESFilmicToneMapping; r.toneMappingExposure=1.25;
const k=new T.DirectionalLight(0xffffff,2.2); k.position.set(6,12,9); s.add(k); const g=await new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).loadAsync('GLBPATH'); s.add(g.scene); const f=new T.Mesh(new T.PlaneGeometry(90,40),new T.MeshStandardMaterial({color:0x6b6358,roughness:1})); f.rotation.x=-Math.PI/2; f.position.y=-.02; s.add(f);
window.names=g.scene.children.map(c=>c.name); window.shot=(c,t,fov,hide,cut)=>{ const m=new T.PerspectiveCamera(fov,innerWidth/innerHeight,.05,200), q=a=>new T.Vector3(a[0]*.0254,a[2]*.0254,-a[1]*.0254); m.position.copy(q(c)); m.lookAt(q(t)); const cuts=new Set(names.filter(n=>n.endsWith('_cut'))); for(const n of g.scene.children){ let v=true; if(n.name.endsWith('_cut')) v=!!cut; else if(cuts.has(n.name+'_cut')&&cut) v=false; if(hide.some(h=>n.name.startsWith(h))) v=false; if(cut&&/_R$|^boards|^running|^cab|^details|^injectors|^frame|^springs|^reach|^smokebox_fit/.test(n.name)) v=false; n.visible=v; } r.render(s,m); return r.info.render; }; window.ready=1;
</script>'''
def main():
    out = sys.argv[1]; vs = sys.argv[2:] or list(V); os.makedirs(out, exist_ok=True); glb = os.environ.get('GLB', '/page/assets/k4s.glb')
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(s, *a, **k): super().__init__(*a, directory=ROOT, **k)
        def log_message(s, *a): pass
        def do_GET(s):
            if s.path == '/favicon.ico': s.send_response(204); s.end_headers()
            elif s.path == '/': b = HTML.replace('GLBPATH', glb).encode(); s.send_response(200); s.send_header('Content-Type', 'text/html'); s.end_headers(); s.wfile.write(b)
            elif s.path == '/other.glb': b = open(os.environ['GLBFILE'], 'rb').read(); s.send_response(200); s.send_header('Content-Type', 'model/gltf-binary'); s.end_headers(); s.wfile.write(b)          # a model outside the repository: GLB=/other.glb GLBFILE=path
            else: super().do_GET()
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), H); threading.Thread(target=srv.serve_forever, daemon=True).start()
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=shutil.which('chromium') or '/nix/profile/bin/chromium', args=['--no-sandbox', '--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader']); t = b.new_page(viewport=dict(width=1200, height=660)); t.on('pageerror', lambda e: print('ERROR', e)); t.on('console', lambda m: m.type == 'error' and print(m.text))
        t.on('requestfailed', lambda r: print('FAILED', r.url)); t.on('response', lambda r: r.status > 399 and print(r.status, r.url)); t.goto(f'http://127.0.0.1:{srv.server_port}/'); t.wait_for_function('window.ready', timeout=200000); print(t.evaluate('names.length'), 'nodes')
        for v in vs: i = t.evaluate('a=>shot(...a)', list(V[v])); t.screenshot(path=f'{out}/{v}.png', timeout=120000); print(v, i['calls'], 'calls', i['triangles'], 'triangles')
        b.close()
if __name__ == '__main__': main()
