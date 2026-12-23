
exec(open('/home/user/claude/parks/gtb_m23h.py').read())
if WH=='sanddunes':
    p=Park('sanddunes',37.7331,-105.5130)
    TH=(0,0); THL=(-105.5130,37.7331)
    HD=(-105.532775,37.74908); SD=(-105.5580583,37.7517639)
    A=[THL,(-105.5180,37.7370),(-105.5226,37.7414),(-105.5268,37.7441),(-105.5302,37.7472),HD]
    cw=next(w for w in p.W if w['id']=='46280695')['p']
    i0=min(range(len(cw)),key=lambda i:math.dist(p.xy(cw[i]),(0,0)))
    seg=[cw[i0]]; L=0
    for q in cw[i0+1:]:
        L+=math.dist(p.xy(seg[-1]),p.xy(q)); seg.append(q)
        if L>1.3*5280: break
    Bo=[THL]+seg[::3]+[seg[-1],(-105.5530,37.7440),SD]
    R={'A':free(p,A+A[::-1][1:],'High Dune (no trail)'),'B':free(p,Bo+Bo[::-1][1:],'Star Dune (no trail)')}
    MS=p.xy([-105.507644,37.734339]); ME=p.xy([-105.505719,37.733486]); OS=p.xy([-105.503529,37.747699]); OE=p.xy([-105.499817,37.754323])
    R['C']=route_xy(p,MS,ME,MS); R['D']=route_xy(p,OS,OE,OS)
    for q in R: Park.smooth_E(R[q],9); p.describe(R[q],q)
    print('creek end',seg[-1],'bounds',bounds(R,700))
    if DRY: sys.exit(0)

    import numpy as np
    import fauna as _fa
    cp=[p.xy(q) for q in cw]; cp=[q for q in cp if -6000<q[1]<12000]
    a_,b_=np.polyfit([q[1] for q in cp],[q[0] for q in cp],1)
    _fa.TREE_RULES['gsd']='if(x<(%.4f*n+%.1f)){type=null;}\n    else if(g>1.0)type=null;\n    else if(e>8330){type=tr()<.8?"conifer":"shrub";p=0.10+cl*.1;}\n    else{type="shrub";p=0.025;}'%(a_,b_-250)
    G=bounds(R,700)
    A2=p.at_mile(R['A'],0.45)[0]; HDx=p.xy(HD); SDx=p.xy(SD); B2=[round(R['B']['pts'][0][0]),0]
    iB=min(range(len(R['B']['pts'])//2),key=lambda i:math.dist(R['B']['pts'][i],p.xy(seg[-1]))); B2=[round(R['B']['pts'][iB][0]),round(R['B']['pts'][iB][1])]
    iC=int(np.argmax(R['C']['E'])); C2=[round(R['C']['pts'][iC][0]),round(R['C']['pts'][iC][1])]
    NPS='https://www.nps.gov/grsa/planyourvisit/hiking.htm'
    run('sanddunes','great-sand-dunes','Great Sand Dunes','Great Sand Dunes National Park and Preserve, the tallest dunes in North America, below the Sangre de Cristo Mountains in Colorado',p,R,
     {'A1':(0,0,'AB'),'A2':(A2[0],A2[1],'A'),'A3':(round(HDx[0]),round(HDx[1]),'A'),'B2':(B2[0],B2[1],'B'),'B3':(round(SDx[0]),round(SDx[1]),'B'),
      'C1':(round(MS[0]),round(MS[1]),'C'),'C2':(C2[0],C2[1],'C'),'D1':(round(OS[0]),round(OS[1]),'D'),'D2':(round(OE[0]),round(OE[1]),'D')},
     [('A1','AB','Dunes Parking Lot','Both dune hikes start at the main Dunes Parking Lot. There are no marked trails on the dunes: you pick your own way over the sand.'),
      ('A2','A','Medano Creek crossing','The walk starts across about half a mile of the Medano Creek bed. In late spring and early summer the creek can flow here in little waves the park calls surge flow; much of the year the bed is dry sand.'),
      ('A3','A','High Dune on First Ridge','The most common goal for hikers. The National Park Service lists it as 688 feet from base to top. From here you can see the whole dunefield, with Star Dune to the west.'),
      ('B2','B','Medano Creek bed','The way to Star Dune follows the Medano Creek bed south from the parking lot, about 2 miles by the park’s count, until the big pyramid-shaped dune comes into view.'),
      ('B3','B','Star Dune','One of the two tallest dunes in North America. The park lists it as 736 feet from base to summit. Its arms come from winds blowing from several directions.'),
      ('C1','C','Montville Trailhead','The Montville Nature Trail starts at the Montville and Mosca Pass trailhead, across the road from the visitor center area.'),
      ('C2','C','Montville highpoint','A shady trail along Mosca Creek, named for a late-1800s settlement of about 20 houses. From its high point you can see Mount Herard, the dunes and the valley.'),
      ('D1','D','Dunes Overlook Trailhead','The Dunes Overlook Trail starts near Piñon Flats Campground, on the Sand Ramp Trail, and climbs through piñon and juniper.'),
      ('D2','D','Dunes Overlook','A view across the first ridge of dunes from the foothills of the Sangre de Cristo Mountains.')],
     [dict(id='A',name='High Dune on First Ridge',short='High Dune',official=round(R['A']['mi'],1),unit='round trip',route='Out and back',time='2–4 hr',level='Strenuous',every=50,desc='There is no trail. From the Dunes Parking Lot you cross about half a mile of the Medano Creek bed, then zigzag up the ridgelines to the top. The National Park Service lists 2.5 miles round trip and about 2 hours (up to 4 if you are not used to the altitude); AllTrails lists 3.1 mi. The line on the map is one way up; walking in soft sand is slow.'),
      dict(id='B',name='Star Dune',short='Star Dune',official=round(R['B']['mi'],1),unit='round trip',route='Out and back',time='6–9 hr',level='Very strenuous',every=80,desc='There is no trail. Walk south down the Medano Creek bed until Star Dune comes into view, then follow a ridge to its summit. Distance measured on the map; the National Park Service lists 6 miles round trip and about 6 hours (up to 9), and AllTrails lists 7.3 mi.'),
      dict(id='C',name='Montville Nature Trail',short='Montville',official=0.5,unit='loop',route='Loop',time='20–30 min',level='Easy',every=30,desc='A short, shady loop along Mosca Creek through the forest, with signs about the old Montville settlement and a high point that looks out over the dunes. AllTrails lists 0.5 mi.'),
      dict(id='D',name='Dunes Overlook Trail',short='Dunes Overlook',official=round(R['D']['mi'],1),unit='round trip',route='Out and back',time='1–1.5 hr',level='Moderate',every=40,desc='A climb through piñon and juniper to a viewpoint over the first ridge of dunes. Distance measured on the map from the trailhead; the National Park Service lists 2.3 miles round trip from Loop 2 of Piñon Flats Campground, and AllTrails lists 2.8 mi.')],
     G,80,1.2,99999,'gsd',[dict(id='mc',**p.creek(['46280695'],G,minor=False,every=80))],'',[],
     along(R,'A',150,30)+along(R,'B',150,30),
     [sp('beeplant','Rocky Mountain beeplant','Cleomella serrulata','#D46BC0','spike',[7,8,9],'The flower people record most here by far: tall pink-purple clusters that bees and hummingbirds love, often on the sand sheet near the dunes.',350),
      sp('sandverbena','Small-flowered sand-verbena','Tripterocalyx micranthus','#E8B9A0','dome',[5,6,7],'A low plant of loose sand with pale flowers and papery winged seed pods.',350),
      sp('buckwheat','James’ buckwheat','Eriogonum jamesii','#F2E6C4','dome',[7,8,9],'Flat-topped clusters of tiny cream flowers on low, woolly-leaved mats.',400),
      sp('hedgehog','Scarlet hedgehog cactus','Echinocereus coccineus','#E2442C','cup',[5,6],'A small clump of spiny stems with bright red cup flowers in early summer.',450),
      sp('gilia','Scarlet gilia','Ipomopsis aggregata','#E64A3A','tube',[6,7,8],'Red trumpet flowers that hummingbirds visit, in the foothills along the trails.',400),
      sp('columbine','Colorado blue columbine','Aquilegia coerulea','#8FA8EA','tube',[6,7],'Colorado’s state flower, blue and white with long spurs, in the shady forest. Please leave it for the next person.',450)],
     [('deer','C',0.5,1,90,'at'),('chipmunk','C',0.2,-1,50,'at'),('pronghorn','D',0.25,-1,420,'path'),('elk','D',0.4,1,520,'at'),('snake','D',0.3,1,60,'path')],
     ['deer','pronghorn','elk','chipmunk','snake','lizard','magpie','towhee','bluebird'],
     dict(deer=('Mule deer','The mammal people record most here: big ears and a black-tipped tail, often near the campground and the trails at dawn and dusk.'),pronghorn=('Pronghorn','Tan and white, on the open grasslands of the valley. They are the fastest land animals in North America.'),elk=('Elk','Herds graze the grasslands around the dunes, mostly at dawn and dusk. Give them plenty of room.'),chipmunk=('Least chipmunk','Small and striped, darting between rocks and shrubs in the foothills.'),snake=('Gopher snake','A big, harmless snake that sometimes hisses and shakes its tail like a rattlesnake. Leave it alone and it will leave you alone.'),lizard=('Plateau fence lizard','The reptile people record most here: a spiny gray-brown lizard that basks on rocks and logs.'),magpie=('Black-billed magpie','Black and white with a very long tail, noisy around the campground.'),towhee=('Green-tailed towhee','The bird people record most here: a rusty cap and olive-green back, scratching under the shrubs.'),bluebird=('Mountain bluebird','Sky blue, often perched on fences and shrubs over the grasslands.')),
     dict(h2='The tallest dunes in North America',p='Great Sand Dunes sits at the foot of the Sangre de Cristo Mountains. There are no trails on the dunes themselves: hikers cross the Medano Creek bed and pick their own way up the ridges to High Dune or Star Dune. In the forest to the east, the Montville Nature Trail and the Dunes Overlook Trail are short walks with shade and views. Click anything on the trail for a quick note.',numbers='Lettered stops belong to each trail: A3 is High Dune and B3 is Star Dune.',wild_h='Wildlife at Great Sand Dunes',note='In summer afternoons the sand can reach 150°F, and thunderstorms with lightning build quickly over the dunes, so hike early in the morning or in the evening. The park sits above 8,000 feet: carry plenty of water, go slowly, and turn back if a storm is coming.'+NOTE),
     {'A':[('Hiking · Great Sand Dunes (NPS)',NPS),('High Dune on First Ridge · AllTrails',AT+'colorado/high-dune-trail')],'B':[('Hiking · Great Sand Dunes (NPS)',NPS),('Star Dune · AllTrails',AT+'colorado/star-dune-trail')],'C':[('Montville and Mosca Pass trails · NPS','https://www.nps.gov/thingstodo/hike-montville-and-mosca-pass-trails.htm'),('Montville Nature Trail · AllTrails',AT+'colorado/montville-nature-trail')],'D':[('Hiking · Great Sand Dunes (NPS)',NPS),('Dunes Overlook Trail · AllTrails',AT+'colorado/dunes-overlook-trail')]},
     {'all':0.0,'A':0.0,'B':0.0,'C':0.0,'D':0.0},
     'Great Sand Dunes National Park, Colorado: High Dune on First Ridge, Star Dune, the Montville Nature Trail and the Dunes Overlook Trail, as an interactive 3D map with stops, wildlife and wildflowers.',
     pal={"ground": "#EAD9B8", "groundN": "#E1CDA8", "rock": "#D8C29A", "rockDeep": "#C9AF85", "ridge": "#F4E9D2", "riparian": "#E4DDC8", "conifer": "#5E7A44", "oak": "#6F8A55", "shrub": "#B5B07A"})
    ground('great-sand-dunes')
