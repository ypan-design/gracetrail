import sys,os
from playwright.sync_api import sync_playwright
# close.py slug view stopid zoomMult [az] [el] [tag]
slug,v,sid,zm=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]); az=sys.argv[5] if len(sys.argv)>5 else 'x'; el=sys.argv[6] if len(sys.argv)>6 else 'x'; tag=sys.argv[7] if len(sys.argv)>7 else sid
A=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist","--in-process-gpu","--disable-gpu-sandbox"]
with sync_playwright() as p:
    b=p.chromium.launch(args=A,ignore_default_args=["--disable-gpu"]); pg=b.new_page(viewport={"width":1200,"height":737}); errs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)[:300]));pg.on('console',lambda m:errs.append('C:'+m.text[:200]) if m.type in ('error','warning') else None); pg.add_init_script("(()=>{const r=window.requestAnimationFrame.bind(window);window.requestAnimationFrame=f=>window.__halt?0:r(f);})()")
    def route(r):
        u=r.request.url
        if 'three' in u and u.endswith('.js'): return r.fulfill(path='/home/claude/rf/npm/package/build/three.min.js',content_type='application/javascript')
        if u.startswith('http://127.0.0.1') and '/photos/' not in u: return r.continue_()
        return r.abort()
    pg.route('**/*',route); pg.goto(f'http://127.0.0.1:8791/{slug}/',wait_until='load',timeout=90000); pg.wait_for_timeout(4000)
    if v!='map': pg.evaluate("v=>document.querySelector(`#switch button[data-v=\"${v}\"]`).click()",v); pg.wait_for_timeout(5000)
    pg.evaluate("""([sid,zm,az,el])=>{const A=window.__atlas;if(sid!=='-'){const s=A.STOP[sid];A.goal.target.copy(s.v);}A.goal.zoom*=zm;if(az!=='x')A.goal.az=+az;if(el!=='x')A.goal.el=+el;document.querySelectorAll('.lbl,.label,.tag,#labels,.labels').forEach(e=>e.style.opacity=0.0)}""",[sid,zm,az,el]); pg.wait_for_timeout(7000)
    pg.evaluate("window.__halt=true"); pg.wait_for_timeout(300)
    pg.screenshot(path=f'shots/c-{slug}-{tag}.jpg',type='jpeg',quality=82); print(slug,sid,'ERR',errs,flush=True); b.close()
