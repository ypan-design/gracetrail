
import requests,json,sys,os,io,re,time,math
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor
HD={'User-Agent':'GracesTrail/1.0 (hiking map; github ypan-design/gracetrail)'}
PH='/home/user/gtsite/photos/'; os.makedirs(PH,exist_ok=True)
W='/mnt/files/gtb/m23/'; os.makedirs(W,exist_ok=True)
def J(u,p):
    for k in range(4):
        try:
            r=requests.get(u,params=p,headers=HD,timeout=60)
            if r.status_code==200: return r.json()
        except Exception: pass
        time.sleep(3+3*k)
    return {}
def counts(la,lo,rad,ic,extra={}):
    p=dict(lat=la,lng=lo,radius=rad,quality_grade='research',iconic_taxa=ic,per_page=40,**extra)
    return [(r['taxon']['id'],r['taxon']['name'],(r['taxon'].get('preferred_common_name') or ''),r['count']) for r in J('https://api.inaturalist.org/v1/observations/species_counts',p).get('results',[])]
def obs(tid,la,lo,rad,n=3,flower=False):
    p=dict(taxon_id=tid,lat=la,lng=lo,radius=rad,quality_grade='research',photo_license='cc0,cc-by',per_page=n,order_by='votes')
    if flower: p.update(term_id=12,term_value_id=13)
    else: p.update(term_id=17,term_value_id=18)
    o=[]
    for r in J('https://api.inaturalist.org/v1/observations',p).get('results',[]):
        if not r.get('photos'): continue
        ph=r['photos'][0]; lic=(ph.get('license_code') or '').upper().replace('CC-BY','CC BY').replace('CC0','CC0')
        if lic not in ('CC0','CC BY'): continue
        nm=r['taxon']['name']; key='sp_'+re.sub('[^a-z]','',nm.lower())+'_'+str(r['id'])+'.jpg'
        o.append(dict(f='../photos/'+key,by=(r['user'].get('name') or r['user']['login'])[:60],lic=lic+(' 4.0' if lic=='CC BY' else ''),src='https://www.inaturalist.org/observations/%d'%r['id'],t=nm,obs_on=r.get('observed_on'),url=ph['url'].replace('square','medium')))
    return o
def get(it):
    p=PH+it['f'].split('/')[-1]
    if not os.path.exists(p):
        for k in range(3):
            try:
                b=requests.get(it['url'],headers=HD,timeout=40)
                if b.status_code==200: im=Image.open(io.BytesIO(b.content)).convert('RGB'); im.thumbnail((560,560)); im.save(p,quality=82); break
            except Exception: time.sleep(2)
    return p
def commons(la,lo,rad=1500,n=60):
    pr={'action':'query','prop':'imageinfo','iiprop':'url|extmetadata|size|mime','iiurlwidth':960,'format':'json','generator':'geosearch','ggscoord':f'{la}|{lo}','ggsradius':rad,'ggslimit':n,'ggsnamespace':6,'prop':'imageinfo|coordinates'}
    r=J('https://commons.wikimedia.org/w/api.php',pr); o=[]
    for p in ((r.get('query') or {}).get('pages') or {}).values():
        ii=(p.get('imageinfo') or [None])[0]
        if not ii: continue
        m=ii.get('extmetadata',{}); g=lambda k:re.sub('<[^>]+>','',str((m.get(k) or {}).get('value',''))).strip()
        lic=g('LicenseShortName')
        if not lic.startswith(('CC0','CC BY','Public domain','PDM')) or 'NC' in lic or 'ND' in lic or ii.get('mime')!='image/jpeg' or ii['width']<700: continue
        c=(p.get('coordinates') or [{}])[0]
        o.append(dict(t=p['title'][5:],lic=lic,by=g('Artist')[:60],src=ii['descriptionurl'],url=ii.get('thumburl'),ll=[c.get('lat'),c.get('lon')]))
    return o
def sheet(items,out,cols=6,Wd=230):
    with ThreadPoolExecutor(4) as ex: ps=list(ex.map(get,items))
    rows=max(1,(len(items)+cols-1)//cols); s=Image.new('RGB',(cols*Wd,rows*(Wd+28)),'white'); d=ImageDraw.Draw(s)
    for i,(it,p) in enumerate(zip(items,ps)):
        x,y=(i%cols)*Wd,(i//cols)*(Wd+28)
        try: im=Image.open(p); im.thumbnail((Wd,Wd)); s.paste(im,(x,y))
        except Exception: pass
        d.text((x+3,y+Wd+2),f"{i}: {it.get('t','')[:34]}",fill='black'); d.text((x+3,y+Wd+14),it.get('by','')[:34],fill='gray')
    s.save(out,quality=70)
