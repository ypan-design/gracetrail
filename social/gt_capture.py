
import json, time, base64, sys, os
from playwright.sync_api import sync_playwright
ARGS=["--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--in-process-gpu","--disable-gpu-sandbox","--ignore-gpu-blocklist","--disable-dev-shm-usage"]
def shot(pg,path):
    cdp=pg.context.new_cdp_session(pg)
    r=cdp.send("Page.captureScreenshot",{"format":"png","clip":{"x":380,"y":0,"width":1220,"height":1000,"scale":1}})
    open(path,'wb').write(base64.b64decode(r['data']))
def capture(slug, letter, out):
    os.makedirs(out,exist_ok=True)
    with sync_playwright() as p:
        b=p.chromium.launch(args=ARGS,ignore_default_args=["--disable-gpu"])
        pg=b.new_page(viewport={"width":1600,"height":1000},device_scale_factor=2)
        pg.goto(f"https://gracestrail.com/{slug}/",wait_until="load",timeout=120000); pg.wait_for_timeout(9000)
        pg.mouse.move(1595,995); shot(pg,out+'/map_overview.png')
        info=pg.evaluate("""(L)=>{
          const tiles=[...document.querySelectorAll('button, a')].filter(x=>/^[A-Z]$/.test((x.querySelector('span,b,i')||{}).textContent||''));
          const trails=[]; document.querySelectorAll('[data-trail],[data-k]').forEach(()=>{});
          return {title:document.title, h1:(document.querySelector('h1,h2')||{}).textContent}
        }""",letter)
        pg.evaluate(f"window.__atlas && window.__atlas.select('{letter}')"); pg.wait_for_timeout(5000)
        pg.mouse.move(1595,995); shot(pg,out+'/map_trail.png')
        panel=pg.evaluate("(document.querySelector('.panel')||document.body).innerText")
        color=pg.evaluate(f"""(()=>{{const els=[...document.querySelectorAll('.panel *')].filter(e=>e.children.length==0&&e.textContent.trim()=='{letter}');
            for(const e of els){{const c=getComputedStyle(e).backgroundColor; if(c&&c!='rgba(0, 0, 0, 0)'&&c!='transparent')return c;}} return null}})()""")
        b.close()
    json.dump({'panel':panel,'color':color,'info':info},open(out+'/page.json','w'))
if __name__=='__main__':
    capture(sys.argv[1],sys.argv[2],sys.argv[3])
