import re,json,sys
SITE='/home/claude/site'
def up(news,edits):
    f=SITE+'/index.html'; h=open(f).read(); n=max(int(x) for x in re.findall(r'\{"id":"(\d+)","name"',h)); i=h.rfind('{"id":"'); j=h.index('}',h.index('"high"',i))+1
    add=''
    sm=open(SITE+'/sitemap.xml').read()
    for e in news:
        if f'"href":"{e["href"]}"' in h: continue
        n+=1; add+=','+json.dumps(dict(id=str(n),**e),ensure_ascii=False,separators=(',',':'))
        u=f'  <url><loc>https://gracestrail.com/{e["href"]}</loc><lastmod>2026-12-17</lastmod></url>\n'
        if e['href'] not in sm: sm=sm.replace('</urlset>',u+'</urlset>')
    h=h[:j]+add+h[j:]
    for href,ch in edits.items():
        m=re.search(r'\{"id":"\d+","name":"[^}]*?"href":"'+href+r'/"[^}]*\}',h); d=json.loads(m.group(0)); d.update(ch); h=h[:m.start()]+json.dumps(d,ensure_ascii=False,separators=(',',':'))+h[m.end():]
    open(f,'w').write(h); open(SITE+'/sitemap.xml','w').write(sm)
def e(name,where,href,ll,g,st,tr,hi): return dict(name=name,where=where,href=href+'/',ll=ll,grp=g,reg=g,st=st,status='',trails=tr,high=hi)
if __name__=='__main__':
    up([e('Moxie Falls','The Forks and West Forks, Maine','moxie-falls',[826.2488,78.3918],'ne','ME',[['A','Moxie Falls Trail','2 mi round trip']],'871 ft'),
     e('Thunder Bird Falls','Chugach State Park · Eklutna, Alaska','thunder-bird-falls',[172.7153,445.3231],'ak','AK',[['A','Thunder Bird Falls Trail','1.8 mi round trip']],'341 ft'),
     e('Smith Falls','Smith Falls State Park · Valentine, Nebraska','smith-falls',[430.0257,169.7832],'rk','NE',[['A','Smith Falls Trail','0.8 mi round trip']],'2,306 ft'),
     e('Devil’s Kettle','Judge C.R. Magney State Park · Grand Marais, Minnesota','devils-kettle',[563.7522,76.7223],'mw','MN',[['A','Devil’s Kettle Trail','2 mi round trip']],'843 ft'),
     e('Amnicon Falls','Amnicon Falls State Park · South Range, Wisconsin','amnicon-falls',[541.5326,100.3999],'mw','WI',[['A','Amnicon Falls and Snake Pit Falls Loop','0.6 mi loop'],['B','Thimbleberry Trail Loop','1 mi loop'],['C','Falls and Campground Loop','2.7 mi loop']],'849 ft')],
     {'camels-hump':dict(where='Camel’s Hump State Park · Duxbury and Huntington, Vermont',trails=[['A','Camel’s Hump View Trail','0.8 mi loop'],['B','Burrows Trail to the summit','4.8 mi round trip'],['C','Monroe Trail to the summit','6.8 mi round trip'],['D','Monroe and Dean Trails loop','7.2 mi loop'],['E','Forest City, Long Trail and Burrows loop','7.6 mi loop']])})
