import sys,json,math
_P='/home/user/claude/parks/'
_q=open(_P+'gtb_f18pm.py').read().split("if WH=='kilgore':")[0]
exec(_q)
import os
_G=json.load(open('/mnt/files/gtb/k23ph.json')) if os.path.exists('/mnt/files/gtb/k23ph.json') else {'sph':{},'pm':{}}
for _k,_v in _G['sph'].items(): _J['sph'][_k]=_v
for _k,_v in _G['pm'].items(): _J['pm'][_k]=_v
SPK.update({'chimney':{'Chimney Tops Trailhead':['12','5'],'Footbridges over Road Prong':['4','6'],'Chimney Tops observation point':['13','8','7']},
 'hawksbill':{'Hawksbill summit platform':['9','11','0','30'],'Byrds Nest 2 Shelter':['34']},
 'cascadepass':{'Cascade Pass':['5','7','15'],'Doubtful Lake viewpoint':['2','1'],'Sahale Arm':['0','8'],'Sahale Glacier Camp':['22','20']},
 'ingalls':{'Ingalls Pass':['24','19'],'Headlight Basin':['1'],'Lake Ingalls':['10','9','20']}})
def lake(p,fn,e,n=48):
    g=json.load(open(fn))[0]['geojson']['coordinates'][0]
    k=max(1,len(g)//n); P=[p.xy(c) for c in g[::k]]
    return 'lakeAt(%s,%d);\n'%(json.dumps([[round(a),round(b)] for a,b in P]),e)
def jn(p,r,pt):
    i=min(range(len(r['pts'])),key=lambda i:math.dist(r['pts'][i],pt)); return [round(r['pts'][i][0]),round(r['pts'][i][1])]
DRY=len(sys.argv)>2 and sys.argv[2]=='dry'
def bounds(R,m=1500):
    xs=[q[0] for k in R for q in R[k]['pts']]; ns=[q[1] for k in R for q in R[k]['pts']]
    return (int(round(min(xs)-m,-2)),int(round(max(xs)+m,-2)),int(round(min(ns)-m,-2)),int(round(max(ns)+m,-2)))
NPS_SM='Great Smoky Mountains National Park'
import mk_sheet as _mk
for _k,_n,_c in [('junco','Dark-eyed junco','#5B6068'),('coati','White-nosed coati','#8A6A48'),('roadrunner','Greater roadrunner','#7A6A55')]:
    _mk.WILD_LIB.setdefault(_k,_k+':{name:"%s",color:"'+_c+'",sum:"%s"}'); _mk.WILD_DEFAULT.setdefault(_k,(_n,''))
_fin23=finalize
_TL23={'marcy':4900,'barr':11800,'katahdin':3700}
def finalize(folder,cfg,*a,**k):
    if WH in _TL23: cfg['treeline_ft']=_TL23[WH]
    return _fin23(folder,cfg,*a,**k)
def atE(r,e):
    i=next(i for i,v in enumerate(r['E']) if v>=e); return [round(r['pts'][i][0]),round(r['pts'][i][1])]
SPK.update({'marcy':{'Adirondak Loj trailhead':['0','2'],'Marcy Dam':['66','67','63'],'Mount Marcy summit':['46','50','49','47']},
 'barr':{'Barr Trail trailhead':['33'],'Barr Camp':['42'],'A-Frame shelter':['44','55'],'Pikes Peak summit':['57','47','50']}})
if WH=='marcy':
    p=Park('marcy',44.18288,-73.96255)
    TH=(0,0); S=p.xy([-73.9236983,44.1127777]); MD=p.xy([-73.9511185,44.158334]); PJ=p.xy([-73.9353617,44.1515266]); IF=p.xy([-73.9282725,44.1402465])
    R={'A':route_xy(p,TH,S,TH,avoid=('Ski',))}
    for q in R: Park.smooth_E(R[q],9); p.describe(R[q],q)
    print(bounds(R))
    if DRY: sys.exit(0)
    G=bounds(R,1600)
    run('marcy','mount-marcy','Mount Marcy','Mount Marcy, the highest peak in New York, in the Adirondack High Peaks Wilderness',p,R,
     {'A1':(TH[0],TH[1],'A'),'A2':(MD[0],MD[1],'A'),'A3':(PJ[0],PJ[1],'A'),'A4':(IF[0],IF[1],'A'),'A5':(round(S[0]),round(S[1]),'A')},
     [('A1','A','Adirondak Loj trailhead','The Van Hoevenberg Trail starts at the High Peaks Information Center parking lot near Adirondak Loj, run by the Adirondack Mountain Club. There is a fee to park, and the lot fills early on summer and fall weekends.'),
      ('A2','A','Marcy Dam','About 2.3 miles in, the trail reaches Marcy Dam. Tropical Storm Irene damaged the dam in 2011 and the pond is mostly gone, but the view up to Wright Peak and Avalanche Mountain is still a favorite rest stop.'),
      ('A3','A','Phelps Mountain Trail junction','The trail to Phelps Mountain branches off here. The Van Hoevenberg Trail keeps following Marcy Brook upstream.'),
      ('A4','A','Indian Falls','At about 4.3 miles the trail crosses Marcy Brook on bare rock ledges. A short unmarked path to the right leads to the top of Indian Falls, with a wide view of the MacIntyre Range. Above here the trail gets steep and rocky.'),
      ('A5','A','Mount Marcy summit','At 5,344 feet, Mount Marcy is the highest point in New York. The bare rock summit is above treeline, with views over the whole High Peaks. Stay on the rock and marked path: the alpine plants up here are rare and easily crushed.')],
     [dict(id='A',name='Van Hoevenberg Trail',short='Mount Marcy',official=round(R['A']['mi'],1),unit='round trip',route='Out and back',time='9–12 hr',level='Very strenuous',every=150,desc='The most popular route up the highest peak in New York: from Adirondak Loj past Marcy Dam and Indian Falls, then steeply up rock slabs above treeline to the summit. Back the same way. Lake Placid’s official visitor guide lists 7.4 miles one way (14.8 round trip); AllTrails lists 14.6 mi round trip with about 3,500 feet of climbing.')],
     G,110,1.0,4900,'conifer',[],KIT2,[],
     along(R,'A',200,50),
     [sp('bunchberry','Bunchberry','Cornus canadensis','#F6F4EC','star',[6,7],'The plant people record most here: a tiny dogwood with four white petal-like leaves, then red berries in late summer.',450),
      sp('bluebead','Bluebead lily','Clintonia borealis','#E9DC6A','cup',[6],'Nodding yellow bells above shiny leaves in the spruce woods, followed by bright blue berries.',450),
      sp('ladyslipper','Pink lady’s slipper','Cypripedium acaule','#E79AB8','cup',[5,6],'A wild orchid with one pink pouch-shaped flower. Please never pick it.',500),
      sp('paintedtrillium','Painted trillium','Trillium undulatum','#F6F0F2','cup',[5,6],'Three white petals with a red V in the middle, in the cool forest in spring.',450),
      sp('gentian','Narrowleaf gentian','Gentiana linearis','#5B63C9','cup',[8,9],'Deep blue flowers that stay almost closed, in wet spots in late summer.',550)],
     [('squirrel','A',0.1,1,80,'at'),('chipmunk','A',0.18,-1,60,'at'),('beaver','A',0.31,1,140,'at'),('deer','A',0.08,-1,240,'path'),('bear','A',0.45,1,300,'path')],
     ['squirrel','chipmunk','beaver','deer','bear','junco'],
     dict(squirrel=('American red squirrel','The mammal people record most here, along with the chipmunk: small, red-brown and noisy in the spruce.'),chipmunk=('Eastern chipmunk','Striped and fast, darting across the trail in the woods.'),beaver=('American beaver','Beavers live in the ponds and brooks of the High Peaks. Look for chewed stumps and dams.'),deer=('White-tailed deer','Seen near the trailhead and in the lower woods, mostly at dawn and dusk.'),bear=('Black bear','Black bears live in the High Peaks. Campers here must keep food in a bear-resistant canister.'),junco=('Dark-eyed junco','The bird people record most here: slate gray with a white belly and white flashes in its tail.')),
     dict(h2='The top of New York',p='Mount Marcy is the highest mountain in New York. The Van Hoevenberg Trail from Adirondak Loj is the shortest and most popular way up, past Marcy Dam and Indian Falls to the open rock summit. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A5 is the summit.',wild_h='Wildlife in the High Peaks',note='This is a long, hard day hike in the High Peaks Wilderness: start early, carry plenty of water and warm layers, and turn back in bad weather. The summit is often windy and much colder than the trailhead. Overnight campers in the Eastern High Peaks must carry a bear-resistant food canister. There is a fee to park at the Adirondak Loj lot.'+NOTE),
     {'A':[('Mount Marcy · Lake Placid (official visitor guide)','https://www.lakeplacid.com/hiking/mount-marcy'),('Mount Marcy via Van Hoevenberg Trail · AllTrails',AT+'new-york/mount-marcy-via-van-hoevenberg-trail--5')]},
     {'all':0.0,'A':0.0},
     'Mount Marcy in the Adirondack High Peaks, New York: the Van Hoevenberg Trail from Adirondak Loj past Marcy Dam and Indian Falls to the highest point in the state, as an interactive 3D map with stops, wildlife and wildflowers.')
    ground('mount-marcy')
if WH=='barr':
    p=Park('barr',38.85577,-104.93235)
    TH=(0,0); S=p.xy([-105.0439523,38.8404012])
    R0=route_xy(p,TH,S,avoid=('Incline',)); Park.smooth_E(R0,9)
    BC=atE(R0,10180); AF=atE(R0,11900)
    R={'A':route_xy(p,TH,BC,TH,avoid=('Incline',)),'B':route_xy(p,TH,S,TH,avoid=('Incline',))}
    for q in R: Park.smooth_E(R[q],9); p.describe(R[q],q)
    print(bounds(R),BC,AF)
    if DRY: sys.exit(0)
    G=bounds(R,1500)
    run('barr','barr-trail','Barr Trail','Barr Trail from Manitou Springs to the summit of Pikes Peak, Colorado',p,R,
     {'A1':(TH[0],TH[1],'A'),'A2':(BC[0],BC[1],'A'),'B3':(AF[0],AF[1],'B'),'B4':(round(S[0]),round(S[1]),'B')},
     [('A1','AB','Barr Trail trailhead','The trail starts above the Cog Railway depot off Ruxton Avenue in Manitou Springs. Parking at the trailhead costs a fee and fills early; the free Manitou shuttle also stops here.'),
      ('A2','AB','Barr Camp','About 6.5 miles up, at 10,200 feet, Barr Camp is a log cabin camp run by volunteers, with picnic tables and restrooms. It is the halfway point to the summit and a good turnaround for a long day hike.'),
      ('B3','B','A-Frame shelter','An open shelter about 9 miles up, just below treeline. Above here the trail climbs in long switchbacks over bare rock and tundra.'),
      ('B4','B','Pikes Peak summit','The top of Pikes Peak, 14,115 feet. The summit has a visitor center, and the Cog Railway and the Pikes Peak Highway also come up here, so some hikers ride up and walk down.')],
     [dict(id='A',name='Barr Camp via Barr Trail',short='Barr Camp',official=round(R['A']['mi'],1),unit='round trip',route='Out and back',time='6–8 hr',level='Strenuous',every=150,desc='From Manitou Springs up the steep switchbacks above town, then through the forest on the long, steady grade to Barr Camp at 10,200 feet. Back the same way. AllTrails lists 12.9 mi round trip with about 3,500 feet of climbing.'),
      dict(id='B',name='Pikes Peak via Barr Trail',short='Pikes Peak',official=round(R['B']['mi'],1),unit='round trip',route='Out and back',time='12–16 hr',level='Very strenuous',every=150,desc='The whole Barr Trail: past Barr Camp and the A-Frame shelter at treeline, then up switchbacks above the trees to the summit of Pikes Peak. The Forest Service calls it more difficult, with a long sustained grade. Most people climb about 7,400 feet, and many ride the Cog Railway or a shuttle down instead of hiking back. AllTrails lists 24.2 mi round trip.')],
     G,110,1.0,11900,'conifer',[],KIT2,[],
     along(R,'B',200,50),
     [sp('springbeauty','Alpine springbeauty','Claytonia megarhiza','#E9A6CE','star',[6,7],'The plant people record most here: a fat rosette of leaves in the summit rocks with pink-and-white flowers.',600),
      sp('penstemon','Sidebells penstemon','Penstemon secundiflorus','#B48BD6','tube',[5,6],'Lavender trumpets all on one side of the stem, on the dry lower slopes.',450),
      sp('campion','Moss campion','Silene acaulis','#E86AA6','dome',[6,7],'A tight green cushion covered in tiny pink flowers, on the tundra above treeline.',600),
      sp('primrose','Alpine primrose','Primula angustifolia','#C64FB2','star',[6,7],'A tiny magenta primrose with a yellow eye, tucked between the rocks high on the peak.',600),
      sp('pasque','Pasqueflower','Pulsatilla nuttalliana','#B9A8E0','cup',[4,5],'One of the first flowers of spring: fuzzy stems and pale purple cups.',450)],
     [('marmot','B',0.42,1,110,'at'),('bighorn','B',0.46,-1,320,'path'),('chipmunk','A',0.35,1,70,'at'),('bear','A',0.22,-1,300,'path'),('pika','B',0.4,-1,80,'at')],
     ['marmot','bighorn','chipmunk','bear','pika','raven'],
     dict(marmot=('Yellow-bellied marmot','The mammal people record most here: a big rock-loving rodent that whistles from the boulders near the summit.'),bighorn=('Bighorn sheep','A herd lives on Pikes Peak; you may see them on the rocky slopes high on the mountain.'),chipmunk=('Golden-mantled ground squirrel','Like a big chipmunk without face stripes. Please don’t feed it.'),bear=('Black bear','Black bears live in the forest on Pikes Peak. Give them room.'),pika=('American pika','A tiny round relative of rabbits that squeaks from the rock piles above treeline.'),raven=('Common raven','The bird people record most here: a big black bird riding the wind over the summit.')),
     dict(h2='From Manitou Springs to the top of Pikes Peak',p='Barr Trail climbs about 7,400 feet from Manitou Springs to the 14,115-foot summit of Pikes Peak, through forest to Barr Camp and the A-Frame shelter at treeline, then over open rock and tundra to the top. Click anything on a trail for a quick note.',numbers='Lettered stops belong to their trail: A2 is Barr Camp, B4 is the summit.',wild_h='Wildlife on Pikes Peak',note='This is a very long, high climb. Start early, carry plenty of water, and turn back if thunderstorms build: afternoon storms are common in summer and the top is exposed. Weather on the summit can be wintry any month. There is a fee to park at the trailhead.'+NOTE),
     {'A':[('Barr Trail #620 · USDA Forest Service','https://fs.usda.gov/r02/psicc/recreation/trails/barr-trail-620'),('Barr Camp via Barr Trail · AllTrails',AT+'colorado/barr-trail-to-barr-camp')],
      'B':[('Barr Trail #620 · USDA Forest Service','https://fs.usda.gov/r02/psicc/recreation/trails/barr-trail-620'),('Pikes Peak via Barr Trail · AllTrails',AT+'colorado/pikes-peak-via-barr-trail--2')]},
     {'all':1.2,'A':1.2,'B':1.2},
     'Barr Trail to Pikes Peak, Manitou Springs, Colorado: the trail to Barr Camp and on past the A-Frame shelter to the 14,115-foot summit, as an interactive 3D map with stops, wildlife and wildflowers.',
     pal={"ground":"#E6DCCB","groundN":"#DCD1BE","rock":"#D3BFA8","rockDeep":"#B89E86","ridge":"#F0E9DE","oak":"#5E7A4A","shrub":"#8E9A6E"})
    ground('barr-trail')
SPK.update({'katahdin':{'Katahdin Stream Campground':['1'],'Katahdin Stream Falls':['0'],'The Gateway':['7','9','11'],'Thoreau Spring':['15','14'],'Baxter Peak':['26','27','24']}})
if WH=='katahdin':
    p=Park('katahdin',45.8867,-68.99778)
    TH=(0,0); S=p.xy([-68.9212786,45.9043602]); F=p.xy([-68.9821859,45.8958904]); GW=p.xy([-68.9536882,45.8979223]); TS=p.xy([-68.9365541,45.8982733])
    R={'A':route_xy(p,TH,S,TH),'B':route_xy(p,TH,F,TH)}
    for q in R: Park.smooth_E(R[q],9); p.describe(R[q],q)
    print(bounds(R))
    if DRY: sys.exit(0)
    G=bounds(R,1500)
    c=(3880,3300); RK=['#9C8F86','#A89A90','#8A7E77','#B5A79C','#7E736C']
    CL=KIT2+"""
  // Katahdin Stream Falls (photo): white water spreading in several strands down steps of pinkish-gray granite in a mossy, wooded ravine, about 80 feet in all (drawn larger here)
"""+LF(c,420,50,55,dict(e0=1900,e1=1450,nc=19,jit=0.14,taper=0.15,tj=0.5,mf=0.7,L=[[0,0.4,1.0,RK,170],[0.4,0.75,0.8,RK,150,15],[0.75,1,0.6,RK,140,13]],st=[[-14,110,230,210,-2],[3,140,280,240,3],[18,80,170,170,0]],pool=0.9,pf=0.12,pc='#8FB9B4',blocks=8,bs=0.3,bc=RK,moss='#5F7F3C',seed=11))
    CVS=[CV(c,425,50,1900,1450)]
    run('katahdin','katahdin','Katahdin','Katahdin by the Hunt Trail in Baxter State Park, Maine',p,R,
     {'A1':(TH[0],TH[1],'A'),'A2':(4024,3347,'A'),'A3':(round(GW[0]),round(GW[1]),'A'),'A4':(round(TS[0]),round(TS[1]),'A'),'A5':(round(S[0]),round(S[1]),'A')},
     [('A1','AB','Katahdin Stream Campground','The Hunt Trail starts at Katahdin Stream Campground on the Park Tote Road. This is also the Appalachian Trail. Day hikers need a parking reservation for the Katahdin trailheads, and pets are not allowed anywhere in Baxter State Park.'),
      ('A2','AB','Katahdin Stream Falls','About 1.1 miles up, past a footbridge over Katahdin Stream, the trail climbs beside Katahdin Stream Falls. The water slides about 80 feet down granite steps in a deep, mossy ravine, one of the prettiest falls in the park.'),
      ('A3','A','The Gateway','After treeline the trail climbs the open Hunt Spur, using iron rungs and handholds to get over big boulders, and comes out at the top of the spur onto the Tableland.'),
      ('A4','A','Thoreau Spring','A flat, open spot on the Tableland where the Abol Trail and the Baxter Peak Cutoff join. The last stretch to the summit is a gentle climb over rocks.'),
      ('A5','A','Baxter Peak','At 5,267 feet, Baxter Peak is the top of Katahdin and the highest point in Maine. The famous sign here marks the northern end of the Appalachian Trail.')],
     [dict(id='A',name='Hunt Trail to Baxter Peak',short='Baxter Peak',official=round(R['A']['mi'],1),unit='round trip',route='Out and back',time='8–10 hr',level='Very strenuous',every=150,desc='The Appalachian Trail’s last climb: from Katahdin Stream Campground past Katahdin Stream Falls, up the rocky Hunt Spur and across the Tableland to Baxter Peak. Back the same way. The Appalachian Trail Conservancy lists 5.2 miles each way and over 4,000 feet of climbing; AllTrails lists 9.6 mi round trip.'),
      dict(id='B',name='Katahdin Stream Falls',short='Katahdin Stream Falls',official=round(R['B']['mi'],1),unit='round trip',route='Out and back',time='1–1.5 hr',level='Moderate',every=60,desc='The first part of the Hunt Trail, a gentle walk up beside Katahdin Stream and over a footbridge to the falls. Back the same way. Maine Trail Finder lists 2 miles round trip.')],
     G,80,1.0,99999,'conifer',[dict(id='ks',**p.creek(['443241904'],G,minor=False,every=60))],CL,CVS,
     along(R,'A',160,45)+[(c[0],c[1],650)],
     [sp('diapensia','Diapensia','Diapensia lapponica','#F7F6EE','star',[6],'The plant people record most here: tight cushions on the bare Tableland, covered in white flowers in June. It grows only on a few high peaks in the Northeast.',650),
      sp('labradortea','Labrador tea','Rhododendron groenlandicum','#F5F3EA','dome',[6,7],'A low shrub with white flower clusters and fuzzy rust-colored hairs under its leaves.',550),
      sp('cinquefoil','Three-toothed cinquefoil','Sibbaldiopsis tridentata','#F7F6EF','star',[6,7],'Small white flowers and shiny leaves with three teeth at the tip, between the rocks.',600),
      sp('azalea','Lapland rosebay','Rhododendron lapponicum','#C24FA8','dome',[6],'A tiny alpine rhododendron with bright magenta flowers, rare in Maine and found only up high.',650),
      sp('paintedtrillium','Painted trillium','Trillium undulatum','#F6F0F2','cup',[5,6],'Three white petals with a red V in the middle, in the forest near the campground.',400)],
     [('squirrel','A',0.04,1,80,'at'),('moose','A',0.3,-1,300,'path'),('chipmunk','B',0.25,1,60,'at'),('beaver','B',0.08,-1,150,'at'),('deer','A',0.06,-1,240,'path')],
     ['squirrel','moose','chipmunk','beaver','deer','raven'],
     dict(squirrel=('American red squirrel','The mammal people record most here: small, red-brown and noisy in the spruce.'),moose=('Moose','Moose are common in Baxter State Park, mostly near ponds and wet ground at dawn and dusk. Never get close.'),chipmunk=('Eastern chipmunk','Striped and fast, near the campground and the lower trail.'),beaver=('American beaver','Beavers live in the ponds and streams below the mountain.'),deer=('White-tailed deer','Seen in the woods and along the Park Tote Road.'),raven=('Common raven','The bird people record most up high: a big black bird riding the wind over the Tableland.')),
     dict(h2='The end of the Appalachian Trail',p='Katahdin is the highest mountain in Maine and the northern end of the Appalachian Trail. The Hunt Trail climbs from Katahdin Stream Campground past Katahdin Stream Falls, up the open Hunt Spur and across the Tableland to Baxter Peak. Click anything on a trail for a quick note.',numbers='Lettered stops belong to their trail: A2 is the falls, A5 is Baxter Peak.',wild_h='Wildlife in Baxter State Park',note='Baxter State Park has its own rules: day hikers need a Katahdin trailhead parking reservation, pets are not allowed, there are no trash cans (carry everything out), and there is no treated drinking water. The Hunt Spur has iron rungs and big boulders and is very exposed in bad weather; rangers can close the trails above treeline. Start early and turn back if the weather turns.'+NOTE),
     {'A':[('Hiker’s guide to Katahdin · Appalachian Trail Conservancy','https://appalachiantrail.org/experience/hike-the-trail/thru-hiking/finish-well/hikers-guide-to-katahdin/'),('Mount Katahdin via Hunt Trail · AllTrails',AT+'maine/mount-katahdin-via-hunt-trail')],
      'B':[('Katahdin Stream Falls · Maine Trail Finder','https://mainetrailfinder.com/trails/trail/katahdin-stream-falls'),('Katahdin Falls via Hunt Trail · AllTrails',AT+'maine/katahdin-falls-via-hunt-trail')]},
     {'all':-1.2,'A':-1.2,'B':-0.87},
     'Katahdin in Baxter State Park, Maine: the Hunt Trail past Katahdin Stream Falls and up the Hunt Spur to Baxter Peak, the northern end of the Appalachian Trail, as an interactive 3D map with stops, wildlife and wildflowers.')
    ground('katahdin')
