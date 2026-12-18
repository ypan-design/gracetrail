
import sys,os,json,shutil
from playwright.sync_api import sync_playwright
slug,v=sys.argv[1],sys.argv[2]; out='/home/claude/rf/shots'; os.makedirs(out,exist_ok=True)
ARGS=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist","--disable-dev-shm-usage","--in-process-gpu","--disable-gpu-sandbox","--js-flags=--max-old-space-size=256","--renderer-process-limit=1"]
W,H,D=[float(x) for x in (sys.argv[3] if len(sys.argv)>3 else '1200,737,1').split(',')]
with sync_playwright() as p:
    b=p.chromium.launch(args=ARGS,ignore_default_args=["--disable-gpu"]); pg=b.new_page(viewport={"width":int(W),"height":int(H)},device_scale_factor=D); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)[:300]))
    pg.add_init_script("(()=>{const r=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=f=>window.__halt?0:r(f);})()")
    def route(r):
        u=r.request.url
        if 'three' in u and u.endswith('.js'): return r.fulfill(path='/home/claude/rf/npm/package/build/three.min.js',content_type='application/javascript')
        if u.startswith('http://127.0.0.1') and '/photos/' not in u: return r.continue_()
        return r.abort()
    pg.route('**/*',route); pg.goto(f'http://127.0.0.1:8791/{slug}/',wait_until='load',timeout=90000); pg.wait_for_timeout(5000)
    if v=='map': print('TRAILS',[x for x in pg.eval_on_selector_all('#switch button[data-v]','els=>els.map(e=>e.dataset.v)') if x!='all'])
    else: pg.evaluate("v=>document.querySelector(`#switch button[data-v=\"${v}\"]`).click()",v); pg.wait_for_timeout(10500)
    pg.evaluate("window.__halt=true"); pg.wait_for_timeout(300)
    pg.screenshot(path=f'{out}/{slug}-{v}.jpg',type='jpeg',quality=78,timeout=90000)
    print(slug,v,'ERR',errs,flush=True); b.close()
