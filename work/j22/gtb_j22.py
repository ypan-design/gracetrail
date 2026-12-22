import sys,json,math
_P='/home/user/claude/parks/'
_q=open(_P+'gtb_f18pm.py').read().split("if WH=='kilgore':")[0]
exec(_q)
import os
_G=json.load(open('/mnt/files/gtb/j22ph.json')) if os.path.exists('/mnt/files/gtb/j22ph.json') else {'sph':{},'pm':{}}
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
if WH=='chimney':
    p=Park('chimney',35.6354,-83.4698)
    TH=(0,0); OP=(-2465,-3285)
    R={'A':route_xy(p,TH,OP,TH)}
    for q in R: Park.smooth_E(R[q],9); p.describe(R[q],q)
    R0=route_xy(p,TH,OP); FB=p.at_mile(R0,0.3)[0]
    rp=[w for w in p.W if w.get('tags',{}).get('name')=='Road Prong Trail'][0]; RJ=jn(p,R0,p.xy(rp['p'][0]) if math.dist(p.xy(rp['p'][0]),(0,0))<math.dist(p.xy(rp['p'][-1]),(0,0)) else p.xy(rp['p'][-1]))
    print('RJ',RJ,bounds(R))
    if DRY: sys.exit(0)
    G=bounds(R,1400)
    run('chimney','chimney-tops','Chimney Tops','Chimney Tops Trail in Great Smoky Mountains National Park, Tennessee',p,R,
     {'A1':(TH[0],TH[1],'A'),'A2':(FB[0],FB[1],'A'),'A3':(RJ[0],RJ[1],'A'),'A4':(OP[0],OP[1],'A')},
     [('A1','A','Chimney Tops Trailhead','The trailhead is a parking area on Newfound Gap Road (US 441), about 7 miles from Sugarlands Visitor Center. A parking tag is needed to park anywhere in the park for more than 15 minutes.'),
      ('A2','A','Footbridges over Road Prong','Early on, the trail crosses the rushing Road Prong and its side streams on footbridges, with small cascades below.'),
      ('A3','A','Road Prong Trail junction','The Road Prong Trail branches off here toward more waterfalls and Indian Gap. The Chimney Tops Trail keeps climbing, and from here the hardest part begins.'),
      ('A4','A','Chimney Tops observation point','The trail now ends at this observation point, about a quarter mile below the rocky summit pinnacles. The pinnacles were badly damaged by the 2016 Chimney Tops 2 Fire, and the last part of the trail is closed. Please do not go past the closed sign.')],
     [dict(id='A',name='Chimney Tops Trail',short='Chimney Tops',official=3.5,unit='round trip',route='Out and back',time='2–3 hr',level='Strenuous',every=110,desc='From Newfound Gap Road across Road Prong on footbridges, past the Road Prong Trail junction, then steeply up stone steps to the observation point that looks at the Chimney Tops pinnacles and Mount Le Conte. Back the same way. The Park Service lists 3.5 miles round trip; AllTrails lists 4.2 mi with about 1,470 feet of climbing.')],
     G,60,1.0,99999,'mixed',[],KIT2,[],
     along(R,'A',130,40),
     [sp('phacelia','Fringed phacelia','Phacelia fimbriata','#F2EEF4','star',[4,5],'The wildflower people record most along this trail: white drifts of small fringed flowers in spring.',500),
      sp('umbrellaleaf','Umbrella-leaf','Diphylleia cymosa','#F4F4EE','star',[5,6],'Huge split leaves like umbrellas, with small white flowers, along wet seeps and streams.',400),
      sp('redtrillium','Red trillium','Trillium erectum','#8E1F3A','cup',[4,5],'Three leaves and one dark red flower with three petals, in the shady forest in spring.',450),
      sp('beebalm','Scarlet beebalm','Monarda didyma','#D8253A','dome',[7,8],'Bright red ragged flower heads that hummingbirds love, in summer.',500),
      sp('rhodo','Great rhododendron','Rhododendron maximum','#F6E3EC','dome',[6,7],'Big evergreen shrubs that make tunnels along the streams, with white to pale pink flowers in early summer.',600)],
     [('squirrel','A',0.12,1,70,'at'),('bear','A',0.2,-1,260,'path'),('chipmunk','A',0.3,1,60,'at'),('turkey','A',0.08,-1,220,'at'),('deer','A',0.38,1,240,'path'),('raccoon','A',0.03,1,160,'at')],
     ['squirrel','bear','chipmunk','turkey','deer','raccoon'],
     dict(squirrel=('Red squirrel','The mammal people record most here: small, red-brown and noisy, in the spruce and pine. People in the Smokies call it a boomer.'),bear=('Black bear','The Smokies are known for black bears. Stay well back, never feed them, and keep food packed away.'),chipmunk=('Eastern chipmunk','Striped and fast, usually carrying something in its cheeks.'),turkey=('Wild turkey','Big birds that walk the forest floor in small flocks.'),deer=('White-tailed deer','Most often at dawn and dusk. They flash the white under their tails when they run.'),raccoon=('Raccoon','Busy at night along the streams. Never leave food out.')),
     dict(h2='Two stone pinnacles in the Smokies',p='The Chimney Tops are a pair of rocky pinnacles above Newfound Gap Road. The trail crosses Road Prong and climbs steeply to an observation point that looks across at the pinnacles and Mount Le Conte. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A4 is the observation point.',wild_h='Wildlife along the trail',note='The 2016 Chimney Tops 2 Fire started near the summit, and the last quarter mile to the pinnacles is still closed for safety. The trail is steep with stone steps, and pets are not allowed. Check the park website for current conditions.'+NOTE),
     {'A':[('Hike to Chimney Tops Overlook · National Park Service','https://www.nps.gov/thingstodo/hike-to-chimney-tops-overlook.htm'),('Chimney Tops Trail · AllTrails',AT+'tennessee/chimney-tops-trail')]},
     {'all':0.0,'A':0.0},
     'Chimney Tops in Great Smoky Mountains National Park, Tennessee: the Chimney Tops Trail over Road Prong to the observation point below the pinnacles, as an interactive 3D map with stops, wildlife and wildflowers.')
    ground('chimney-tops')
if WH=='hawksbill':
    p=Park('hawksbill',38.5562,-78.3868)
    TH=(0,0); SU=(-2362,-312); UT=(-1810,-4573); BN=(-2572,-401); SA=(-4736,-660); SM=(-4026,-1223)
    R={'A':route_xy(p,TH,SU,TH),'B':route_xy(p,UT,SU,UT),'C':route_xy(p,TH,SA,SM,SU,TH)}
    for q in R: Park.smooth_E(R[q],9); p.describe(R[q],q)
    print(bounds(R))
    if DRY: sys.exit(0)
    G=bounds(R,1300)
    CLF=(-3700,-700)
    run('hawksbill','hawksbill-mountain','Hawksbill Mountain','Hawksbill, the highest peak in Shenandoah National Park, Virginia',p,R,
     {'A1':(TH[0],TH[1],'A'),'B1':(UT[0],UT[1],'B'),'A2':(BN[0],BN[1],'A'),'A3':(SU[0],SU[1],'A'),'C2':(SA[0],SA[1],'C')},
     [('A1','AC','Hawksbill Gap Parking','A parking area on Skyline Drive at mile 45.5. The Lower Hawksbill Trail climbs steeply from here, and the loop starts on the Appalachian Trail.'),
      ('B1','B','Upper Hawksbill Parking','A parking area on Skyline Drive at mile 46.5. The Upper Hawksbill Trail is the gentlest way to the top.'),
      ('C2','C','Salamander Trail junction','The loop leaves the white-blazed Appalachian Trail here and climbs the blue-blazed Salamander Trail toward the summit.'),
      ('A2','ABC','Byrds Nest 2 Shelter','A stone day-use shelter just below the top, one of several built in the park with money from Senator Harry Byrd.'),
      ('A3','ABC','Hawksbill summit platform','At 4,051 feet, Hawksbill is the highest peak in Shenandoah National Park. The stone viewing platform looks over the Shenandoah Valley, the Blue Ridge and the Virginia Piedmont.')],
     [dict(id='A',name='Lower Hawksbill Trail',short='Lower Hawksbill',official=1.6,unit='round trip',route='Out and back',time='1–1.5 hr',level='Moderate',every=70,desc='The shortest and steepest way up: from Hawksbill Gap Parking straight up the Lower Hawksbill Trail to Byrds Nest 2 Shelter and the summit platform, then back down. The Park Service lists about 690 feet of climbing; AllTrails lists 1.6 mi round trip.'),
      dict(id='B',name='Upper Hawksbill Trail',short='Upper Hawksbill',official=2.1,unit='round trip',route='Out and back',time='1.5 hr',level='Easy',every=70,desc='The easiest way to the top: from Upper Hawksbill Parking up a wide trail through the woods, then the fire road to Byrds Nest 2 Shelter and the viewing platform. Back the same way. The Park Service lists 2.1 miles round trip and 520 feet of climbing.'),
      dict(id='C',name='Hawksbill Loop',short='Hawksbill Loop',official=2.9,unit='loop',route='Loop',time='2 hr',level='Moderate',every=70,desc='From Hawksbill Gap south on the Appalachian Trail, up the Salamander Trail to the summit, then down the Lower Hawksbill Trail. The Park Service lists a 2.9-mile circuit; the best views are from the rocks near the top of the Salamander Trail.')],
     G,40,1.0,99999,'mixed',[],KIT2,[],
     along(R,'A',100,35)+along(R,'C',100,35),
     [sp('stonecrop','Allegheny stonecrop','Hylotelephium telephioides','#E9B7C2','dome',[8,9],'The plant people record most here: thick pale leaves on the summit rocks and pink flower heads in late summer. It is rare in Virginia.',600),
      sp('columbine','Red columbine','Aquilegia canadensis','#D9472B','cup',[4,5,6],'Nodding red and yellow flowers on rocky ledges in spring.',600),
      sp('whitetrillium','Large white trillium','Trillium grandiflorum','#F7F4F0','cup',[4,5],'Big three-petaled white flowers on the forest floor that turn pink as they age.',450),
      sp('canviolet','Canada violet','Viola canadensis','#F1EEF6','star',[5,6],'A white violet with a yellow center and purple lines, in the high forest.',450),
      sp('flypoison','Fly poison','Amianthium muscitoxicum','#F3F1E2','dome',[6,7],'A tall spike of creamy flowers in early summer. Every part of it is poisonous, so just look.',500)],
     [('deer','C',0.15,1,240,'path'),('bear','B',0.35,-1,260,'path'),('chipmunk','A',0.3,1,60,'at'),('turkey','B',0.15,1,200,'at')],
     ['deer','bear','chipmunk','turkey','woodpecker'],
     dict(deer=('White-tailed deer','The mammal people record most here, often right beside Skyline Drive at dawn and dusk.'),bear=('Black bear','Shenandoah has many black bears. Give them room and never feed them.'),chipmunk=('Eastern chipmunk','Striped and fast, darting between the summit rocks.'),turkey=('Wild turkey','Big birds that walk the forest and the road edges in small flocks.'),woodpecker=('Hairy woodpecker','Black and white, drumming on dead trees near the top.')),
     dict(h2='The top of Shenandoah',p='Hawksbill is the highest peak in Shenandoah National Park. Three short trails from Skyline Drive reach the stone viewing platform on top, near Byrds Nest 2 Shelter. Click anything on a trail for a quick note.',numbers='Lettered stops belong to their trail: A3 is the summit platform, shared by all three.',wild_h='Wildlife on the mountain',note='All three trails start from Skyline Drive, and an entrance fee is required. Pets must be on a leash no longer than 6 feet. The trails can be icy in winter. The north face of Hawksbill drops about 2,500 feet into Timber Hollow, so stay back from the cliff edges.'+NOTE),
     {'A':[('Hawksbill Summit · National Park Service','https://www.nps.gov/thingstodo/hawksbill-summit.htm'),('Hawksbill Summit · AllTrails',AT+'virginia/hawksbill-summit')],
      'B':[('Hawksbill Summit via Upper Hawksbill · National Park Service','https://www.nps.gov/thingstodo/upper-hawksbill-summit.htm'),('Upper Hawksbill Trail · AllTrails',AT+'virginia/upper-hawksbill-trail')],
      'C':[('Hawksbill trail map (PDF) · National Park Service','https://www.nps.gov/shen/planyourvisit/upload/Hawksbill_RoadTrail.pdf'),('Hawksbill Loop Trail · AllTrails',AT+'virginia/hawksbill-gap-loop')]},
     {'all':0.0,'A':0.0,'B':0.0,'C':0.0},
     'Hawksbill Mountain in Shenandoah National Park, Virginia: the Lower Hawksbill, Upper Hawksbill and Hawksbill Loop trails to the highest point in the park, as an interactive 3D map with stops, wildlife and wildflowers.')
    ground('hawksbill-mountain')
if WH=='cascadepass':
    p=Park('cascadepass',48.47549,-121.07513)
    TH=(0,0); CP=(3873,-2865); SG=(7029,3553)
    R={'A':route_xy(p,TH,CP,TH),'B':route_xy(p,TH,CP,SG,CP,TH)}
    for q in R: Park.smooth_E(R[q],9); p.describe(R[q],q)
    R1=route_xy(p,TH,CP,SG); SW=p.at_mile(R1,1.6)[0]
    R2=route_xy(p,CP,SG); SH=p.at_mile(R2,0.8)[0]; AR=p.at_mile(R2,1.5)[0]
    print(bounds(R),SW,SH,AR)
    if DRY: sys.exit(0)
    G=bounds(R,1500)
    CL=KIT2+lake(p,'/mnt/files/gtb/nom_DoubtfulLake.json',5385)
    run('cascadepass','cascade-pass','Cascade Pass','Cascade Pass and Sahale Arm in North Cascades National Park, Washington',p,R,
     {'A1':(TH[0],TH[1],'A'),'A2':(SW[0],SW[1],'A'),'A3':(CP[0],CP[1],'A'),'B4':(SH[0],SH[1],'B'),'B5':(AR[0],AR[1],'B'),'B6':(SG[0],SG[1],'B')},
     [('A1','AB','Cascade Pass Trailhead','The trailhead is at the end of the Cascade River Road, about 23 miles from Marblemount. The last miles are gravel, narrow and steep, and the road usually opens to the trailhead by the end of June.'),
      ('A2','AB','Forest switchbacks','The trail climbs through the forest on many long, easy switchbacks, with Johannesburg Mountain and its hanging glaciers across the valley.'),
      ('A3','AB','Cascade Pass','At about 5,400 feet, the pass looks east into Pelton Basin and the Stehekin valley. Camping is not allowed at the pass itself.'),
      ('B4','B','Doubtful Lake viewpoint','The Sahale Arm Trail climbs steeply north from the pass to a rounded shoulder near 6,000 feet, where Doubtful Lake comes into view far below and Sahale Mountain rises ahead.'),
      ('B5','B','Sahale Arm','A long ridge of subalpine meadows and talus. Meadows here turn red and orange in fall. Mountain goats are often seen along this part of the trail.'),
      ('B6','B','Sahale Glacier Camp','At about 7,600 feet, the end of the trail at the foot of the Sahale Glacier. Camping here needs a backcountry permit. The glacier itself is for climbers with ice gear only.')],
     [dict(id='A',name='Cascade Pass Trail',short='Cascade Pass',official=7.4,unit='round trip',route='Out and back',time='4–5 hr',level='Moderate',every=150,desc='From the end of the Cascade River Road up long forest switchbacks and across meadows to Cascade Pass. Back the same way. The Park Service lists 3.7 miles one way with 1,700 feet of climbing; AllTrails lists 7 mi round trip. It is the most popular trail in the park.'),
      dict(id='B',name='Cascade Pass and Sahale Arm',short='Sahale Arm',official=11.8,unit='round trip',route='Out and back',time='7–9 hr',level='Strenuous',every=150,desc='To Cascade Pass, then steeply north up the Sahale Arm Trail past the Doubtful Lake viewpoint and along the meadow ridge to Sahale Glacier Camp. Back the same way. The Park Service lists 5.9 miles one way to Sahale Glacier with 3,940 feet of climbing; AllTrails lists 11.7 mi round trip.')],
     G,80,1.0,99999,'conifer',[],CL,[],
     along(R,'B',150,50),
     [sp('heath','Pink mountain heath','Phyllodoce empetriformis','#D45CA8','dome',[7,8],'The flower people record most here: low mats of needle-like leaves covered in small pink bells.',700),
      sp('wcolumbine','Western columbine','Aquilegia formosa','#E2442F','cup',[6,7,8],'Nodding red and yellow flowers that hummingbirds visit.',700),
      sp('monkey','Lewis’ monkeyflower','Erythranthe lewisii','#E05A9A','cup',[7,8],'Bright pink flowers along wet seeps and streams in the meadows.',700),
      sp('valerian','Sitka valerian','Valeriana sitchensis','#F4F1EA','dome',[7,8],'Round heads of tiny white flowers, sweet-smelling, all over the meadows.',700),
      sp('partridge','Partridgefoot','Luetkea pectinata','#F1EED8','dome',[7,8],'Low mats of finely cut leaves with fluffy cream flower spikes, near melting snow.',700)],
     [('marmot','B',0.32,1,110,'at'),('pika','B',0.4,-1,90,'at'),('chipmunk','A',0.45,1,70,'at'),('bear','A',0.18,-1,320,'path'),('goat','B',0.42,1,420,'at')],
     ['marmot','pika','chipmunk','bear','goat','ptarmigan'],
     dict(marmot=('Hoary marmot','The mammal people record most here: a big silver-gray marmot that whistles loudly from the rocks.'),pika=('American pika','A tiny round relative of rabbits that lives in talus and squeaks when you pass.'),chipmunk=('Cascade golden-mantled ground squirrel','Like a big chipmunk without face stripes, found only in the Cascades. Please don’t feed it.'),bear=('Black bear','Often seen eating berries in the meadows in late summer. Give them lots of room.'),goat=('Mountain goat','Often seen along Sahale Arm. Stay at least 50 yards away and never let them lick salt from you or your gear.'),ptarmigan=('White-tailed ptarmigan','A grouse of the high rocks that is mottled in summer and white in winter, very hard to spot.')),
     dict(h2='Into the heart of the North Cascades',p='Cascade Pass is the most popular hike in North Cascades National Park. Its trail climbs from the end of the Cascade River Road to a pass among glaciers, and the Sahale Arm Trail keeps going up a meadow ridge to the foot of the Sahale Glacier. Click anything on a trail for a quick note.',numbers='Lettered stops belong to their trail: A3 is Cascade Pass, B6 is Sahale Glacier Camp.',wild_h='Wildlife in the high country',note='The Cascade River Road usually opens to the trailhead by the end of June; it is gravel, narrow and steep near the end. Dogs are not allowed. Overnight stays need a backcountry permit from the park. Snow can cover the trail into July, and Sahale Arm has steep slopes and loose rock.'+NOTE),
     {'A':[('Cascade Pass / Sahale Arm Trail · National Park Service','https://www.nps.gov/noca/planyourvisit/cascade-pass-trail.htm'),('Cascade Pass Trail · AllTrails',AT+'washington/cascade-pass-trail--3')],
      'B':[('Cascade Pass / Sahale Arm Trail · National Park Service','https://www.nps.gov/noca/planyourvisit/cascade-pass-trail.htm'),('Cascade Pass and Sahale Arm Trail · AllTrails',AT+'washington/cascade-pass-and-sahale-arm-trail--2')]},
     {'all':0.0,'A':0.0,'B':0.0},
     'Cascade Pass in North Cascades National Park, Washington: the Cascade Pass Trail and the Sahale Arm Trail to Sahale Glacier Camp, as an interactive 3D map with stops, wildlife and wildflowers.',
     pal={"ground":"#E3DFD0","groundN":"#D9D4C2","rock":"#CDC8BA","rockDeep":"#B1AB9C","ridge":"#EFECE3","oak":"#5E7A4A","shrub":"#8E9A6E"})
    ground('cascade-pass')
if WH=='ingalls':
    p=Park('ingalls',47.43675,-120.93703)
    TH=(0,0); IP=(408,8221); LK=(-15,12682)
    R={'A':route_xy(p,TH,IP,LK,IP,TH)}
    for q in R: Park.smooth_E(R[q],9); p.describe(R[q],q)
    R0=route_xy(p,TH,IP,LK); JC=(-349,1377); HB=jn(p,R0,(-700,10900))
    print(bounds(R),HB)
    if DRY: sys.exit(0)
    G=bounds(R,1500)
    CL=KIT2+lake(p,'/mnt/files/gtb/nom_LakeIngalls.json',6463)
    run('ingalls','lake-ingalls','Lake Ingalls','Lake Ingalls by the Ingalls Way Trail in the Alpine Lakes Wilderness, Washington',p,R,
     {'A1':(TH[0],TH[1],'A'),'A2':(JC[0],JC[1],'A'),'A3':(IP[0],IP[1],'A'),'A4':(HB[0],HB[1],'A'),'A5':(LK[0],LK[1],'A')},
     [('A1','A','Esmeralda Trailhead','Also called the Lake Ingalls Trailhead, at the end of the North Fork Teanaway Road. A recreation pass is needed to park, and the lot fills early in summer and fall.'),
      ('A2','A','Ingalls Way junction','About half a mile in, turn right onto the Ingalls Way Trail, #1390. Going straight leads into Esmeralda Basin instead. Dogs are not allowed past here on the way to Lake Ingalls.'),
      ('A3','A','Ingalls Pass','The trail climbs to Ingalls Pass, where Mount Stuart suddenly fills the view across Headlight Basin. A herd of mountain goats lives around the pass.'),
      ('A4','A','Headlight Basin','A rocky basin of larches and meadows below Ingalls Peak. The larches turn gold in October. The way to the lake has some scrambling on rock slabs.'),
      ('A5','A','Lake Ingalls','A deep blue lake under Ingalls Peak, with Mount Stuart across the valley. Camping is not allowed at the lake.')],
     [dict(id='A',name='Lake Ingalls via Ingalls Way',short='Lake Ingalls',official=9.1,unit='round trip',route='Out and back',time='5–7 hr',level='Strenuous',every=160,desc='From the Esmeralda Trailhead, right onto the Ingalls Way Trail, up to Ingalls Pass, across Headlight Basin and over rock slabs to Lake Ingalls. Back the same way. AllTrails lists 9.1 mi round trip with about 2,740 feet of climbing.')],
     G,80,1.0,99999,'conifer',[],CL,[],
     along(R,'A',150,50),
     [sp('lewisia','Columbian lewisia','Lewisia columbiana','#E7A9CF','star',[6,7],'A rosette of fleshy leaves in rock cracks, with small pink-striped white flowers.',700),
      sp('gilia','Scarlet gilia','Ipomopsis aggregata','#E0442C','star',[6,7,8],'Red trumpet flowers on tall stems, a favorite of hummingbirds.',700),
      sp('primrose','Snow dwarf primrose','Androsace nivalis','#D55FA6','dome',[6,7],'Tiny magenta flowers on silvery cushions, found only in the mountains of central Washington.',700),
      sp('anemone','Drummond’s anemone','Anemone drummondii','#F4F2EE','cup',[6,7],'White cups on fuzzy stems, blooming close to melting snow.',700),
      sp('paintbrush','Elmer’s paintbrush','Castilleja elmeri','#EDE6B5','dome',[7,8],'Pale yellow paintbrush found only in the central Washington Cascades.',700)],
     [('pika','A',0.3,1,90,'at'),('chipmunk','A',0.12,-1,70,'at'),('goat','A',0.36,1,300,'at'),('marmot','A',0.42,-1,110,'at')],
     ['pika','chipmunk','goat','marmot','nutcracker'],
     dict(pika=('American pika','The mammal people record most here: a tiny round relative of rabbits that squeaks from the talus.'),chipmunk=('Cascade golden-mantled ground squirrel','Like a big chipmunk without face stripes, found only in the Cascades. Please don’t feed it.'),goat=('Mountain goat','A herd lives around Ingalls Pass and is used to people. Stay at least 50 yards away, never feed them, and pee on rocks away from the trail so goats don’t follow the salt.'),marmot=('Hoary marmot','A big silver-gray marmot that whistles from the boulders.'),nutcracker=('Clark’s nutcracker','The bird people record most here: gray with black and white wings, caching pine seeds in the high country.')),
     dict(h2='A blue lake under Mount Stuart',p='Lake Ingalls sits in the Alpine Lakes Wilderness below Ingalls Peak, with the granite wall of Mount Stuart across the valley. The Ingalls Way Trail climbs to Ingalls Pass and crosses Headlight Basin to the lake. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A5 is the lake.',wild_h='Wildlife above the trees',note='The trail is in Okanogan-Wenatchee National Forest and the Alpine Lakes Wilderness; fill out the free self-issued wilderness permit at the trailhead. Dogs are not allowed on the Ingalls Way Trail or at Lake Ingalls. Camping is not allowed at the lake. Snow and ice can stay near the pass into summer and return early in fall.'+NOTE),
     {'A':[('Esmeralda Trailhead · USDA Forest Service','https://fs.usda.gov/r06/okanogan-wenatchee/recreation/esmeralda-trailhead'),('Lake Ingalls via Ingalls Way Trail · AllTrails',AT+'washington/lake-ingalls')]},
     {'all':0.0,'A':0.0},
     'Lake Ingalls in the Alpine Lakes Wilderness, Washington: the Ingalls Way Trail over Ingalls Pass and through Headlight Basin to the lake below Mount Stuart, as an interactive 3D map with stops, wildlife and wildflowers.',
     pal={"ground":"#E3DFD0","groundN":"#D9D4C2","rock":"#CDC8BA","rockDeep":"#B1AB9C","ridge":"#EFECE3","oak":"#5E7A4A","shrub":"#8E9A6E"})
    ground('lake-ingalls')
