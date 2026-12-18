import sys,os,json,shutil
from playwright.sync_api import sync_playwright
# probe.py slug '[[x,n],...]'  -> elevations ft
slug=sys.argv[1]; pts=json.loads(sys.argv[2])
h=open(f'out/{slug}/index.html').read(); a='const G=(x,n,lift=0)=>Wv(x,n,surf(x,n)).add(new THREE.Vector3(0,lift,0));'
assert h.count(a)==1; os.makedirs(f'out/_p_{slug}',exist_ok=True); open(f'out/_p_{slug}/index.html','w').write(h.replace(a,a+'window.__P={surf};'))
with sync_playwright() as p:
    b=p.chromium.launch(args=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader"],ignore_default_args=["--disable-gpu"]); pg=b.new_page()
    def route(r):
        u=r.request.url
        if 'three' in u and u.endswith('.js'): return r.fulfill(path='/home/claude/rf/npm/package/build/three.min.js',content_type='application/javascript')
        if u.startswith('http://127.0.0.1') and '/photos/' not in u: return r.continue_()
        return r.abort()
    pg.route('**/*',route); pg.goto(f'http://127.0.0.1:8791/_p_{slug}/',wait_until='load',timeout=90000); pg.wait_for_timeout(2500)
    print(json.dumps(pg.evaluate("pts=>pts.map(p=>[p[0],p[1],Math.round(window.__P.surf(p[0],p[1]))])",pts))); b.close()
shutil.rmtree(f'out/_p_{slug}')
