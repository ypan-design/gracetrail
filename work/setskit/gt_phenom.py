"""Grace's Trail natural-phenomena carousel, 7 slides 1080x1350, liquid glass look of the first Instagram posts (Yifu, 2026-12-24).
python3 gt_phenom.py spec.json outdir   (spec fields: see phenom_specs.py)"""
import sys,os,json
sys.path.insert(0,'/home/claude/sa/social')
import gt_social as g
from gt_social import e,ACCENTS,MUTED,TINTS
S='/home/claude/sa/social/sets/'
N=7
def pg(body,n,tint,photo=None,seed=0):
    h=g.page(body,n,tint,bool(photo),photo,seed)
    i8=h.rfind('<i style=');a=h.index('<span class="pager">');z=h.index('</span></div>',a);dots=h[a:z];k=dots.split('<i ')
    h=h[:a]+k[0]+''.join('<i '+x for x in k[1:N+1])+h[z:]
    return h.replace('class="credit" style="position:absolute;','class="credit" style="position:absolute;font-size:19px;').replace('</style>','h1,h2,p{text-wrap:balance}</style>')
def cr(t,pos='right:56px;top:64px'):return f'<div class="credit" style="position:absolute;{pos};color:#fff;background:rgba(29,43,38,.55);padding:8px 16px;border-radius:999px">{e(t)}</div>'
def lab(t,c):return f'<span class="mono" style="font-size:24px;color:{c}">{e(t)}</span>'
def build(s):
    P={k:dict(img=S+v['img']+'.jpg',pos=v.get('pos','center')) for k,v in s['photos'].items()};C={k:v['credit'] for k,v in s['photos'].items()};c=s['color'];o=[]
    o.append(pg(f'<div class="glass" style="position:absolute;left:44px;right:44px;{"top:150px" if s.get("top") else "bottom:104px"};padding:42px 50px 46px;display:flex;flex-direction:column;gap:20px">{lab(s["name"],MUTED)}<h1 class="disp" style="font-size:{s.get("hs",100)}px">{e(s["hook"])}</h1><p style="margin:0;font-size:35px;line-height:1.3;color:{MUTED}">{e(s["sub"])}</p></div>'+cr(C['cover']),1,TINTS[0],P['cover']))
    o.append(pg(f'<div class="glass" style="position:absolute;left:44px;right:44px;top:150px;padding:42px 50px;display:flex;flex-direction:column;gap:18px">{lab("What it is",c)}<h2 class="disp" style="font-size:74px">{e(s["what"][0])}</h2><p style="margin:0;font-size:36px;line-height:1.34">{e(s["what"][1])}</p></div>'+cr(C['what'],'right:56px;bottom:100px'),2,TINTS[1],P['what']))
    st=''.join(f'<div style="display:flex;gap:18px;align-items:center;padding:17px 6px;{"border-top:2px solid rgba(29,43,38,.1);" if i else ""}"><span class="badge" style="flex:none;width:48px;height:48px;font-size:23px;background:{ACCENTS[i]}">{i+1}</span><span style="font-size:34px;line-height:1.24">{e(t)}</span></div>' for i,t in enumerate(s['steps']))
    o.append(pg(f'<div style="position:absolute;left:56px;right:56px;top:146px;display:flex;flex-direction:column;gap:24px"><div style="display:flex;flex-direction:column;gap:12px;padding:0 8px">{lab("How it works",ACCENTS[4])}<h2 class="disp" style="font-size:72px">{e(s["how"])}</h2></div><div class="glass" style="padding:14px;border-radius:44px"><div style="border-radius:32px;overflow:hidden;background:#fff;height:500px"><svg viewBox="0 0 920 500" width="100%" height="500" font-family="Hanken Grotesk" font-size="27" font-weight="600">{s["svg"]}</svg></div></div><div class="glass" style="padding:10px 30px">{st}</div></div>',3,TINTS[2],seed=3))
    ph=''.join(f'<div style="display:flex;flex-direction:column;gap:12px;transform:rotate({r}deg)"><img class="photo" src="{P[k]["img"]}" style="height:590px;object-position:{P[k]["pos"]}"><span class="credit" style="padding:0 6px">{e(C[k])}</span></div>' for k,r in (('a',-1.6),('b',1.4)))
    o.append(pg(f'<div style="position:absolute;left:56px;right:56px;top:150px;display:flex;flex-direction:column;gap:28px"><div style="display:flex;flex-direction:column;gap:14px;padding:0 8px">{lab(s["real"][0],ACCENTS[2])}<h2 class="disp" style="font-size:70px">{e(s["real"][1])}</h2></div><div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:26px;padding:10px 6px">{ph}</div><p style="margin:0;padding:0 8px;font-size:35px;line-height:1.35;color:{MUTED}">{e(s["real"][2])}</p></div>',4,TINTS[3],seed=4))
    it=''.join(f'<div style="display:flex;gap:22px;align-items:flex-start;padding:24px 4px;{"border-top:2px solid rgba(29,43,38,.14);" if i else ""}"><span class="badge" style="flex:none;width:46px;height:46px;font-size:22px;background:{ACCENTS[i%7]}">{i+1}</span><div style="display:flex;flex-direction:column;gap:4px"><span class="mono" style="font-size:20px;color:{MUTED}">{e(a)}</span><span style="font-size:35px;line-height:1.25">{e(b)}</span></div></div>' for i,(a,b) in enumerate(s['needs']))
    o.append(pg(f'<div class="glass" style="position:absolute;left:44px;right:44px;top:150px;padding:38px 46px 20px">{lab("It only happens when",c)}<h2 class="disp" style="font-size:72px;margin:12px 0 14px">{e(s["needh"])}</h2>{it}</div>'+cr(C['needs'],'right:56px;bottom:100px'),5,TINTS[4],P['needs']))
    wl=''.join(f'<div style="padding:20px 24px;border-radius:26px;background:{bg}"><span class="mono" style="font-size:20px;color:{lc}">{e(a)}</span><div style="font-size:33px;line-height:1.25;margin-top:6px">{e(b)}</div></div>' for (a,b),bg,lc in zip(s['where'],['#FCE3DD','#FBEACB','#E5DDF5','#D7ECEA'],['#C23E2A','#9A5B00','#6E4AA8','#16716B']))
    o.append(pg(f'<div style="position:absolute;left:56px;right:56px;top:150px;display:flex;flex-direction:column;gap:26px"><div style="display:flex;flex-direction:column;gap:14px;padding:0 8px">{lab("Save this one",ACCENTS[0])}<h2 class="disp" style="font-size:78px">{e(s["whereh"])}</h2></div><div class="glass" style="padding:20px;display:flex;flex-direction:column;gap:14px">{wl}</div><div style="transform:rotate(-.8deg)"><img class="photo" src="{P["c"]["img"]}" style="height:{s.get("ch",390)}px;object-position:{P["c"]["pos"]}"></div><span class="credit" style="padding:0 8px;font-size:17px">Photo: {e(C["c"])}. {e(s["src"])}</span></div>',6,TINTS[6],seed=7))
    o.append(pg(f'<div style="position:absolute;left:56px;right:56px;top:150px;display:flex;flex-direction:column;gap:30px;align-items:flex-start"><h2 class="disp" style="font-size:88px;padding:0 8px">{e(s["cta"][0])}</h2><p style="margin:0;padding:0 8px;font-size:37px;line-height:1.32;color:{MUTED}">{e(s["cta"][1])}</p><span style="display:inline-flex;padding:24px 36px;border-radius:999px;background:{c};color:#fff;font-family:\'IBM Plex Mono\',monospace;font-size:30px;box-shadow:0 18px 36px -14px rgba(29,43,38,.45)">gracestrail.com · link in bio</span></div><img src="/home/claude/site/kitten.webp" style="position:absolute;right:-30px;bottom:86px;width:640px;height:480px;object-fit:contain">',7,TINTS[7],seed=8))
    return o
def render(s,out):
    from playwright.sync_api import sync_playwright
    from PIL import Image
    os.makedirs(out,exist_ok=True);css='<style>'+open('/home/claude/sa/social/fonts/fonts.css').read().replace('url(','url(file:///home/claude/sa/social/fonts/')+'</style>'
    with sync_playwright() as p:
        b=p.chromium.launch();q=b.new_page(viewport={'width':1080,'height':1350})
        for i,h in enumerate(build(s),1):
            f=f'{out}/{i:02d}.html';open(f,'w').write(h.replace(g.FONTS,css).replace('src="/home','src="file:///home'));q.goto('file://'+os.path.abspath(f));q.evaluate('document.fonts.ready');q.wait_for_timeout(300)
            bad=q.evaluate("[...document.querySelectorAll('h1,h2,p,.glass,.credit')].filter(n=>{const r=n.getBoundingClientRect();return r.bottom>1268&&!n.closest('.foot')||r.right>1082}).map(n=>n.tagName+Math.round(n.getBoundingClientRect().bottom)+n.textContent.slice(0,30))")
            if bad:print('CHECK',out,i,bad)
            q.screenshot(path=f'{out}/{i:02d}.png');Image.open(f'{out}/{i:02d}.png').convert('RGB').save(f'{out}/{i:02d}.jpg',quality=92);os.remove(f'{out}/{i:02d}.png');os.remove(f)
        b.close()
if __name__=='__main__':render(json.load(open(sys.argv[1])),sys.argv[2])
