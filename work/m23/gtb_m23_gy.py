
exec(open('/home/user/claude/parks/gtb_m23h.py').read())
if WH=='grayson':
    p=Park('grayson',36.63323,-81.50874)
    TH=(0,0)
    VC=p.xy([-81.50027,36.62386]); LP=p.xy([-81.5050454,36.6267207]); BP=p.xy([-81.5095787,36.6300388])
    CS=p.xy([-81.51018,36.63375]); WF=p.xy([-81.520662,36.6368006]); WR=p.xy([-81.5175513,36.6524523]); MR=p.xy([-81.5445575,36.6598406])
    cc=next(w for w in p.W if w['n']=='Cabin Creek Trail')['p']; print('cabin way',cc[0],cc[len(cc)//3],cc[2*len(cc)//3],cc[-1],len(cc))
    tp=next(w for w in p.W if w['n']=='Twin Pinnacles Trail')['p']; print('twin way',tp[0],tp[len(tp)//2],tp[-1],len(tp))
    R={'A':route_xy(p,VC,LP,BP,VC),'B':route_xy(p,CS,p.xy(cc[len(cc)//3]),WF,p.xy(cc[2*len(cc)//3]),CS),'C':route_xy(p,TH,WR,TH),'D':route_xy(p,TH,MR,TH,avoid=('Wilburn','Crest','Rhododendron Gap','Pine Mountain','Horse Trail','Scales'))}
    for q in R: Park.smooth_E(R[q],9); p.describe(R[q],q)
    print('bounds',bounds(R,700))
    if DRY: sys.exit(0)

    import numpy as np
    import fauna as _fa
    _fa.TREE_RULES['gh']='if(mk<0.25){type="conifer";p=0.04;}\n    else if(g>1.2)type=null;\n    else if(e>5450){type=tr()<.85?"conifer":"shrub";p=0.22+cl*.15;}\n    else if(e>4750){type=tr()<.6?"shrub":"conifer";p=0.008+cl*.012;}\n    else{const r0=tr();type=r0<.6?"oak":r0<.8?"syc":"conifer";p=0.16+cl*.12;}'
    G=bounds(R,1100)
    ccw=[w for w in p.W if w['n']=='Cabin Creek' and w['k']=='stream']
    pts=[q for w in ccw for q in w['p']]; wfp=min(pts,key=lambda q:math.dist(p.xy(q),WF))
    wid=next(w for w in ccw if wfp in w['p']); P=[p.xy(q) for q in wid['p']]; k=wid['p'].index(wfp)
    E=[p.elev(*q) for q in P]; up=0 if E[0]>E[-1] else 1
    i0=max(0,k-2) if up==0 else min(len(P)-1,k+2); i1=min(len(P)-1,k+2) if up==0 else max(0,k-2)
    LIP=[round(P[i0][0]),round(P[i0][1])]; FOOT=[round(P[i1][0]),round(P[i1][1])]; e0=round(p.elev(*LIP)); e1=min(round(p.elev(*FOOT)),e0-25)
    print('falls',LIP,FOOT,e0,e1,round(math.dist(LIP,FOOT)))
    RK=['#7C7A6E','#8E8B7C','#6A685E','#5F7046','#9A9786']
    def rocks(c,n,r,seed):
        return '  {const r=rng(%d);for(let i=0;i<%d;i++){const a=r()*6.28,d=r()*%d,x=%d+Math.cos(a)*d,n=%d+Math.sin(a)*d,q=G(x,n),k=0.12+r()*0.22;const m=part(world,ico,["#8E8B80","#A3A096","#7A776D","#B4B1A6"][i%%4],q.x,q.y+k*0.25,q.z,k*1.4,k*0.8,k*1.1,1.04);rot(m,r(),r()*3,r());}}\n'%(seed,n,r,c[0],c[1])
    CL=('  // Cabin Creek: white water over mossy gray boulders (photo: Cabin Creek Trail, bobistraveling)\n'
        +'  veilFall(%s,%s,{e0:%d,e1:%d,w0:26,w1:40,nr:7,lift:0.7,pool:30,seed:6,rock:%s,st:[[-0.35,-0.25,0.3,0.36],[0.3,0.4,0.28,0.34]]});\n'%(json.dumps(LIP),json.dumps(FOOT),e0,e1,json.dumps(RK))
        +'  // rocky outcrops: Wilburn Ridge and the Pinnacles\n'+rocks([round(WR[0]),round(WR[1])],70,300,3)+rocks([round(BP[0]),round(BP[1])],30,120,5)+rocks([round(LP[0]),round(LP[1])],20,90,7))
    iJ=min(range(len(R['D']['pts'])//2),key=lambda i:math.dist(R['D']['pts'][i],p.xy([-81.537711,36.658128]))); SJ=[round(R['D']['pts'][iJ][0]),round(R['D']['pts'][iJ][1])]
    iR=min(range(len(R['C']['pts'])//2),key=lambda i:abs(R['C']['cum'][i]-0.5*5280)); RT=[round(R['C']['pts'][iR][0]),round(R['C']['pts'][iR][1])]
    DCR='https://www.dcr.virginia.gov/state-parks/grayson-highlands'
    run('grayson','grayson-highlands','Grayson Highlands','Grayson Highlands State Park and Mount Rogers, the highest mountain in Virginia, in the Blue Ridge of southwest Virginia',p,R,
     {'A1':(round(VC[0]),round(VC[1]),'A'),'A2':(round(LP[0]),round(LP[1]),'A'),'A3':(round(BP[0]),round(BP[1]),'A'),
      'B1':(round(CS[0]),round(CS[1]),'B'),'B2':(round(WF[0]),round(WF[1]),'B'),
      'C1':(0,0,'CD'),'C2':(RT[0],RT[1],'C'),'C3':(round(WR[0]),round(WR[1]),'C'),'D3':(SJ[0],SJ[1],'D'),'D4':(round(MR[0]),round(MR[1]),'D')},
     [('A1','A','Visitor center trailhead','The Twin Pinnacles Trail starts by the park visitor center, high on the mountain at about 5,000 feet.'),
      ('A2','A','Little Pinnacle','One of the two highest points in the park, a rocky knob with views over the Blue Ridge.'),
      ('A3','A','Big Pinnacle','The second pinnacle, a pile of rock with wide views toward Wilburn Ridge and Mount Rogers.'),
      ('B1','B','Cabin Creek trailhead','The Cabin Creek Trail starts at Massie Gap and goes down through northern hardwood forest, across small streams to the creek.'),
      ('B2','B','Cabin Creek cascades','Cabin Creek tumbles over mossy boulders here, and the park’s 25-foot twin falls are one of its most spectacular features. Wild rainbow and native brook trout live in the creek.'),
      ('C1','CD','Massie Gap','The big open meadow and parking area where most hikes into the high country start.'),
      ('C2','C','Rhododendron Trail','The Rhododendron Trail climbs from Massie Gap through open balds toward the Appalachian Trail. Free-roaming ponies are often seen along here and on Wilburn Ridge. Enjoy them from a distance; please don’t pet or feed them.'),
      ('C3','C','Wilburn Ridge','Rocky outcrops on top of the ridge, with views west to Mount Rogers and Pine Mountain.'),
      ('D3','D','Mount Rogers Spur Trail','The last half mile to the summit leaves the Appalachian Trail on the Mount Rogers Spur Trail, into a dark forest of spruce and Fraser fir.'),
      ('D4','D','Mount Rogers summit','At 5,729 feet, Mount Rogers is the highest point in Virginia. The top is covered in spruce-fir forest, so the views are on the open balds below.')],
     [dict(id='A',name='Twin Pinnacles Trail',short='Twin Pinnacles',official=1.6,unit='loop',route='Loop',time='1 hr',level='Moderate',every=30,desc='A loop from the visitor center to Little Pinnacle and Big Pinnacle, the two highest points in the park. Virginia State Parks lists the Twin Pinnacles Trail as 1.6 miles; AllTrails lists 1.6 mi.'),
      dict(id='B',name='Cabin Creek Trail',short='Cabin Creek',official=1.8,unit='loop',route='Loop',time='1–1.5 hr',level='Moderate',every=30,desc='A loop from Massie Gap down through the forest to Cabin Creek and its cascades and twin falls, then a gradual climb back. Virginia State Parks lists 1.8 miles in its trail guide; AllTrails lists 1.9 mi.'),
      dict(id='C',name='Wilburn Ridge via the Appalachian Trail',short='Wilburn Ridge',official=round(R['C']['mi'],1),unit='round trip',route='Out and back',time='2–3 hr',level='Moderate',every=50,desc='From Massie Gap up the Rhododendron Trail to the Appalachian Trail, then over the rocky top of Wilburn Ridge, where the ponies often graze. Distance measured on the map; AllTrails lists 4.5 mi for its version.'),
      dict(id='D',name='Mount Rogers via the Appalachian Trail',short='Mount Rogers',official=round(R['D']['mi'],1),unit='round trip',route='Out and back',time='5–7 hr',level='Strenuous',every=80,desc='From Massie Gap on the Appalachian Trail across the high balds, then up the Mount Rogers Spur Trail to the wooded summit, the highest point in Virginia. Distance measured on the map; AllTrails lists 10.8 mi.')],
     G,80,1.0,99999,'gh',[dict(id='cc',**p.creek([w['id'] for w in ccw],G,minor=False,every=60))],CL,[],
     along(R,'C',150,30),
     [sp('flameazalea','Flame azalea','Rhododendron calendulaceum','#F28A2E','cup',[5,6],'Orange to red-orange flowers that light up the balds in early summer.',450),
      sp('catawba','Catawba rhododendron','Rhododendron catawbiense','#C25BB0','dome',[6],'Big round clusters of purple-pink flowers. The Rhododendron Trail is named for it.',450),
      sp('paintedtrillium','Painted trillium','Trillium undulatum','#F6F0F2','cup',[5],'The wildflower people record most here: three white petals with a red V in the center.',450),
      sp('fireweed','Fireweed','Chamaenerion angustifolium','#D65FA6','spike',[7,8],'Tall pink spikes in open, sunny spots in late summer.',450),
      sp('laurel','Mountain laurel','Kalmia latifolia','#F2DDE6','dome',[5,6],'Clusters of small white-pink cup flowers on an evergreen shrub.',450),
      sp('ladyslipper','Pink lady’s slipper','Cypripedium acaule','#E79AB8','cup',[5,6],'A wild orchid with one pink pouch-shaped flower. Please never pick it.',500)],
     [('deer','B',0.3,1,90,'at'),('turkey','C',0.15,-1,160,'at'),('squirrel','D',0.42,1,70,'at'),('snake','A',0.5,1,50,'path')],
     ['pony','deer','turkey','squirrel','salamander','snake','junco','raven'],
     dict(pony=('Grayson Highlands pony','Free-roaming ponies graze the balds and keep them open. Enjoy them from a distance, and please don’t pet or feed them.'),deer=('White-tailed deer','Seen at the forest edges and in the meadows, mostly at dawn and dusk.'),turkey=('Wild turkey','Flocks walk the meadows and old roads, scratching for seeds and insects.'),squirrel=('American red squirrel','Small, red-brown and noisy in the spruce and fir near Mount Rogers.'),salamander=('Blue Ridge dusky salamander','These mountains are rich in salamanders. This small one lives in wet rocks near springs and streams.'),snake=('Common garter snake','A harmless striped snake that suns itself near the trail.'),junco=('Dark-eyed junco','The bird people record most here: slate gray with a white belly and white flashes in its tail.'),raven=('Common raven','Big black birds that ride the wind over the open ridges.')),
     dict(h2='Ponies, balds and the top of Virginia',p='Grayson Highlands sits high in the Blue Ridge next to Mount Rogers, the highest mountain in Virginia. Open grassy balds, rocky outcrops and free-roaming ponies make Wilburn Ridge one of the most loved hikes in the state, and shorter trails lead to the Twin Pinnacles and the cascades of Cabin Creek. Click anything on the trail for a quick note.',numbers='Lettered stops belong to each trail: C3 is Wilburn Ridge and D4 is the summit of Mount Rogers.',wild_h='Wildlife in the Grayson Highlands',note='Weather changes fast at 5,000 feet: bring warm layers and rain gear even in summer, and watch for fog on the open balds. Give the ponies room and never feed them. Hikers yield to horses on shared trails. Virginia State Parks charges a parking fee.'+NOTE),
     {'A':[('Grayson Highlands State Park · Virginia DCR',DCR),('Twin Pinnacles Trail · AllTrails',AT+'virginia/twin-pinnacles-trail-loop')],'B':[('Grayson Highlands State Park · Virginia DCR',DCR),('Cabin Creek Trail · AllTrails',AT+'virginia/cabin-creek-trail')],'C':[('Grayson Highlands State Park · Virginia DCR',DCR),('Wilburn Ridge via Appalachian Trail · AllTrails',AT+'virginia/wilburn-ridge-via-appalachian-trail')],'D':[('Grayson Highlands State Park · Virginia DCR',DCR),('Mount Rogers via Appalachian Trail · AllTrails',AT+'virginia/mount-rogers-spur-via-appalachian-trail')]},
     {'all':0.0,'A':0.0,'B':0.0,'C':0.0,'D':0.0},
     'Grayson Highlands State Park, Virginia: Wilburn Ridge and its ponies, Mount Rogers, the Twin Pinnacles and Cabin Creek, as an interactive 3D map with stops, wildlife and wildflowers.',
     pal={"ground": "#CFE3BE", "groundN": "#BCD7AA", "rock": "#A8A598", "rockDeep": "#8E8B7E", "ridge": "#DDE8CC", "conifer": "#2E5A3C", "oak": "#4E7F3A", "shrub": "#9DAF6E"})
    ground('grayson-highlands')
