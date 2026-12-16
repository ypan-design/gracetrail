"""Deukmejian 2026-12-16 PM: show the Cooks Canyon Lookout Trail itself (the last 0.1 mi) apart from the walk in"""
import re,json
def dk(h):
    def r(a,b):
        nonlocal h
        assert h.count(a)>=1,a[:60]; h=h.replace(a,b)
    T=json.loads(re.search(r'const TRAILS=(\[.*?\]);\nconst STOPS',h,re.S).group(1)); A=T[0]['anchors']
    sp=[a[:2] for a in A if 0.5465<=a[3]<=0.6955]
    P=[sp[0]]
    for q in sp[1:]:
        if ((q[0]-P[-1][0])**2+(q[1]-P[-1][1])**2)**.5>=26: P.append(q)
    r('The short Cooks Canyon Lookout Trail is straight ahead, with views over Glendale and the Los Angeles basin.','The Cooks Canyon Lookout Trail starts there, straight ahead. It is only about a tenth of a mile long and has views over Glendale and the Los Angeles basin. The line on the map is the whole walk from the parking lot; the white dots mark the lookout trail itself.')
    r('The lookout trail follows a ridge the whole way, which is how it got its name, and ends here.','The end of the Cooks Canyon Lookout Trail, about a tenth of a mile past the eucalyptus (white dots on the map). It follows a ridge the whole way, which is how it got its name.')
    r('"name":"Cooks Canyon Lookout"','"name":"Walk to the Cooks Canyon Lookout"') if '"name":"Cooks Canyon Lookout",' in h else None
    t='  anim.water=anim.water||'
    assert h.count(t)==1
    h=h.replace(t,'  /* Cooks Canyon Lookout Trail: the 0.1 mi spur itself, dotted white */\n  '+json.dumps(P,separators=(',',':'))+'.forEach(([x,n])=>{const q=G(x,n);part(world,new THREE.SphereGeometry(1,10,8),"#FFFFFF",q.x,q.y+0.62,q.z,0.3,0.3,0.3,1.12);});\n'+t)
    return h
