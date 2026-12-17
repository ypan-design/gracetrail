import sys,os
from playwright.sync_api import sync_playwright
# usage: shot.py slug v1,v2 [W,H,D] [wait ms] [outdir]
slug=sys.argv[1]; vs=sys.argv[2].split(','); W,H,D=[float(x) for x in (sys.argv[3] if len(sys.argv)>3 else '1200,737,1').split(',')]; wt=int(sys.argv[4]) if len(sys.argv)>4 else 9000; out=sys.argv[5] if len(sys.argv)>5 else 'out'; os.makedirs(out,exist_ok=True)
A=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist"]
with sync_playwright() as p:
    b=p.chromium.launch(args=A,ignore_default_args=["--disable-gpu"])
    for v in vs:
        pg=b.new_page(viewport={"width":int(W),"height":int(H)},device_scale_factor=D); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)[:300])); pg.add_init_script("(()=>{const r=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=f=>window.__halt?0:r(f);})()")
        def route(r):
            u=r.request.url
            if 'three' in u and u.endswith('.js'): return r.fulfill(path='/home/claude/w/three.js',content_type='application/javascript')
            if u.startswith('http://127.0.0.1') and '/photos/' not in u: return r.continue_()
            return r.abort()
        pg.route('**/*',route); pg.goto(f'http://127.0.0.1:8778/{slug}/',wait_until='load',timeout=90000); pg.wait_for_timeout(4000)
        if v!='map': pg.evaluate("v=>document.querySelector(`#switch button[data-v=\"${v}\"]`).click()",v); pg.wait_for_timeout(wt)
        pg.evaluate("window.__halt=true"); pg.wait_for_timeout(300); pg.screenshot(path=f'{out}/{slug}-{v}.jpg',type='jpeg',quality=80,timeout=90000); print(slug,v,'ERR',errs,flush=True); pg.close()
    b.close()
