import sys,json,math
_P='/home/user/claude/parks/'
_q=open(_P+'gtb_f18pm.py').read().split("if WH=='kilgore':")[0]
exec(_q)
_G=json.load(open('/mnt/files/gtb/h20ph.json'))
for _k,_v in _G['sph'].items(): _J['sph'][_k]=_v
for _k,_v in _G['pm'].items(): _J['pm'][_k]=_v
SPK.update({'tallac':{'Mount Tallac summit':['18','2'],'Cathedral Lake':['16'],'Up the ridge':['23','25']}})
if WH=='tallac':
    p=Park('tallac',38.92186,-120.06826)
    S0=(0,0); MT=(-8711,-5783)
    R0=route_xy(p,S0,MT)
    FI=min(R0['pts'],key=lambda q:math.dist(q,(-2972,-7191)))
    CL=p.at_mile(R0,2.5)[0]; RG=p.at_mile(R0,0.8)[0]
    R={'A':route_xy(p,S0,CL,S0),'B':route_xy(p,S0,MT,S0)}
    for q in R: Park.smooth_E(R[q],9); p.describe(R[q],q)
    if len(sys.argv)>2 and sys.argv[2]=='dry': sys.exit(0)
    G=(-12500,3800,-14200,4100)
    run('tallac','mount-tallac','Mount Tallac','Mount Tallac, Floating Island Lake and Cathedral Lake above Lake Tahoe’s south shore, California',p,R,
     {'1':(S0[0],S0[1],'AB'),'2':(RG[0],RG[1],'AB'),'3':(FI[0],FI[1],'AB'),'4':(CL[0],CL[1],'AB'),'B1':(MT[0],MT[1],'B')},
     [('1','AB','Mount Tallac Trailhead','The trailhead is off Highway 89 near Baldwin Beach on Lake Tahoe’s south shore. Day hikers fill out a free, self-issued Desolation Wilderness permit here before starting.'),
      ('2','AB','Up the ridge','The trail climbs a ridge above Fallen Leaf Lake, with early views of Lake Tahoe and of Mount Tallac ahead.'),
      ('3','AB','Floating Island Lake','A small lake about 1.7 miles from the trailhead, under the cliffs of Mount Tallac. The trail this far is easy to moderate.'),
      ('4','AB','Cathedral Lake','About 2.5 miles in. Past this lake the trail turns steep and strenuous as it climbs the front face of Mount Tallac.'),
      ('B1','B','Mount Tallac summit','The top is about 9,735 feet high, only about three miles from Lake Tahoe’s shore. The view takes in Lake Tahoe, Emerald Bay and Fallen Leaf Lake, and the granite of the Desolation Wilderness to the west. The last part is a rocky scramble.')],
     [dict(id='A',name='Floating Island and Cathedral Lakes',short='Two lakes',official=5.2,unit='round trip',route='Out and back',time='2.5–3 hr',level='Moderate',every=120,desc='Along the ridge above Fallen Leaf Lake to Floating Island Lake and on to Cathedral Lake, the easier first part of the Mount Tallac Trail. Back the same way. AllTrails lists 5.2 mi.'),
      dict(id='B',name='Mount Tallac Trail',short='Mount Tallac',official=9.9,unit='round trip',route='Out and back',time='Most of a day',level='Strenuous',every=160,desc='Past both lakes and up the steep front face of Mount Tallac to the 9,735-foot summit, with about 3,300 feet of climbing and little shade on the upper half. Back the same way. Measured 9.2 mi on the map; AllTrails lists 9.9 mi.')],
     G,80,1.0,99999,'conifer',[],KIT2,[],
     along(R,'A',120,50)+along(R,'B',140,50),
     [sp('mariposa','Leichtlin’s mariposa lily','Calochortus leichtlinii','#FBF8F0','cup',[6,7,8],'The flower people record most here: three white petals with a yellow center and a dark spot on each.',600),
      sp('thistle','Anderson’s thistle','Cirsium andersonii','#B0306A','spike',[7,8,9],'A native thistle with tall, rose-red flower heads that hummingbirds love.',600),
      sp('tigerlily','Sierra tiger lily','Lilium parvum','#F07A1E','star',[6,7,8],'Small orange lilies with dark spots, in wet places by creeks and lakes.',300),
      sp('columbine','Western columbine','Aquilegia formosa','#E0402A','star',[6,7,8],'Red and yellow flowers that hang down with long spurs.',350),
      sp('catchfly','Douglas’ catchfly','Silene douglasii','#F6F1E4','star',[6,7,8],'Small white flowers with notched petals on dry, open slopes.',700),
      sp('mtpride','Mountain pride','Penstemon newberryi','#E04C9A','tube',[6,7],'Bright pink tubes spilling out of cracks in the granite.',800)],
     [('chipmunk','A',0.3,1,70,'at'),('marmot','B',0.42,-1,120,'at'),('pika','B',0.38,1,90,'at'),('bear','A',0.2,-1,420,'at'),('chipmunk','B',0.47,1,70,'at')],
     ['chipmunk','marmot','pika','bear','steller','osprey'],
     dict(chipmunk=('Golden-mantled ground squirrel','The mammal people record most here: like a big chipmunk without stripes on its face. Please don’t feed it.'),marmot=('Yellow-bellied marmot','A big, chunky rodent that suns itself on boulders and whistles when worried.'),pika=('American pika','A tiny round relative of rabbits that lives in rock piles up high and squeaks loudly.'),bear=('American black bear','Bears live around Lake Tahoe. Keep food packed away and give them lots of room.'),steller=('Steller’s jay','The bird people record most here: dark blue with a black crest, loud and bold.'),osprey=('Osprey','A fish hawk that nests near Emerald Bay and dives feet-first into the water.')),
     dict(h2='Two alpine lakes and a summit above Lake Tahoe',p='Mount Tallac rises above the southwest shore of Lake Tahoe, between Fallen Leaf Lake and Emerald Bay, on the edge of the Desolation Wilderness. The Mount Tallac Trail climbs a ridge to Floating Island Lake and Cathedral Lake, then goes steeply up to the summit. Click anything on the trail for a quick note.',numbers='Numbered stops are shared by both trails; B1 is the summit.',wild_h='Wildlife on Mount Tallac',note='The trail enters the Desolation Wilderness (Lake Tahoe Basin Management Unit). Day hikers need a free, self-issued wilderness permit from the trailhead; overnight trips need a permit in advance. Snow can cover the upper trail well into summer.'+NOTE),
     {'A':[('Mt. Tallac Trailhead · USDA Forest Service','https://www.fs.usda.gov/r05/laketahoebasin/recreation/mt-tallac-trailhead'),('Floating Island and Cathedral Lakes Trail · AllTrails',AT+'california/floating-island-cathedral-lakes-trail')],
      'B':[('Mt. Tallac Trailhead · USDA Forest Service','https://www.fs.usda.gov/r05/laketahoebasin/recreation/mt-tallac-trailhead'),('Mount Tallac Trail · AllTrails',AT+'california/mt-tallac-trail')]},
     {'all':2.6,'A':2.6,'B':2.6},
     'Mount Tallac above Lake Tahoe, California: the Mount Tallac Trail to Floating Island Lake, Cathedral Lake and the summit as an interactive 3D map with stops, wildlife and wildflowers.',
     pal={"ground":"#E4E0D2","groundN":"#DAD5C4","rock":"#C9C4B6","rockDeep":"#AEA898","ridge":"#EFECE2","oak":"#5E7A4A","shrub":"#8E9A6E"})
    ground('mount-tallac')
