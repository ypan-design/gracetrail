
# wb6.py - Grace's Trail cloud build helpers (rewritten 2026-12-13 per BRIEF6; prefix gt6_)
import os, io, json, math, time, zipfile, subprocess, shutil, requests
GT6_P='/home/user/claude/parks'; GT6_LOG='/mnt/files/gtb/logs'
os.makedirs(GT6_LOG,exist_ok=True)
GT6_HDR={'User-Agent':'GracesTrail/1.0 (hiking map; github ypan-design/gracetrail)','Accept':'application/json'}
def gt6_env():
    """recreate /home/user/claude/parks + sparse site clone"""
    os.makedirs(GT6_P,exist_ok=True)
    if not os.path.exists(GT6_P+'/lib.py'): subprocess.run(f'cp -r /home/user/gtb/pipe/. {GT6_P}/ && cp -n /home/user/gtb/cc/* {GT6_P}/',shell=True)
    if not os.path.isdir('/home/user/gtsite/.git'):
        subprocess.run("cd /home/user && git clone -q --depth 1 --filter=blob:none --sparse https://github.com/ypan-design/gracetrail.git gtsite && cd gtsite && git sparse-checkout set --no-cone '/*.html' '/*/index.html' '/geo.js' '/keyplan.svg' '/sitemap.xml'",shell=True)
    os.makedirs('/home/user/claude/site',exist_ok=True)
    if not os.path.exists('/home/user/claude/site/out'): os.symlink('/home/user/gtsite','/home/user/claude/site/out')
    os.makedirs('/home/user/claude/site/out/photos',exist_ok=True)
    return 'env ready'
def gt6_osm_box(s,w,n,e,depth=0):
    r=requests.get('https://api.openstreetmap.org/api/0.6/map',params={'bbox':f'{w},{s},{e},{n}'},headers=GT6_HDR,timeout=90)
    if r.status_code==400 and depth<6:
        ms,mw=(s+n)/2,(w+e)/2; out=[]
        for b in [(s,w,ms,mw),(s,mw,ms,e),(ms,w,n,mw),(ms,mw,n,e)]: out+=gt6_osm_box(*b,depth=depth+1)
        return out
    if r.status_code in (429,509): time.sleep(20); return gt6_osm_box(s,w,n,e,depth)
    if r.status_code!=200: print('osm err',r.status_code,r.text[:100],flush=True); return []
    return [r.content]
def gt6_parse(chunks):
    nodes={}; ways={}; pois={}; KEEPW=('highway','waterway','leisure','natural','boundary','landuse')
    for c in chunks:
        d=json.loads(c)
        for el in d['elements']:
            if el['type']=='node':
                nodes[el['id']]=(el['lon'],el['lat']); tg=el.get('tags',{})
                if tg.get('natural') in ('peak','viewpoint','spring','waterfall','saddle','cave_entrance','arch','rock','cliff') or tg.get('tourism') in ('viewpoint','attraction','artwork','picnic_site','information') or tg.get('amenity') in ('parking','toilets','drinking_water','shelter') or tg.get('waterway')=='waterfall' or 'historic' in tg or tg.get('man_made') in ('tower','observation_tower'):
                    pois[el['id']]={'id':str(el['id']),'tags':tg,'p':[el['lon'],el['lat']]}
            elif el['type']=='way':
                tg=el.get('tags',{})
                if not any(k in tg for k in KEEPW) or 'building' in tg: continue
                if tg.get('landuse') and not tg.get('leisure'): continue
                ways[el['id']]=(tg,el['nodes'])
    W=[]
    for i,(tg,refs) in ways.items():
        p=[[round(nodes[r][0],6),round(nodes[r][1],6)] for r in refs if r in nodes]
        if len(p)<2: continue
        W.append({'id':str(i),'n':tg.get('name',''),'k':tg.get('highway') or tg.get('waterway') or tg.get('natural') or tg.get('leisure') or tg.get('boundary',''),'tags':{k:v for k,v in tg.items() if not k.startswith('tiger')},'p':p})
    return W,list(pois.values())
def gt6_dem(bbox,z):
    import numpy as np
    from PIL import Image
    s,w,n,e=bbox
    def txy(lon,lat): nn=2**z; return (lon+180)/360*nn,(1-math.asinh(math.tan(math.radians(lat)))/math.pi)/2*nn
    x0,y0=txy(w,n); x1,y1=txy(e,s); tx0,ty0,tx1,ty1=int(x0),int(y0),int(x1),int(y1)
    M=np.zeros(((ty1-ty0+1)*256,(tx1-tx0+1)*256),dtype=np.float32)
    for ty in range(ty0,ty1+1):
        for tx in range(tx0,tx1+1):
            b=None
            for k in range(6):
                try: b=requests.get(f'https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{tx}/{ty}.png',timeout=40).content; break
                except Exception: time.sleep(5+5*k)
            a=np.array(Image.open(io.BytesIO(b)).convert('RGB')).astype(np.float32)
            M[(ty-ty0)*256:(ty-ty0+1)*256,(tx-tx0)*256:(tx-tx0+1)*256]=a[...,0]*256+a[...,1]+a[...,2]/256-32768
    return M,dict(z=z,tx0=tx0,ty0=ty0)
def gt6_fetch(slug,bbox,z=15):
    """OSM + terrain into /home/user/claude/parks/<slug>/ (+ backup zip in /mnt/files/gtb/data). bbox=(s,w,n,e)"""
    import numpy as np
    d=f'{GT6_P}/{slug}/'; os.makedirs(d,exist_ok=True)
    W,N=gt6_parse(gt6_osm_box(*bbox)); M,meta=gt6_dem(bbox,z); meta['bbox']=list(bbox)
    json.dump(W,open(d+f'{slug}_ways.json','w')); json.dump(N,open(d+f'{slug}_nodes.json','w')); json.dump(meta,open(d+f'{slug}_meta.json','w')); np.save(d+f'{slug}_dem.npy',M)
    os.makedirs('/mnt/files/gtb/data',exist_ok=True)
    with zipfile.ZipFile(f'/mnt/files/gtb/data/{slug}.zip','w',zipfile.ZIP_DEFLATED) as zf:
        for f in os.listdir(d):
            if f.startswith(slug+'_'): zf.write(d+f,f)
    return (len(W),'ways',len(N),'pois',M.shape,round(float(M.min())),round(float(M.max())))
def gt6_restore(slug):
    d=f'{GT6_P}/{slug}/'; os.makedirs(d,exist_ok=True); zipfile.ZipFile(f'/mnt/files/gtb/data/{slug}.zip').extractall(d); return os.listdir(d)
def gt6_save(name,text):
    open(f'{GT6_P}/{name}','w').write(text); os.makedirs('/mnt/files/gtb/cfg',exist_ok=True); open(f'/mnt/files/gtb/cfg/{name}','w').write(text); return name
def gt6_run(slug,script,args=''):
    """background run (flock), log at /mnt/files/gtb/logs/<slug>.log"""
    cmd=f"cd {GT6_P} && flock /tmp/gt6.lock timeout 1500 python3 -u {script} {args} > {GT6_LOG}/{slug}.log 2>&1; echo EXIT $? >> {GT6_LOG}/{slug}.log"
    subprocess.Popen(['bash','-c',cmd],start_new_session=True); return 'started'
def gt6_log(slug,n=40):
    try: return ''.join(open(f'{GT6_LOG}/{slug}.log').readlines()[-n:])
    except Exception as ex: return str(ex)
def gt6_photos(slug,queries,per=4):
    """Wikimedia Commons, free licenses, 560px -> /home/user/claude/site/out/photos + /mnt/files/gtb/photos/<slug>/; returns {key:[{f,by,lic,src,t}]}"""
    import re
    from PIL import Image
    d=f'/mnt/files/gtb/photos/{slug}'; os.makedirs(d,exist_ok=True); os.makedirs('/home/user/claude/site/out/photos',exist_ok=True)
    META={}
    for key,q,kw in queries:
        out=[]
        try:
            r=requests.get('https://commons.wikimedia.org/w/api.php',params={'action':'query','format':'json','generator':'search','gsrsearch':q+' filetype:bitmap','gsrnamespace':6,'gsrlimit':20,'prop':'imageinfo','iiprop':'url|extmetadata|size','iiurlwidth':560},headers={'User-Agent':GT6_HDR['User-Agent']},timeout=40).json()
            pages=sorted((r.get('query') or {}).get('pages',{}).values(),key=lambda x:x.get('index',99))
        except Exception as ex: print('commons err',ex,flush=True); pages=[]
        for pg in pages:
            if len(out)>=per: break
            ii=(pg.get('imageinfo') or [{}])[0]; em=ii.get('extmetadata',{})
            lic=(em.get('LicenseShortName',{}) or {}).get('value','')
            if not re.search(r'CC|Public domain|PD',lic,re.I) or re.search(r'NC|ND',lic): continue
            t=pg.get('title','')+' '+re.sub('<[^>]+>','',(em.get('ImageDescription',{}) or {}).get('value',''))
            if kw and not any(k.lower() in t.lower() for k in kw): continue
            by=re.sub('<[^>]+>','',(em.get('Artist',{}) or {}).get('value','unknown')).strip()[:80]
            try:
                b=requests.get(ii['thumburl'],headers={'User-Agent':GT6_HDR['User-Agent']},timeout=40).content
                im=Image.open(io.BytesIO(b)).convert('RGB')
                if im.width<300: continue
                im=im.resize((560,int(im.height*560/im.width)))
                base=('sp_'+key[3:]) if key.startswith('sp:') else f'pl_{slug}_{key.lower()}'
                i=len(out); fn=f'{base}_{i}.jpg'
                while os.path.exists('/home/user/claude/site/out/photos/'+fn): i+=1; fn=f'{base}_{i}.jpg'
                im.save(f'{d}/{fn}',quality=82); shutil.copy(f'{d}/{fn}','/home/user/claude/site/out/photos/'+fn)
                out.append({'f':fn,'by':by,'lic':lic,'src':ii.get('descriptionurl'),'t':pg.get('title','')[5:]})
            except Exception as ex: print('dl err',ex,flush=True)
        META[key]=out
    json.dump(META,open(f'{d}/meta.json','w'))
    return META
def gt6_contact(slug):
    from PIL import Image
    d=f'/mnt/files/gtb/photos/{slug}'; fs=sorted(f for f in os.listdir(d) if f.endswith('.jpg'))
    W=6; th=180; H=(len(fs)+W-1)//W
    C=Image.new('RGB',(W*th,max(1,H)*th),'white')
    for i,f in enumerate(fs):
        im=Image.open(f'{d}/{f}'); im.thumbnail((th,th)); C.paste(im,((i%W)*th,(i//W)*th))
    p=f'{d}/_contact.jpg'; C.save(p,quality=80); return p,fs
