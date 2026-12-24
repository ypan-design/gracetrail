
exec(open('/home/user/claude/parks/gtb_n24h.py').read())
if WH=='spencer':
    p=Park('spencer',43.9831,-123.0957)
    _pp=p.pois(); _P_=lambda nm:[q[2] for q in _pp if q[0]==nm][0]
    S=tuple(_P_('Spencer Butte')); TH=tuple(_P_('Spencer Butte Trailhead')); N52=tuple(_P_('52nd & Willamette Trailhead')); FH=p.xy([-123.07875,43.9874])
    r52=route_xy(p,N52,S); iJ=next(i for i,c in enumerate(r52['cum']) if c>=1.89*5280); J=r52['pts'][iJ]
    R={'A':route_xy(p,TH,J,S,TH),'B':route_xy(p,N52,S,N52),'C':route_xy(p,FH,S,FH)}
    for q in R: Park.smooth_E(R[q],9); p.describe(R[q],q)
    print('bounds',bounds(R,700))
    if DRY: sys.exit(0)
    import fauna as _fa
    _fa.TREE_RULES['sb']='if(e>1900){type=tr()<.25?"oak":null;p=0.04;}\n    else if(cd<230){type=tr()<.5?"syc":"conifer";p=0.4;}\n    else if(g>1.25)type=null;\n    else if(e>1700){type=tr()<.6?"conifer":"oak";p=0.3+cl*.2;}\n    else{const r0=tr();type=r0<.72?"conifer":r0<.86?"oak":"syc";p=0.42+cl*.25;}'
    G=bounds(R,700)
    iS=min(range(len(R['A']['pts'])),key=lambda i:math.dist(R['A']['pts'][i],S)); n=len(R['A']['pts'])
    WM=R['A']['pts'][iS+(n-iS)//2]; JJ=[round(J[0]),round(J[1])]
    iM=next(i for i,c in enumerate(R['B']['cum']) if c>=0.45*5280); BM=R['B']['pts'][iM]
    SX,SN=round(S[0]),round(S[1])
    CL="""
  // Spencer Butte summit: about ten acres of bare basalt outcrops above the forest, with stone stairways (City of Eugene); rocks drawn larger than life
  {const r=rng(21),rk=["#6B6760","#7A756C","#5C5852","#858077","#6F6A62"],SX=%d,SN=%d;for(let i=0;i<90;i++){const a=r()*6.283,d=Math.sqrt(r())*380,x=SX+Math.sin(a)*d,n=SN+Math.cos(a)*d,q=G(x,n),s=(0.5+r()*1.3)*S*12;part(world,ico,rk[i%%5],q.x,q.y+s*0.2,q.z,s*(1+r()*.6),s*(0.45+r()*.4),s*(1+r()*.5),1.04);}
   for(let i=0;i<9;i++){const x=SX-60+i*9,n=SN-70+i*8,q=G(x,n);part(world,box,"#9C968B",q.x,q.y+0.05,q.z,S*14,S*2,S*6,1.02);}}
"""%(SX,SN)
    EU='https://www.eugene-or.gov/Facilities/Facility/Details/-158'; RL='https://www.eugene-or.gov/facilities/facility/details/129'
    run('spencer','spencer-butte','Spencer Butte','Spencer Butte, the 2,058-foot basalt summit above Eugene, Oregon, at the south end of the Willamette Valley',p,R,
     {'A1':(round(TH[0]),round(TH[1]),'A'),'A2':(JJ[0],JJ[1],'ABC'),'A3':(SX,SN,'ABC'),'A4':(round(WM[0]),round(WM[1]),'A'),'B1':(round(N52[0]),round(N52[1]),'B'),'B2':(round(BM[0]),round(BM[1]),'B'),'C1':(round(FH[0]),round(FH[1]),'C')},
     [('A1','A','Spencer Butte Trailhead','The main parking area off South Willamette Street, at the sign for Spencer Butte Park. Both summit trails start here, and parking fills fast on sunny weekends.'),
      ('A2','ABC','Ridgeline Trail junction','Here the Main Summit Trail meets the Ridgeline Trail coming in from 52nd Avenue and Fox Hollow Road. From here everyone climbs the same way to the top.'),
      ('A3','ABC','Spencer Butte summit','At 2,058 feet, the highest point in Eugene’s Ridgeline park system. The top is about ten acres of bare basalt with few trees. Stone stairways built in 2015 lead up to views of the Cascades, the Coast Range and the Willamette Valley.'),
      ('A4','A','West Trail','The City calls the West Trail perhaps the most challenging hike on the Ridgeline: rock-lined paths and exposed bedrock that can mean a scramble, slippery when wet. Near the top, follow the tree tags that mark the official trail.'),
      ('B1','B','52nd & Willamette Trailhead','The Ridgeline Trail starts here, at the north end of Spencer Butte Park, with a small parking lot and a restroom.'),
      ('B2','B','Mariposa Woodland','The trail follows a narrow ridge through oak and pine woodland, savanna and prairie, with old ponderosa pines, Oregon white oaks and California black oaks. The City protects this rare Willamette Valley habitat.'),
      ('C1','C','Fox Hollow trailhead','A trailhead on Fox Hollow Road, east of the butte. A short path leads up to the Ridgeline Trail.')],
     [dict(id='A',name='Spencer Butte Main and West Trail loop',short='Main + West loop',official=round(R['A']['mi'],1),unit='loop',route='Loop',time='1–1.5 hr',level='Moderate',every=40,desc='Up the Main Summit Trail, the most popular route, through Douglas-fir forest and up the stone stairways to the top, then down the short, steep West Trail. The City lists the Main Trail at about 1.1 miles to the summit and the West Trail at 0.6 mile; AllTrails lists the loop at 1.7 mi with about 730 feet of climbing.'),
      dict(id='B',name='Spencer Butte via the Ridgeline Trail',short='Ridgeline Trail',official=round(R['B']['mi'],1),unit='round trip',route='Out and back',time='2.5–3 hr',level='Moderate',every=60,desc='The longer, quieter way up: from the 52nd and Willamette trailhead along the Ridgeline Trail through oak woodland and fir forest, then up the Main Summit Trail to the top. Back the same way. AllTrails lists 5.0 mi round trip with about 1,200 feet of climbing.'),
      dict(id='C',name='Spencer Butte from Fox Hollow Road',short='From Fox Hollow',official=round(R['C']['mi'],1),unit='round trip',route='Out and back',time='2–2.5 hr',level='Moderate',every=60,desc='From the Fox Hollow trailhead on the east side, west along the Ridgeline Trail to the junction, then up the Main Summit Trail to the top. Back the same way. AllTrails also lists a 4.6 mi loop from Fox Hollow Road.')],
     G,50,1.0,99999,'sb',[],CL,[],
     [(SX,SN,480)]+along(R,'A',150,28),
     [sp('trillium','Pacific trillium','Trillium ovatum','#F7F4EE','cup',[3,4],'The wildflower people record most here: three white petals on the shady forest floor in early spring, turning pink as they age.',450),
      sp('grasswidow','Grass widow','Olsynium douglasii','#A34FA8','star',[2,3,4],'One of the first flowers of the year on the open slopes: a purple star on a grassy stem.',420),
      sp('fawnlily','Giant white fawn lily','Erythronium oregonum','#F4EED2','star',[3,4],'Nodding cream lilies above mottled leaves, in the woods in early spring.',420),
      sp('calypso','Fairy slipper','Calypso bulbosa','#C77BC4','cup',[4,5],'A small pink orchid tucked into the moss under the firs.',400),
      sp('seablush','Shortspur seablush','Plectritis congesta','#E9A6C7','spike',[4,5],'Pink clusters that color the grassy openings near the top in spring.',420),
      sp('iris','Oregon iris','Iris tenax','#6C5BC7','cup',[4,5,6],'Purple irises in the meadows and along the trail edges.',420)],
     [('squirrel','A',0.6,1,70,'at'),('turkey','B',0.3,1,160,'at')],
     ['squirrel','turkey','woodpecker','newt','lizard','snake'],
     dict(squirrel=('Douglas’s ground squirrel','The mammal people record most here: a speckled gray ground squirrel that lives among the summit rocks. Please don’t feed it.'),turkey=('Wild turkey','Flocks walk the lower woods and the trailheads.'),woodpecker=('Pileated woodpecker','A crow-sized woodpecker with a red crest, drumming on old firs.'),newt=('Rough-skinned newt','Orange-bellied newts walk the wet trails in the rainy season. Their skin is toxic: look, don’t touch.'),lizard=('Western fence lizard','Basks on the warm summit rocks on sunny days.'),snake=('Northwestern garter snake','A small, harmless striped snake of the grassy openings.')),
     dict(h2='Eugene’s backyard summit',p='Spencer Butte rises above the south end of Eugene, and generations of hikers have climbed it for the view. Three popular routes join for the last climb through Douglas-fir forest to a bare basalt top. Click anything on the trail for a quick note.',numbers='Lettered stops belong to each trail: A2 and A3 are shared by all three.',wild_h='Wildlife on Spencer Butte',note='Poison oak grows thick near the summit, and rattlesnakes live on the butte: stay on the trail and give any snake room. The summit rocks are slippery when wet, and the top is windy and cold in winter. Please stay on the two designated summit trails to protect the rare wildflower balds.'+NOTE),
     {'A':[('Spencer Butte Park · City of Eugene',EU),('Spencer Butte Trail · AllTrails',AT+'oregon/spencer-butte-trail')],'B':[('Ridgeline Trail System · City of Eugene',RL),('Spencer Butte via Ridgeline Trail · AllTrails',AT+'oregon/spencer-butte-via-ridgeline-trail')],'C':[('Ridgeline Trail System · City of Eugene',RL),('Spencer Butte from Fox Hollow Road · AllTrails',AT+'oregon/spencer-butte-from-fox-hollow-road')]},
     {'all':0.0,'A':0.0,'B':0.0,'C':0.0},
     'Spencer Butte, Eugene, Oregon: the Main and West trails and the Ridgeline Trail to the 2,058-foot basalt summit, as an interactive 3D map with stops, wildlife and wildflowers.',
     pal={"ground": "#C4E5C8", "groundN": "#ADD7B4", "oak": "#5E8A3E", "sycamore": "#9DBF4E", "gold": "#C9B24A", "conifer": "#2E5A3C"})
    ground('spencer-butte')
