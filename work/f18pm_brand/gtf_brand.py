
import json,re,math
exec(open('/home/user/gw/gtb_transplant.py').read())
def gtf_fix(h):
    def rr(a,b,n=None):
        nonlocal h
        c=h.count(a); assert c>=1,(c,a[:80]);
        if n is not None: assert c==n,(c,a[:80])
        h=h.replace(a,b)
    T=json.loads(getc(h,'TRAILS')); C=T[2]['anchors']
    d=[math.hypot(a[0]-3108,a[1]-7767) for a in C]; i3=d.index(min(d)); tail=C[i3:]
    up=list(reversed(tail)); path=up+tail[1:]
    an=[];cum=0.0
    for i,a in enumerate(path):
        if i: cum+=abs(a[3]-path[i-1][3])
        an.append([a[0],a[1],a[2],round(cum,3)])
    mi=cum; gain=sum(max(0,an[i][2]-an[i-1][2]) for i in range(1,len(up)))
    B=T[1]
    B.update(name='Brand Motorway',short='Brand Motorway',official=round(mi,1),unit='round trip',route='Out and back',time='3.5–4.5 hr',level='Moderate',
      desc='The fire road from the Green Cross, past the Doctors’ House and the debris basin, then up a long side ridge in wide switchbacks to where Brand Motorway ends at Verdugo Motorway, at a junction with benches. Back the same way. Paved at the bottom, then a wide dirt road with loose, sandy spots. Measured on the map from the Green Cross; AllTrails lists 7.3 mi.',anchors=an)
    T[2]['desc']='Up the steep firebreak behind the library to the crest, north on Verdugo Motorway past Mount Thom and Tongva Peak to the end of Brand Motorway, then down its long switchbacks back to the park. Wide fire roads after the first climb; no shade on the ridge.'
    h=setc(h,'TRAILS',json.dumps(T,ensure_ascii=False,separators=(',',':')))
    S=json.loads(getc(h,'STOPS')); M={'1':'1','2':'2','3':'3','4':'C1','5':'C2','6':'C3','C1':'C4','C2':'C5','C3':'5','C4':'4'}
    for s in S:
        o=s['id']; s['id']=M.get(o,o)
        if o in('2','3'): s['trails']=['A','B','C']
        if o in('4','5','6','C1','C2'): s['trails']=['C']
        if o in('C3','C4'): s['trails']=['B','C']
        if o=='6': s['name']='Top of the firebreak'; s['desc']='The steep ridge trail tops out on the fire roads just below the radio towers of Mount Thom. Trail C turns north here along the crest.'
        if o=='C3': s['name']='End of Brand Motorway'; s['desc']='Brand Motorway ends here at Verdugo Motorway, at a junction with benches. It is the high point of Trail B, which turns around here. Tongva Peak is farther southeast along Verdugo Motorway; Trail C comes from there and heads down Brand Motorway.'
        if o=='C4': s['desc']='Brand Motorway zigzags along a long side ridge between the park and the crest, about 3.5 miles each way between the Green Cross and the benches at the top.'
    order={'1':0,'2':1,'3':2,'4':3,'5':4}
    S.sort(key=lambda s:(0,order[s['id']]) if s['id'] in order else (1,s['id']))
    h=setc(h,'STOPS',json.dumps(S,ensure_ascii=False,separators=(',',':')))
    O={"A":["1","A1","2","3","A2","A3"],"B":["1","3","2","4","5"],"C":["1","C1","C2","C3","C4","C5","5","4","2","3"]}
    h=setc(h,'ORDER',json.dumps(O,ensure_ascii=False,separators=(',',':')))
    F=json.loads(getc(h,'FLORA')); F['B']=["toyon","buckwheat","sage","yucca","monkey"]; h=setc(h,'FLORA',json.dumps(F,ensure_ascii=False,separators=(',',':')))
    P=json.loads(getc(h,'PHOTOS')); P['stop']={M.get(k,k):v for k,v in P['stop'].items()}; h=setc(h,'PHOTOS',json.dumps(P,ensure_ascii=False,separators=(',',':')))
    rr('B climbs the steep Brand Ridge Trail to Las Flores Motorway, and C continues along the crest to Tongva Peak and returns on Brand Motorway.','B follows Brand Motorway up to where it ends at Verdugo Motorway, and C climbs the steep firebreak to the crest, passes Mount Thom and Tongva Peak, and comes back down Brand Motorway.',1)
    rr('Distances are from published trail guides; B is one way.','Distances for A and C are from published trail guides; B is measured on the map, round trip.',1)
    rr('<a href="https://www.hikingproject.com/trail/7075685/brand-ridge-trail" target="_blank" rel="noopener">Brand Ridge Trail · Hiking Project</a>','<a href="https://www.alltrails.com/trail/us/california/brand-motorway--5" target="_blank" rel="noopener">Brand Motorway · AllTrails</a><a href="https://glendaleca.gov/government/departments/community-services-parks/parks-facilities-historic-sites/brand-park" target="_blank" rel="noopener">Brand Park · City of Glendale</a>',1)
    h=noscript(h)
    globals()['gtf_dbg']=h
    assert 'Brand Ridge' not in h and 'Las Flores' not in h and 'which turns around here' in h
    assert h.count('/* gt-roam v1')==1 and h.count('/* gt-ground v1')==1 and h.count('gt-widgets.js')==1 and 'dim.visible=!on' not in h
    return h, round(mi,2), round(gain)
