
import sys,os,json,shutil
from playwright.sync_api import sync_playwright
slug=sys.argv[1]; out='/mnt/files/gtb_d16/out'; os.makedirs(out,exist_ok=True)
ARGS=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist","--disable-dev-shm-usage","--in-process-gpu","--disable-gpu-sandbox"]
with sync_playwright() as p:
    b=p.chromium.launch(args=ARGS,ignore_default_args=["--disable-gpu"]); pg=b.new_page(viewport={"width":1200,"height":737}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)[:300])); pg.on('console',lambda m:errs.append('C '+m.text[:200]) if m.type=='error' and 'net::' not in m.text else None)
    def route(r):
        u=r.request.url
        if 'three' in u and u.endswith('.js'): return r.fulfill(path='/tmp/gts/three.js',content_type='application/javascript')
        if u.startswith('http://127.0.0.1'): return r.continue_()
        return r.abort()
    pg.route('**/*',route); pg.goto(f'http://127.0.0.1:8778/{slug}/',wait_until='load',timeout=90000); pg.wait_for_timeout(5000)
    pg.screenshot(path=f'{out}/{slug}-map.jpg',type='jpeg',quality=78)
    tr=[v for v in pg.eval_on_selector_all('#switch button[data-v]','els=>els.map(e=>e.dataset.v)') if v!='all']
    for v in tr:
        pg.click(f'#switch button[data-v="{v}"]'); pg.wait_for_timeout(3500); pg.screenshot(path=f'{out}/{slug}-{v}.jpg',type='jpeg',quality=78)
    if len(tr)==1: shutil.copy(f'{out}/{slug}-{tr[0]}.jpg',f'{out}/{slug}-trail.jpg')
    for n,a in enumerate(sys.argv[2:]):
        sid,r,phi=a.split(','); 
        try:
            pg.evaluate("""([sid,r,phi])=>{const A=window.__atlas,s=A.STOP[sid],g=A.goal;g.zoom=+r;if(phi)g.az=+phi;g.el=0.45;g.target.x=s.v.x;g.target.y=s.v.y+0.6;g.target.z=s.v.z;return 1}""",[sid,r,phi]); 
            pg.wait_for_timeout(5000); pg.screenshot(path=f'{out}/zz_{slug}-{n}.jpg',type='jpeg',quality=80)
        except Exception as e: errs.append('zoom '+str(e)[:200])
    print(slug,tr,'ERR',errs,flush=True)
    b.close()
