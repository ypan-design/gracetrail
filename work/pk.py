def commons(lat=None,lon=None,rad=1500,q=None,n=50,w=960):
    pr={'action':'query','prop':'imageinfo','iiprop':'url|extmetadata|size|mime','iiurlwidth':w,'format':'json'}
    if q: pr.update(generator='search',gsrsearch=q+' filetype:bitmap',gsrnamespace=6,gsrlimit=n)
    else: pr.update(generator='geosearch',ggscoord=f'{lat}|{lon}',ggsradius=rad,ggslimit=n,ggsnamespace=6)
    try: r=requests.get('https://commons.wikimedia.org/w/api.php',params=pr,headers=HD,timeout=60).json()
    except Exception as e: print('commons',e); return []
    o=[]
    for p in ((r.get('query') or {}).get('pages') or {}).values():
        ii=(p.get('imageinfo') or [None])[0]
        if not ii: continue
        m=ii.get('extmetadata',{}); g=lambda k:re.sub('<[^>]+>','',str((m.get(k) or {}).get('value',''))).strip()
        lic=g('LicenseShortName')
        if not lic.startswith(('CC0','CC BY','Public domain','PDM')) or 'NC' in lic or 'ND' in lic or ii.get('mime')!='image/jpeg' or ii['width']<700: continue
        o.append(dict(title=p['title'][5:],lic=lic,by=g('Artist')[:60],date=g('DateTimeOriginal')[:10],url=ii.get('thumburl'),src=ii['descriptionurl'],w=ii['width'],h=ii['height'],gps=(g('GPSLatitude')[:8],g('GPSLongitude')[:9]),d=g('ImageDescription')[:100]))
    return o
def csheet(items,out,W=250,cols=6):
    from PIL import Image,ImageDraw
    def f(it):
        for k in range(3):
            try:
                b=requests.get(it['url'],headers=HD,timeout=40)
                if b.status_code==429: time.sleep(4+4*k); continue
                return Image.open(io.BytesIO(b.content)).convert('RGB')
            except Exception: time.sleep(1)
    with ThreadPoolExecutor(3) as ex: ims=list(ex.map(f,items))
    rows=max(1,(len(items)+cols-1)//cols); s=Image.new('RGB',(cols*W,rows*(W+16)),'white'); d=ImageDraw.Draw(s)
    for i,(it,im) in enumerate(zip(items,ims)):
        x,y=(i%cols)*W,(i//cols)*(W+16)
        if im: im.thumbnail((W,W)); s.paste(im,(x,y))
        d.text((x+3,y+W+2),f"{i}: {(it.get('name') or it.get('title',''))[:38]}",fill='black')
    s.save(out,quality=72)
