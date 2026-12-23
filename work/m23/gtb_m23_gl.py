
exec(open('/home/user/claude/parks/gtb_m23h.py').read())
if WH=='greylock':
    p=Park('greylock',42.6372643,-73.1659939)
    S=(0,0); GS=p.xy([-73.15024,42.6189]); BS=p.xy([-73.14518,42.62728]); CS=p.xy([-73.15629,42.61069]); PB=p.xy([-73.166781,42.625122])
    R={'A':route_xy(p,GS,PB,S,PB,GS,avoid=('Cheshire',)),'B':route_xy(p,BS,S,BS,avoid=('Thunderbolt Ski','Gould')),'C':route_xy(p,CS,S,CS,avoid=('Gould',))}
    for q in R: Park.smooth_E(R[q],9); p.describe(R[q],q)
    print('bounds',bounds(R,900))
    if DRY: sys.exit(0)

    import numpy as np
    import fauna as _fa
    _fa.TREE_RULES['gl']='if(mk<0.25){type="conifer";p=0.05;}\n    else if(cd<230){type=tr()<.4?"syc":"oak";p=0.4;}\n    else if(g>1.25)type=null;\n    else if(e>3000){type=tr()<.75?"conifer":"syc";p=0.36+cl*.2;}\n    else{const r0=tr();type=r0<.55?"oak":r0<.75?"syc":r0<.88?"gold":"conifer";p=0.38+cl*.25;}'
    G=bounds(R,900)
    iP=min(range(len(R['A']['pts'])//2),key=lambda i:math.dist(R['A']['pts'][i],PB)); A2=[round(R['A']['pts'][iP][0]),round(R['A']['pts'][iP][1])]
    iJ=next(i for i,c in enumerate(R['B']['cum']) if c>=2.42*5280); B2=[round(R['B']['pts'][iJ][0]),round(R['B']['pts'][iJ][1])]
    iO=next(i for i,c in enumerate(R['C']['cum']) if c>=1.0*5280); C2=[round(R['C']['pts'][iO][0]),round(R['C']['pts'][iO][1])]
    TOWER="""
  // Veterans War Memorial Tower (photos: Famartin, Rodriguezmichael10): a tall tapering granite column on a round terrace, a ring gallery near the top, and a glass globe beacon. Drawn about 6x life size.
  {const X=6,q=G(0,0),b=q.y-0.1,u=S*X,cy=(t,bt)=>new THREE.CylinderGeometry(t,bt,1,28);
   part(world,cy(1,1),"#CBC7BD",q.x,b+3*u,q.z,42*u,6*u,42*u,1.03);
   part(world,cy(1,1),"#D4D0C7",q.x,b+8*u,q.z,22*u,6*u,22*u,1.04);
   part(world,cy(0.58,1),"#DEDBD3",q.x,b+11*u+33*u,q.z,15*u,66*u,15*u,1.04);
   part(world,cy(1,0.92),"#CFCBC1",q.x,b+77*u+4*u,q.z,10.5*u,8*u,10.5*u,1.04);
   for(let i=0;i<10;i++){const a=i/10*6.283;part(world,box,"#6E7C86",q.x+Math.cos(a)*10.6*u,b+81*u,q.z+Math.sin(a)*10.6*u,1.6*u,3*u,1.6*u,0);}
   part(world,cy(0.85,0.85),"#E6E3DC",q.x,b+87*u,q.z,7*u,4*u,7*u,1.04);
   part(world,new THREE.SphereGeometry(1,22,16),"#BFE6F0",q.x,b+93*u,q.z,6*u,6.4*u,6*u,1.03);
   part(world,new THREE.SphereGeometry(1,16,8,0,6.29,0,1.3),"#9A978F",q.x,b+98.5*u,q.z,2.6*u,1.6*u,2.6*u,1.03);}
"""
    GL='https://www.mass.gov/locations/mount-greylock-state-reservation'; MI='https://www.mass.gov/doc/hiking-trail-mileages-mount-greylock-state-reservation/download'
    run('greylock','mount-greylock','Mount Greylock','Mount Greylock, the highest point in Massachusetts, in the Berkshires above Adams and North Adams',p,R,
     {'A1':(round(GS[0]),round(GS[1]),'A'),'A2':(A2[0],A2[1],'A'),'A3':(0,0,'ABC'),'B1':(round(BS[0]),round(BS[1]),'B'),'B2':(B2[0],B2[1],'B'),'C1':(round(CS[0]),round(CS[1]),'C'),'C2':(C2[0],C2[1],'C')},
     [('A1','A','Gould Trail trailhead','The Gould Trail starts on the east side of the mountain, above the town of Adams.'),
      ('A2','A','Peck’s Brook Lean-to','The Gould Trail climbs along Peck’s Brook through the forest. A lean-to shelter stands near the brook before the trail meets the Appalachian Trail.'),
      ('A3','ABC','Mount Greylock summit','At 3,491 feet, the highest point in Massachusetts. The 93-foot Veterans War Memorial Tower was built in 1931 and 1932 and dedicated in 1933; Bascom Lodge stands nearby. The tower and lodge are open in the warm season.'),
      ('B1','B','Bellows Pipe Trail trailhead','The Bellows Pipe Trail starts from the Greylock Glen side of the mountain, near Adams and North Adams.'),
      ('B2','B','Appalachian Trail junction','The Bellows Pipe Trail climbs through the narrow valley between Mount Greylock and Ragged Mountain and meets the Appalachian Trail for the last stretch to the summit.'),
      ('C1','C','Cheshire Harbor trailhead','The Cheshire Harbor Trail starts at the end of West Mountain Road in Adams, past Greylock Greenhouses.'),
      ('C2','C','Old Adams Road','About a mile up, the trail crosses Old Adams Road. The state lists this first mile as moderate; above it the climb gets strenuous.')],
     [dict(id='A',name='Gould Trail to Mount Greylock',short='Gould Trail',official=5.7,unit='round trip',route='Out and back',time='4–5 hr',level='Strenuous',every=60,desc='Up the east side along Peck’s Brook past the lean-to, then on the Appalachian Trail to the summit and the Veterans War Memorial Tower. Back the same way. Massachusetts DCR rates the Gould Trail strenuous; AllTrails lists 5.7 mi round trip.'),
      dict(id='B',name='Bellows Pipe Trail to Mount Greylock',short='Bellows Pipe',official=5.9,unit='round trip',route='Out and back',time='4–5 hr',level='Strenuous',every=60,desc='The most popular way up: through the Bellows Pipe, the valley between Mount Greylock and Ragged Mountain, then on the Appalachian Trail to the top. Back the same way. AllTrails lists 5.9 mi round trip with about 2,200 feet of climbing.'),
      dict(id='C',name='Cheshire Harbor Trail to Mount Greylock',short='Cheshire Harbor',official=6.5,unit='round trip',route='Out and back',time='4–5 hr',level='Strenuous',every=60,desc='From the end of West Mountain Road in Adams up the Cheshire Harbor Trail to the Appalachian Trail and the summit. Massachusetts DCR lists 3.3 miles one way to the summit; AllTrails lists 6.5 mi round trip.')],
     G,80,1.0,99999,'gl',[],TOWER,[],
     [(0,0,420)]+along(R,'B',200,30),
     [sp('redtrillium','Red trillium','Trillium erectum','#7A1F35','cup',[4,5],'The wildflower people record most here: three dark red petals on the forest floor in spring.',450),
      sp('springbeauty','Carolina spring beauty','Claytonia caroliniana','#F1D6E4','star',[4,5],'Tiny white-pink flowers with pink stripes, among the first to bloom in the spring woods.',400),
      sp('violet','Canada violet','Viola canadensis','#F4F1F6','star',[5,6],'White violets with a yellow center, in rich, moist woods.',400),
      sp('bluebead','Bluebead lily','Clintonia borealis','#E9DC6A','cup',[5,6],'Nodding yellow bells above shiny leaves, followed by bright blue berries.',450),
      sp('paintedtrillium','Painted trillium','Trillium undulatum','#F6F0F2','cup',[5,6],'Three white petals with a red V in the middle, in the cool high forest.',450),
      sp('dutchman','Dutchman’s breeches','Dicentra cucullaria','#F7F5EE','spike',[4,5],'White flowers shaped like tiny pants hung upside down, in early spring.',400)],
     [('bear','B',0.25,1,260,'path'),('deer','A',0.2,-1,180,'at'),('turkey','C',0.15,1,160,'at'),('squirrel','A',0.42,1,70,'at')],
     ['porcupine','bear','deer','turkey','squirrel','newt','junco'],
     dict(porcupine=('North American porcupine','The mammal people record most on the mountain: slow, round and covered in quills. Give it room and keep dogs away.'),bear=('Black bear','Black bears live on Mount Greylock. Keep food packed away and make some noise on the trail.'),deer=('White-tailed deer','Seen in the lower woods, mostly at dawn and dusk.'),turkey=('Wild turkey','Flocks walk the forest floor and the meadows of Greylock Glen.'),squirrel=('American red squirrel','Small and noisy, chattering in the spruce near the top.'),newt=('Eastern newt','The animal people record most here: young newts, called red efts, walk the wet trails after rain. Please don’t pick them up.'),junco=('Dark-eyed junco','The bird people record most here: slate gray with a white belly and white flashes in its tail.')),
     dict(h2='The top of Massachusetts',p='Mount Greylock is the highest mountain in Massachusetts, crowned by the Veterans War Memorial Tower. Three popular trails climb its east side from Adams and North Adams, each joining the Appalachian Trail for the last stretch to the summit. Click anything on the trail for a quick note.',numbers='Lettered stops belong to each trail: A3 is the summit, shared by all three.',wild_h='Wildlife on Mount Greylock',note='All three trails are steep, rocky and strenuous. The summit is often windy and much colder than the trailheads, and fog can roll in fast: carry water, warm layers and rain gear. In winter, check the state’s winter safety tips before you go.'+NOTE),
     {'A':[('Hiking trail mileages · Mass DCR',MI),('Gould Trail to Mt Greylock Summit · AllTrails',AT+'massachusetts/gould-trail-to-mt-greylock-summit--2')],'B':[('Mount Greylock State Reservation · Mass DCR',GL),('Mount Greylock via Bellows Pipe Trail · AllTrails',AT+'massachusetts/mount-greylock-via-bellows-pipe-trail--2')],'C':[('Hiking trail mileages · Mass DCR',MI),('Cheshire Harbor Trail to Mount Greylock · AllTrails',AT+'massachusetts/cheshire-harbor-trail-to-mount-greylock')]},
     {'all':0.0,'A':0.0,'B':0.0,'C':0.0},
     'Mount Greylock, Massachusetts: the Bellows Pipe, Gould and Cheshire Harbor trails to the highest point in the state and its Veterans War Memorial Tower, as an interactive 3D map with stops, wildlife and wildflowers.',
     pal={"ground": "#C4E5C8", "groundN": "#ADD7B4", "oak": "#4E7F3A", "sycamore": "#9DBF4E", "gold": "#E39A3C", "conifer": "#2E5A3C"})
    ground('mount-greylock')
