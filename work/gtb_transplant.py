
import re, json
def span(h, name):
    i=h.find('const '+name+'=');  assert i>=0, name
    j=i+len('const '+name+'='); op=h[j]; cl={'[':']','{':'}'}[op]; d=0; k=j; ins=False; esc=False
    while True:
        c=h[k]
        if ins:
            if esc: esc=False
            elif c=='\\': esc=True
            elif c=='"': ins=False
        else:
            if c=='"': ins=True
            elif c==op: d+=1
            elif c==cl:
                d-=1
                if d==0: return j,k+1
        k+=1
def getc(h,name):
    a,b=span(h,name); return h[a:b]
def setc(h,name,val):
    a,b=span(h,name); return h[:a]+val+h[b:]
def subre(h,pat,new,flags=re.S):
    m=re.search(pat,h,flags); assert m,pat[:50]; return h[:m.start()]+new+h[m.end():]
def transplant(old,new,letter_map,extra=None):
    h=old
    for k in ['CANYONS','TRAILS','STOPS','ORDER','FLORA','VIEWAZ']: h=setc(h,k,getc(new,k))
    for pat in [r'const X0=-?\d+,X1=-?\d+,N0=-?\d+,N1=-?\d+,STEP=\d+;', r'const DEM_B64="[^"]*";', r'const C=\{x0:-?\d+,x1:-?\d+,n0:-?\d+,n1:-?\d+,ve:[\d.]+\};', r'else if\(me>\d+&&south>-0\.3\)']:
        v=re.search(pat,new).group(0); h=subre(h,pat,v.replace('\\','\\\\') if False else v)
    # links
    pat=r'\$\{\(\{A:`.*?`\}\)\[T\.id\]\|\|""\}'
    v=re.search(pat,new,re.S).group(0); m=re.search(pat,h,re.S); h=h[:m.start()]+v+h[m.end():]
    # trail-letter references in post-processing code
    def remap(s):
        return re.sub(r'FLORA\["([A-Z])"\]', lambda m: 'FLORA["'+letter_map.get(m.group(1),'Z')+'"]', s)
    m=re.search(r'/\* plants7:start \*/if\(FLORA.*?/\* plants7:end \*/',h,re.S)
    if m: h=h[:m.start()]+remap(m.group(0))+h[m.end():]
    h=re.sub(r'const want=T\.id==="[A-Z]"\?4:3;','const want=3;',h)
    n=len(json.loads(getc(new,'TRAILS')))
    keys=',' .join(f'"{i+1}":"{chr(65+i)}"' for i in range(n))
    h=re.sub(r'\{"0":"all",[^E]*Escape:"esc"\}', '{"0":"all",'+keys+',Escape:"esc"}', h)
    TCOL={'D':'#2F8F83','E':'#C2457A','F':'#3E6FB0','G':'#7A9A2E','H':'#B0682E','I':'#5A5A9E'}
    if '--tD:' not in h: h=h.replace('--tA:#E2553F; --tB:#E39A21; --tC:#6E4AA8;','--tA:#E2553F; --tB:#E39A21; --tC:#6E4AA8; '+' '.join(f'--t{k}:{v};' for k,v in TCOL.items()),1)
    if n>3: h=h.replace('.switch{display:grid;grid-template-columns:1.25fr 1fr 1fr 1fr;','.switch{display:grid;grid-template-columns:repeat(4,1fr);',1)
    elif n<3: h=h.replace('.switch{display:grid;grid-template-columns:1.25fr 1fr 1fr 1fr;','.switch{display:grid;grid-template-columns:1.25fr'+' 1fr'*n+';',1)
    return h
def remap_photos(h, old_stops, new_stops):
    byname={s['name']:s['id'] for s in new_stops}; oid={s['id']:s['name'] for s in old_stops}
    P=json.loads(getc(h,'PHOTOS')); st={}
    for k,v in P['stop'].items():
        nm=oid.get(k)
        if nm in byname: st[byname[nm]]=v
    P['stop']=st; return setc(h,'PHOTOS',json.dumps(P,ensure_ascii=False,separators=(',',':')))
def noscript(h):
    T=json.loads(getc(h,'TRAILS')); S=json.loads(getc(h,'STOPS')); O=json.loads(getc(h,'ORDER')); sid={s['id']:s for s in S}
    out='<noscript id="trail-text"> '
    for t in T:
        li=''.join(f'<li><strong>{sid[i]["name"]}</strong>: {sid[i]["desc"]}</li> ' for i in O[t['id']] if i in sid)
        out+=f'<section> <h2>{t["name"]}</h2> <p>{t["official"]} mi {t["unit"]} · {t["time"]} · {t["level"]}</p> <p>{t["desc"]}</p> <ol> {li}</ol> </section> '
    i=h.find('<noscript id="trail-text">'); j=h.find('</noscript>',i)
    return h[:i]+out+h[j:] if i>=0 else h
