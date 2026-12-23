
import sys,json,math,os
_P='/home/user/claude/parks/'
_q=open(_P+'gtb_l23.py').read().split("if WH=='picacho':")[0]
exec(_q)
for _k in ('sanddunes','grayson','greylock'):
    _f='/mnt/files/gtb/m23/ph_%s.json'%_k
    if os.path.exists(_f):
        _g=json.load(open(_f)); _J['sph'][_k]=_g['sph']; _J['pm'][_k]={i:{kk:vv for kk,vv in v.items() if kk!='url'} for i,v in _g['pm'].items()}
        for _gg in _J['sph'][_k].values():
            for _v in _gg.values():
                for _x in _v: _x.pop('url',None)
_SPK=json.load(open('/mnt/files/gtb/m23/spk.json')) if os.path.exists('/mnt/files/gtb/m23/spk.json') else {}
SPK.update(_SPK)
def free(p,LL,nm,step=30):
    P=[p.xy(q) for q in LL]; pts=[P[0]]
    for a,b in zip(P,P[1:]):
        d=math.dist(a,b); k=max(1,int(d//step))
        for i in range(1,k+1): pts.append((a[0]+(b[0]-a[0])*i/k,a[1]+(b[1]-a[1])*i/k))
    E=[p.elev(*q) for q in pts]; cum=[0.0]
    for i in range(1,len(pts)): cum.append(cum[-1]+math.dist(pts[i-1],pts[i]))
    gain=sum(max(0,E[i]-E[i-1]) for i in range(1,len(E)))
    return dict(pts=pts,E=E,cum=cum,segs=[[nm,0]],gain=gain,mi=cum[-1]/5280,lo=min(E),hi=max(E))
for _k,_n,_c in [('lizard','Plateau fence lizard','#8A7A62'),('towhee','Green-tailed towhee','#6E7F52'),('pony','Grayson Highlands pony','#8A5A3A'),('salamander','Salamander','#3E3A3A'),('porcupine','North American porcupine','#5A4A3A'),('junco','Dark-eyed junco','#5B6068'),('newt','Eastern newt','#E0782E')]:
    _mk.WILD_LIB.setdefault(_k,_k+':{name:"%s",color:"'+_c+'",sum:"%s"}'); _mk.WILD_DEFAULT.setdefault(_k,(_n,''))
