import sys
_P='/home/user/claude/parks/'
_q=open(_P+'gtb_e17.py').read().split("if WH=='moxie':")[0].replace("'ph17pm.json'","'ph18.json'")
exec(_q)
SPK.update(json.load(open(_P+'spk18.json')))

if WH=='tumalo':
    p=Park('tumalo',44.031904,-121.566371)
    R={'A':route_xy(p,(0,0),(-159,741),(0,0)),'B':route_xy(p,(0,0),(-159,741),(-3020,3428),(-159,741),(0,0))}
    for q in R: Park.smooth_E(R[q],7); p.describe(R[q],q)
    G=(-4700,1500,-1300,4900); c=(-62,650); BA=['#4A4744','#57524D','#3F3C3A','#625B54']; RD=['#8A4A36','#9A5A40']
    CL=KIT2+"""
  // Tumalo Falls (photos): one tall white column dropping 97 ft off a rim of dark columnar basalt into a narrow canyon, reddish rock at the foot, a boulder creek below
"""+LF(c,150,331,96,dict(e0=5120,e1=4950,nc=25,jit=0.1,taper=0.06,tj=0.5,mf=0.3,L=[[0,1,1.0,BA,52],[0,0.35,1.08,BA,34,17],[0.55,1,0.96,['#5A4A40','#4E443E'],30]],st=[[0,40,58,46,0]],pool=0.5,pf=0.22,pc='#8FC9C9',blocks=16,bs=0.8,bc=BA,moss='#6F8F48',seed=5))+"""
  // Double Falls (two drops one above the other, about 23 and 29 ft)
"""+LF((-3110,3510),46,322,64,dict(e0=5262,e1=5236,nc=13,jit=0.12,taper=0.0,tj=0.5,mf=0.4,L=[[0,1,1.0,BA,36]],st=[[0,22,30,14,0]],pool=0.55,pf=0.15,pc='#8FC9C9',blocks=8,bs=0.5,bc=BA,moss='#6F8F48',seed=3))+LF((-3170,3590),40,322,60,dict(e0=5292,e1=5264,nc=11,jit=0.12,taper=0.0,tj=0.5,mf=0.4,L=[[0,1,1.0,BA,32]],st=[[0,18,26,12,0]],pool=0.5,pf=0.15,pc='#8FC9C9',blocks=6,bs=0.5,bc=BA,moss='#6F8F48',seed=4))+"""
  // overlook rail at the top of the falls
  {const q=G(-159,741),g=new THREE.Group();g.position.copy(q);g.rotation.y=0.9;world.add(g);part(g,box,"#8C6A47",0,0.35,0,1.6,0.1,0.1,0);[-0.75,0,0.75].forEach(k=>part(g,box,"#7E5F40",k,0.18,0,0.08,0.4,0.08,0));}
"""
    CVS=[CV(c,160,331,5120,4950)]+[CV(q,r,150,e+24,e) for q,r,e in (((-10,560),70,4968),((40,470),64,4964),((90,370),60,4960),((150,260),58,4955),((200,150),56,4948),((240,40),56,4940))]+[CV((-3110,3510),50,322,5262,5236),CV((-3170,3590),44,322,5292,5264)]
    run('tumalo','tumalo-falls','Tumalo Falls','Tumalo Falls near Bend, Oregon',p,R,
     {'A1':(0,0,'A'),'1':(-11,156,'AB'),'2':(-159,741,'AB'),'B1':(-1500,2300,'B'),'B2':(-3020,3428,'B')},
     [('A1','A','Tumalo Falls Day Use Area','Picnic tables and vault toilets, but no running water. Parking needs a $5 day pass or a Northwest Forest Pass. Forest Road 4603 is closed to cars from about November to May.'),
      ('1','AB','Lower viewpoint','A few steps from the parking lot you can already see the whole falls at the end of the canyon.'),
      ('2','AB','Tumalo Falls overlook','A fenced spot right at the top, about a quarter mile up the North Fork Trail. Tumalo Creek drops 97 feet off dark volcanic rock into the canyon.'),
      ('B1','B','North Fork Trail','The trail keeps climbing along the creek through the forest. Mountain bikes are allowed going uphill only, so listen for them behind you.'),
      ('B2','B','Double Falls','Two short drops, one right above the other, about 23 and 29 feet. Most people turn around here.')],
     [dict(id='A',name='Tumalo Falls and Overlook',short='Overlook',official=0.4,unit='round trip',route='Out and back',time='20–30 min',level='Easy',every=40,desc='From the day-use area up the start of the North Fork Trail to the fenced overlook at the top of the falls. Back the same way. AllTrails lists 0.6 mi.'),
      dict(id='B',name='Tumalo Falls and Double Falls',short='Double Falls',official=2.1,unit='round trip',route='Out and back',time='1–1.5 hr',level='Easy',every=70,desc='Past the top of Tumalo Falls and on up the North Fork Trail beside the creek to Double Falls. Back the same way.')],
     G,34,1.5,99999,'conifer',[dict(id='tc',**p.creek(['230328329'],G,minor=False,every=60)),dict(id='bc',**p.creek(['279480186'],G,minor=True,every=80))],CL,CVS,
     cone(c,(-113,737),260,200,130)+[(-159,741,110),(-11,156,90),(-3110,3510,140),(-3170,3590,120),(-3020,3428,90)]+along(R,'B',80,46),
     [sp('snowbrush','Snowbrush','Ceanothus velutinus','#F6F4EA','dome',[6,7],'A shrub with shiny, sticky leaves that covers the open slopes. In early summer it’s full of fluffy white flower bunches.',600),
      sp('pinedrops','Woodland pinedrops','Pterospora andromedea','#B5503A','tube',[6,7,8],'A tall reddish stalk with no green leaves at all. It gets its food from fungi in the soil instead of from sunlight.',600),
      sp('fireweed','Fireweed','Chamaenerion angustifolium','#D9479A','star',[7,8],'Tall pink spikes in sunny open spots. It’s one of the first plants to come back after a fire.',600),
      sp('bridesbonnet','Bride’s bonnet','Clintonia uniflora','#FBFAF4','cup',[6],'One small white flower above two shiny leaves, in the shade under the firs.',600),
      sp('monkeyflower','Lewis’ monkeyflower','Erythranthe lewisii','#E87FA8','tube',[7,8],'Pink flowers right along the wet edge of the creek. Bumblebees love it.',350),
      sp('columbine','Western columbine','Aquilegia formosa','#D9452E','tube',[6,7],'Red and yellow lanterns that hang down. Hummingbirds feed on them.',500)],
     [('squirrel','B',0.3,1,120,'at'),('chipmunk','A',0.5,-1,90,'at'),('deer','B',0.62,-1,320,'path'),('pika','B',0.4,1,260,'at'),('squirrel','B',0.8,-1,140,'at')],
     ['squirrel','chipmunk','deer','pika','steller'],
     {'squirrel':('Douglas squirrel','A small, loud squirrel that chatters at you from the fir trees.'),'chipmunk':('Golden-mantled ground squirrel','It looks like a big chipmunk, but there are no stripes on its face. Please don’t feed it.'),'deer':('Mule deer','Big ears and a black-tipped tail. Early morning is the best time to see them.'),'pika':('American pika','A tiny round relative of rabbits that lives in rock piles. Listen for a sharp squeak.'),'steller':('Steller’s jay','A dark blue jay with a black crest. It’s loud and it notices your snacks.')},
     dict(h2='A 97-foot waterfall west of Bend',p='Tumalo Falls is in the Deschutes National Forest, about 14 miles west of Bend, Oregon. Tumalo Creek pours off a cliff of dark volcanic rock into a deep canyon, and the trail climbs right to the top of it. Click anything on the trail for a quick note.',numbers='Plain numbers mark spots both trails share; lettered stops belong to one trail. B2 is Double Falls.',wild_h='Wildlife along Tumalo Creek',note='The day-use area is run by the Deschutes National Forest. Day use only, no camping. When the road is closed in winter, it is about a 3-mile walk each way from the gate.'+NOTE),
     {'A':[('Tumalo Falls Day Use Area · USDA Forest Service','https://www.fs.usda.gov/r06/deschutes/recreation/tumalo-falls-day-use-area'),('Tumalo Falls and Overlook · AllTrails',AT+'oregon/tumalo-falls-and-tumalo-falls-overlook-via-north-fork-trail')],'B':[('Tumalo Falls Day Use Area · USDA Forest Service','https://www.fs.usda.gov/r06/deschutes/recreation/tumalo-falls-day-use-area'),('Tumalo Falls and Double Falls · AllTrails',AT+'oregon/tumalo-falls-and-double-falls')]},{'all':0.5,'A':0.5,'B':0.6},
     'Tumalo Falls near Bend, Oregon: the short walk to the 97-foot waterfall and the North Fork Trail to Double Falls as an interactive 3D map with stops, wildlife and wildflowers.')
    ground('tumalo-falls'); tune('tumalo-falls',{'A':6.0,'B':2.6},[[-62,650,260],[-159,741,150],[-3110,3510,160],[-3170,3590,140]])

if WH=='panther':
    p=Park('panther',45.867171,-121.827133)
    R={'A':route_xy(p,(0,0),(-184,-90),(-418,-94),(-184,-90),(0,0))}
    for q in R: Park.smooth_E(R[q],5); p.describe(R[q],'A')
    G=(-1300,500,-1150,650); c=(-430,-20); BA=['#3F3B36','#4A4540','#36332F','#55504A']; MO='#5E7F33'
    SPR=[[k,4,7,6,0] for k in (-44,-36,-28,-20,-12,-4,4,12,20,28,36)]
    CL=KIT2+"""
  // Panther Creek Falls (photos): the creek drops in two heavy white steps on one side; beside it, a wide mossy wall laced with dozens of thin spring-fed streams falling into the same pool
"""+LF(c,72,60,46,dict(e0=1724,e1=1610,nc=13,jit=0.14,taper=0.25,tj=0.8,mf=0.8,L=[[0,0.5,1.0,BA,30],[0.5,1,0.86,BA,26]],st=[[0,14,24,18,0],[-16,7,10,10,-4],[14,6,9,10,4]],pool=0.62,pf=0.1,pc='#9CCFC9',blocks=12,bs=0.5,bc=BA,moss=MO,seed=5))+LF(c,70,322,56,dict(e0=1706,e1=1610,nc=17,jit=0.1,taper=0.3,tj=0.6,mf=0.95,L=[[0,1,1.0,BA,30],[0.3,1,1.06,BA,18,11]],st=SPR,pool=0.0,pf=0.1,pc='#9CCFC9',blocks=4,bs=0.4,bc=BA,moss=MO,seed=8))+LF((-466,-215),34,355,60,dict(e0=1605,e1=1575,nc=9,jit=0.12,taper=0.0,tj=0.6,mf=0.6,L=[[0,1,1.0,BA,22]],st=[[0,12,18,8,0]],pool=0.5,pf=0.15,pc='#9CCFC9',blocks=5,bs=0.4,bc=BA,moss=MO,seed=2))+"""
  // wooden viewing platform
  {const q=G(-418,-94),g=new THREE.Group();g.position.copy(q);g.rotation.y=0.2;world.add(g);part(g,box,"#8A6A4A",0,0.35,0,1.4,0.12,0.9,1.04);[-0.65,0,0.65].forEach(k=>part(g,box,"#6E5236",k,0.7,-0.42,0.07,0.6,0.07,0));part(g,box,"#6E5236",0,1.0,-0.42,1.4,0.07,0.07,0);}
"""
    CVS=[CV(c,78,10,1724,1610),CV((-450,-120),40,0,1612,1606),CV((-466,-215),38,355,1606,1575),CV((-500,-300),40,20,1578,1570)]
    run('panther','panther-creek-falls','Panther Creek Falls','Panther Creek Falls near Carson, Washington',p,R,
     {'A1':(0,0,'A'),'A2':(-184,-90,'A'),'A3':(-418,-94,'A')},
     [('A1','A','Trail 137 at Forest Road 65','The trail drops off the edge of the road a little way from the parking area. There isn’t much of a sign, so listen for the water.'),
      ('A2','A','Big old trees','The path winds steeply downhill under huge firs and cedars. It’s short, but the climb back up is real.'),
      ('A3','A','Viewing platform','Panther Creek falls in two steps, and right next to it, springs spill about 100 feet down a mossy wall into the same pool. Just downstream there’s one more short drop. Please stay behind the railings.')],
     [dict(id='A',name='Panther Creek Falls Trail #137',short='Panther Creek Falls',official=0.5,unit='round trip',route='Out and back',time='15–30 min',level='Moderate',every=30,desc='A short, steep trail down through old forest to a wooden platform in front of the falls. Back the same way. AllTrails lists 0.3 mi.')],
     G,12,1.3,99999,'conifer',[dict(id='pc',**p.creek(['150731770','1153355027'],G,minor=False,every=40))],CL,CVS,
     [(-430,-20,120),(-466,-215,70),(-418,-94,50),(-500,-300,60)]+along(R,'A',40,30),
     [sp('fairyslipper','Fairy slipper','Calypso bulbosa','#D97FB4','cup',[4,5],'A tiny pink orchid on the mossy forest floor in spring. It’s easy to step on, so watch your feet.',400),
      sp('trillium','Pacific trillium','Trillium ovatum','#FBFAF6','star',[3,4,5],'Three white petals that slowly turn pink as they get older.',400),
      sp('beargrass','Beargrass','Xerophyllum tenax','#F3F1DE','dome',[6,7],'A big round club of tiny white flowers on a tall stalk. Each clump only blooms every few years.',500),
      sp('vanillaleaf','Vanilla leaf','Achlys triphylla','#FBFAF6','tube',[5,6],'Three big leaves like a fan and a little white spike. The dried leaves smell like vanilla.',400),
      sp('bunchberry','Western bunchberry','Cornus unalaschkensis','#FBFAF2','cup',[5,6],'A tiny dogwood only a few inches tall, with bright red berries later.',400,[8,9]),
      sp('tigerlily','Columbia lily','Lilium columbianum','#F08A2A','tube',[6,7],'Orange petals curled back with dark spots, hanging down like little lanterns.',500)],
     [('squirrel','A',0.25,1,80,'at'),('chipmunk','A',0.55,-1,60,'at'),('deer','A',0.15,-1,220,'path'),('pika','A',0.1,1,160,'at')],
     ['squirrel','chipmunk','deer','pika','ptarmigan'],
     {'squirrel':('Douglas squirrel','A small, loud squirrel that chatters at you from the trees.'),'chipmunk':('Townsend’s chipmunk','A dark, shy chipmunk of the wet western forests.'),'deer':('Mule deer','Quiet in the trees. Look for big ears and a dark tail.'),'pika':('American pika','A tiny round cousin of rabbits that lives in rock piles. Listen for a sharp squeak.'),'ptarmigan':('Ruffed grouse','A speckled brown bird that bursts out from under your feet. In spring the males drum on logs.')},
     dict(h2='A waterfall and a wall of springs',p='Panther Creek Falls is in the Gifford Pinchot National Forest, up the Wind River valley north of Carson, Washington. A short, steep trail drops through big old trees to a wooden platform. From there you see Panther Creek fall in two steps, and right beside it, springs pouring down a mossy wall into the same pool. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A3 is the viewing platform.',wild_h='Wildlife along Panther Creek',note='The falls are in the Gifford Pinchot National Forest, and no permit is needed. Forest Road 65 is gravel with potholes. Stay on the trail and behind the railings; the rocks around the pool are steep and slippery.'+NOTE),
     {'A':[('Panther Creek Falls · Friends of the Columbia Gorge','https://gorgefriends.org/find-a-hike/panther-creek-falls/'),('Panther Creek Falls · Washington Trails Association','https://www.wta.org/go-hiking/hikes/panther-creek-falls'),('Panther Creek Falls Trail 137 · AllTrails',AT+'washington/panther-creek-falls-trail-137')]},{'all':-0.2,'A':-0.2},
     'Panther Creek Falls near Carson, Washington: the short trail to a two-step waterfall and a wall of springs as an interactive 3D map with stops, wildlife and wildflowers.')
    ground('panther-creek-falls'); tune('panther-creek-falls',{'A':8.0},[[-430,-20,130],[-466,-215,70],[-418,-94,40]])

if WH=='sittingbull':
    p=Park('sittingbull',32.246105,-104.697711)
    R={'A':route_xy(p,(0,0),(208,-206),(429,-360),(449,-846),(429,-360),(208,-206),(0,0))}
    for q in R: Park.smooth_E(R[q],5); p.describe(R[q],'A')
    G=(-900,1300,-1900,700); c=(385,-840); TR=['#CDB98F','#BFA77E','#D9C7A0','#B39B72']; MO='#6E8F3A'
    CL=KIT2+"""
  // Sitting Bull Falls (photos): a tall tan travertine bluff, its face draped in green moss, with many thin spring-fed streams falling side by side into clear pools with reeds
"""+LF(c,92,229,84,dict(e0=4806,e1=4668,nc=23,jit=0.16,taper=0.3,tj=0.9,mf=0.85,L=[[0,1,1.0,TR,40],[0,0.4,1.08,TR,26,14],[0.5,1,0.94,TR,30]],st=[[-30,6,10,14,-3],[-16,10,16,18,0],[-4,14,22,22,0],[10,9,14,18,2],[24,6,10,14,4]],pool=0.7,pf=0.12,pc='#8FD3C9',blocks=14,bs=0.7,bc=TR,moss=MO,seed=6))+"""
"""
    CVS=[CV(c,100,229,4806,4668),CV((430,-760),50,200,4670,4664),CV((440,-640),46,190,4666,4660)]
    run('sittingbull','sitting-bull-falls','Sitting Bull Falls','Sitting Bull Falls near Carlsbad, New Mexico',p,R,
     {'A1':(0,0,'A'),'A2':(429,-360,'A'),'A3':(449,-846,'A')},
     [('A1','A','Sitting Bull Falls day-use area','The road ends in a canyon with stone picnic shelters that the Civilian Conservation Corps built in 1940. There is a day-use fee.'),
      ('A2','A','Up the canyon','The trail follows the creek toward the cliff. All this water comes from springs, in the middle of the dry Guadalupe Mountains.'),
      ('A3','A','Sitting Bull Falls','Spring water drops about 150 feet over a cliff of travertine, a rock made from minerals the water leaves behind, into the pools at the bottom.')],
     [dict(id='A',name='Sitting Bull Falls Trail',short='Sitting Bull Falls',official=0.4,unit='round trip',route='Out and back',time='20–30 min',level='Easy',every=40,desc='From the picnic area up the canyon to the pools at the bottom of the falls. Back the same way. AllTrails lists 0.8 mi.')],
     G,14,1.4,99999,'desert',[dict(id='sb',**p.creek([],G,minor=True,every=60))] if False else [],CL,CVS,
     [(385,-840,140),(449,-846,60)]+along(R,'A',50,30),
     [sp('cardinalfl','Cardinal flower','Lobelia cardinalis','#C8102E','tube',[8,9,10],'Bright red spikes at the water’s edge. In the desert, it means there’s water here all year.',300),
      sp('goldcolumbine','Golden columbine','Aquilegia chrysantha','#F2C53D','tube',[4,5,6,7,8,9],'Big yellow flowers with long spurs, in shady wet spots near the springs.',350),
      sp('buckeye','Mexican buckeye','Ungnadia speciosa','#E7A1C2','cup',[3,4],'A small tree covered in pink flowers in early spring, before its leaves come out.',600),
      sp('hedgehog','Scarlet hedgehog cactus','Echinocereus coccineus','#D8322F','cup',[4,5],'Short spiny stems in clumps, with bright red cup flowers in spring.',700),
      sp('ocotillo','Ocotillo','Fouquieria splendens','#E2552E','tube',[3,4,5],'Tall thorny whips that look dead most of the year. After rain they get leaves and red flower tips.',800),
      sp('apacheplume','Apache plume','Fallugia paradoxa','#FBF8F0','cup',[4,5,6],'White flowers like little roses, then feathery pink seed tufts.',700)],
     [('squirrel','A',0.2,1,80,'at'),('deer','A',0.35,-1,260,'path'),('javelina','A',0.3,1,300,'at'),('elk','A',0.15,-1,600,'at')],
     ['squirrel','deer','javelina','elk','swift'],
     {'squirrel':('Rock squirrel','A big gray-brown squirrel that lives in the rocks and isn’t shy around picnic tables. Please don’t feed it.'),'deer':('Mule deer','Big ears and a black-tipped tail. Dawn and dusk are the best times to see them.'),'javelina':('Collared peccary','Also called a javelina. It looks like a small pig but isn’t one. They travel in groups.'),'elk':('Elk','People have photographed them in the hills around the canyon, mostly early or late in the day.'),'swift':('White-throated swift','Fast black-and-white birds that zip along the cliffs and nest in cracks in the rock.')},
     dict(h2='A 150-foot waterfall in the desert',p='Sitting Bull Falls is in the Lincoln National Forest, about 42 miles from Carlsbad, New Mexico. Springs feed a stream that pours over a cliff in the middle of dry desert hills. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A3 is the falls.',wild_h='Wildlife around the falls',note='The recreation area is run by the Guadalupe Ranger District of the Lincoln National Forest. Hours and fees change, so call 575-885-4181 before you drive out.'+NOTE),
     {'A':[('Sitting Bull Falls Recreation Area · USDA Forest Service','https://www.fs.usda.gov/r03/lincoln/recreation/sitting-bull-falls-recreation-area'),('Sitting Bull Falls Trail · AllTrails',AT+'new-mexico/sitting-bull-falls-trail')]},{'all':2.3,'A':2.3},
     'Sitting Bull Falls near Carlsbad, New Mexico: the short trail to a 150-foot spring-fed waterfall as an interactive 3D map with stops, wildlife and wildflowers.',pal='desert')
    ground('sitting-bull-falls'); tune('sitting-bull-falls',{'A':6.0},[[385,-840,170],[449,-846,60]])

if WH=='foster':
    p=Park('foster',35.182223,-85.6740167)
    R={'A':route_xy(p,(0,0),(-270,-372),(-484,-331),(-2185,-1396),(-2404,-1222),(-1038,365),(0,0)),
       'B':route_xy(p,(0,0),(-270,-372),(-484,-331),(-510,-260),(-484,-331),(-270,-372),(0,0)),
       'C':route_xy(p,(0,0),(-270,-372),(0,0))}
    for q in R: Park.smooth_E(R[q],5); p.describe(R[q],q)
    G=(-3300,700,-2200,1100); c=(-530,-215); SS=['#7D7468','#8F8678','#6B635A','#9A9080']
    CL=KIT2+"""
  // Foster Falls (photos): one white column dropping 60 ft off a layered sandstone caprock into a wide, deep pool, inside a bowl of gray, banded cliffs with hemlocks on top
"""+LF(c,92,324,100,dict(e0=1672,e1=1586,nc=25,jit=0.05,taper=0.0,tj=0.2,mf=0.4,L=[[0,0.16,1.08,SS,40],[0.14,0.4,1.0,SS,40],[0.38,0.7,0.97,SS,40],[0.68,1,1.0,SS,40]],st=[[0,18,30,26,0]],pool=0.72,pf=0.12,pc='#7FB6B0',blocks=12,bs=0.6,bc=SS,moss='#5F7F3C',seed=4))+"""
  // wire suspension bridge over Little Gizzard Creek
  {const a=G(-524,-338),b=G(-446,-326);a.y=b.y=Math.max(a.y,b.y)+0.25;bar(a,b,0.18,"#8A6A4A",0.06);[-1,1].forEach(s=>{const o=new THREE.Vector3(0,0.55,0),d=b.clone().sub(a).normalize(),n=new THREE.Vector3(-d.z,0,d.x).multiplyScalar(0.12*s);bar(a.clone().add(o).add(n),b.clone().add(o).add(n),0.03,"#5A5A5A",0.03);});}
"""
    CVS=[CV(c,98,324,1672,1586),CV((-480,-300),50,0,1590,1582),CV((-500,-470),50,20,1584,1576),CV((-640,-620),50,40,1578,1570)]
    run('foster','foster-falls','Foster Falls','Foster Falls near Sequatchie, Tennessee',p,R,
     {'1':(0,0,'ABC'),'2':(-270,-372,'ABC'),'3':(-484,-331,'AB'),'B1':(-510,-260,'B'),'A1':(-1486,-1127,'A'),'A2':(-1038,365,'A')},
     [('1','ABC','Foster Falls trailhead','Parking and restrooms just off US 41. The long Fiery Gizzard Trail starts here too.'),
      ('2','ABC','Foster Falls overlook','A short, easy walk to a platform that looks straight across the gorge at the 60-foot falls.'),
      ('3','AB','Swinging bridge','A wire bridge over Little Gizzard Creek. It bounces and sways when you walk on it.'),
      ('B1','B','Bottom of the falls','The falls drop into a big, deep pool. Mountain laurel and hemlocks grow on the cliffs all around.'),
      ('A1','A','Climbers Loop','The trail runs along the bottom of a sandstone cliff line that goes on for almost two miles. Rock climbers use these walls, so look up.'),
      ('A2','A','Bridge above the falls','Back on top, the Fiery Gizzard Trail crosses Little Gizzard Creek on a bridge just upstream of the falls.')],
     [dict(id='A',name='Foster Falls Climbers Loop',short='Climbers Loop',official=1.8,unit='loop',route='Loop',time='1–1.5 hr',level='Moderate',every=70,desc='Down to the bottom of the falls and over the swinging bridge, then along the foot of the cliffs, up to the rim and back on the Fiery Gizzard Trail.'),
      dict(id='B',name='Foster Falls Base Trail',short='Base Trail',official=0.6,unit='round trip',route='Out and back',time='30 min',level='Moderate',every=40,desc='From the overlook down stone steps to the swinging bridge and the pool at the bottom of the falls. Back the same way.'),
      dict(id='C',name='Foster Falls Overlook Trail',short='Overlook',official=0.2,unit='round trip',route='Out and back',time='10–15 min',level='Easy',every=30,desc='The easiest way to see the falls: a short walk from the parking area to the overlook. Back the same way. AllTrails lists 0.4 mi.')],
     G,20,1.5,99999,'mixed',[dict(id='lg',**p.creek(['1044365844','337119442'],G,minor=False,every=50))],CL,CVS,
     cone(c,(-595,-106),180,140,90)+[(-484,-331,60),(-510,-260,60),(-270,-372,60)]+along(R,'A',70,40),
     [sp('laurel','Mountain laurel','Kalmia latifolia','#F4C6D4','cup',[5,6],'Pink-and-white cup flowers on the cliffs and along the trail in late spring.',600),
      sp('magnolia','Bigleaf magnolia','Magnolia macrophylla','#FBF8EE','cup',[5,6],'It has the biggest simple leaves of any tree in North America, and huge white flowers.',600),
      sp('firepink','Fire pink','Silene virginica','#D7263D','star',[4,5],'Five bright red, notched petals on rocky slopes in spring.',500),
      sp('birdsfoot','Bird’s-foot violet','Viola pedata','#9A86C9','star',[4],'A violet with leaves split like a bird’s foot, in sunny rocky spots.',500),
      sp('honeysuckle','Coral honeysuckle','Lonicera sempervirens','#D9483B','tube',[4,5,6],'Red trumpet flowers on a vine. Hummingbirds love them.',500),
      sp('cardinalfl','Cardinal flower','Lobelia cardinalis','#C8102E','tube',[8,9],'Bright red spikes along the creek in late summer.',300)],
     [('squirrel','A',0.85,1,90,'at'),('chipmunk','C',0.5,-1,60,'at'),('marmot','A',0.95,-1,160,'at'),('squirrel','A',0.5,1,120,'at')],
     ['squirrel','chipmunk','marmot','vulture','cardinal'],
     {'squirrel':('Eastern gray squirrel','Gray with a bushy tail, busy in the oaks and hickories.'),'chipmunk':('Eastern chipmunk','Striped, fast, and always carrying something.'),'marmot':('Groundhog','A big, chunky rodent that digs burrows near open spots. It whistles when it’s scared.'),'vulture':('Black vulture','They circle over the gorge on warm air. Black, with white patches near the wingtips.'),'cardinal':('Northern cardinal','Bright red males, brown females, and both have a crest.')},
     dict(h2='A 60-foot waterfall and a swinging bridge',p='Foster Falls is near Sequatchie, Tennessee, on the edge of the Cumberland Plateau. Little Gizzard Creek drops 60 feet off a sandstone cliff into a deep pool, and a wire bridge crosses the creek below it. Click anything on the trail for a quick note.',numbers='Plain numbers mark spots that trails share; lettered stops belong to one trail.',wild_h='Wildlife in the gorge',note='Foster Falls is a Tennessee state park area. The pool is deep and the rocks around it are slippery, so take care at the bottom.'+NOTE),
     {'A':[('Foster Falls · Outdoor Chattanooga','https://outdoorchattanooga.com/foster-falls/'),('Foster Falls Climbers Loop · AllTrails',AT+'tennessee/climbers-loop-trail')],'B':[('Foster Falls · Outdoor Chattanooga','https://outdoorchattanooga.com/foster-falls/'),('Foster Falls Base Trail · AllTrails',AT+'tennessee/foster-falls-base-trail')],'C':[('Foster Falls · Outdoor Chattanooga','https://outdoorchattanooga.com/foster-falls/'),('Foster Falls Overlook Trail · AllTrails',AT+'tennessee/foster-falls-overlook-trail')]},{'all':0.63,'A':0.4,'B':0.63,'C':0.63},
     'Foster Falls near Sequatchie, Tennessee: the 60-foot waterfall, its swinging bridge and the Climbers Loop as an interactive 3D map with stops, wildlife and wildflowers.')
    ground('foster-falls'); tune('foster-falls',{'A':3.4,'B':6.0,'C':6.0},[[-530,-215,170],[-484,-331,60],[-510,-260,60]])

if WH=='rainbow':
    p=Park('rainbow',37.61317,-119.07572)
    R={'A':route_xy(p,(0,0),(-800,-1500),(-1453,-3012),(-2563,-4197),(-1453,-3012),(-800,-1500),(0,0)),
       'B':route_xy(p,(0,0),(-800,-1500),(-1453,-3012),(-2563,-4197),(-2697,-4285),(-3952,-6646),(-2697,-4285),(-2563,-4197),(-1453,-3012),(-800,-1500),(0,0))}
    for q in R: Park.smooth_E(R[q],7); p.describe(R[q],q)
    G=(-5600,1500,-8900,2400); c=(-2495,-4092); RK=['#55575A','#626468','#4A4C4F','#6C6C6A']
    CL=KIT2+"""
  // Rainbow Falls (photos): a wide, heavy white curtain plunging off a dark gray volcanic cliff into a round green pool, boulders along the banks, pines on the rim
"""+LF(c,300,97,66,dict(e0=7590,e1=7290,nc=25,jit=0.08,taper=0.35,tj=0.4,mf=0.15,L=[[0,1,1.0,RK,80],[0,0.3,1.06,RK,50,13]],st=[[0,150,190,120,0]],pool=0.62,pf=0.16,pc='#5FA38F',blocks=18,bs=1.0,bc=RK,moss='#7A8A4A',seed=7,mist=0.4))+"""
  // Lower Rainbow Falls: a short, wide drop into a pool about half a mile downstream
"""+LF((-3940,-6530),60,131,62,dict(e0=7248,e1=7212,nc=13,jit=0.1,taper=0.0,tj=0.5,mf=0.15,L=[[0,1,1.0,RK,36]],st=[[0,40,52,20,0]],pool=0.6,pf=0.15,pc='#5FA38F',blocks=8,bs=0.7,bc=RK,moss='#7A8A4A',seed=3))+"""
"""
    CVS=[CV(c,310,97,7590,7290),CV((-2640,-4095),90,90,7292,7284),CV((-2860,-4130),80,80,7286,7278),CV((-3940,-6530),66,131,7248,7212)]
    run('rainbow','rainbow-falls','Rainbow Falls','Rainbow Falls in Devils Postpile National Monument, near Mammoth Lakes, California',p,R,
     {'A1':(0,0,'AB'),'1':(-800,-1500,'AB'),'2':(-2563,-4197,'AB'),'B1':(-3952,-6646,'B')},
     [('A1','AB','Reds Meadow','The trail starts near Reds Meadow Resort. In summer most day visitors ride the shuttle bus down from Mammoth Mountain, and in winter the road is closed.'),
      ('1','AB','Burned forest','In 1992 a lightning fire burned most of Devils Postpile National Monument. Young trees and wildflowers have grown up between the old snags.'),
      ('2','AB','Rainbow Falls overlook','The Middle Fork of the San Joaquin River drops 101 feet over a cliff of volcanic rock. Around midday on sunny summer days, the mist fills with rainbows.'),
      ('B1','B','Lower Rainbow Falls','About half a mile farther downstream, the river makes a smaller, wider drop into a pool.')],
     [dict(id='A',name='Reds Meadow to Rainbow Falls',short='Rainbow Falls',official=2.1,unit='round trip',route='Out and back',time='1–1.5 hr',level='Easy',every=90,desc='A gentle walk downhill through the burned forest to the overlook above Rainbow Falls. Back the same way, which is all uphill.'),
      dict(id='B',name='Reds Meadow to Lower Rainbow Falls',short='Lower Falls',official=3.8,unit='round trip',route='Out and back',time='1.5–2 hr',level='Moderate',every=100,desc='Past the Rainbow Falls overlook and on down the river to the lower falls. Back the same way.')],
     G,48,1.5,99999,'conifer',[dict(id='sj',**p.creek(['77280336','76603708','77143239','77255592'],G,minor=False,every=80))],CL,CVS,
     cone(c,(-2200,-4130),420,380,220)+[(-2563,-4197,120),(-3940,-6530,170),(-3952,-6646,90)]+along(R,'B',110,60),
     [sp('pride','Mountain pride','Penstemon newberryi','#D5487F','tube',[6,7,8],'Bright pink-red flowers that spill over the rocks.',700),
      sp('gilia','Scarlet gilia','Ipomopsis aggregata','#D8352F','tube',[6,7,8],'Red trumpets on skinny stems. Hummingbirds love them.',800),
      sp('fireweed','Fireweed','Chamaenerion angustifolium','#D9479A','star',[7,8],'Tall pink spikes. It was one of the first plants to come back after the 1992 fire.',800),
      sp('monkeyflower','Blushing monkeyflower','Erythranthe erubescens','#E58BB0','tube',[7,8],'Pink flowers along wet seeps and the edges of streams.',400),
      sp('columbine','Western columbine','Aquilegia formosa','#D9452E','tube',[6,7],'Red and yellow lanterns that hang down, in damp shady spots.',500),
      sp('mariposa','Leichtlin’s mariposa lily','Calochortus leichtlinii','#F7F4EE','cup',[7,8],'Three white petals with a yellow center and a dark spot, in dry open ground.',800)],
     [('chipmunk','A',0.3,1,110,'at'),('deer','B',0.2,-1,380,'path'),('squirrel','A',0.12,-1,160,'at'),('bear','A',0.22,1,700,'at'),('chipmunk','B',0.25,-1,90,'at')],
     ['chipmunk','deer','squirrel','bear','steller'],
     {'chipmunk':('Golden-mantled ground squirrel','The animal people photograph most around here. It looks like a big chipmunk with no stripes on its face. Please don’t feed it.'),'deer':('Mule deer','Big ears and a black-tipped tail. They graze in the meadows early and late.'),'squirrel':('Douglas squirrel','A small, loud squirrel that scolds you from the pines.'),'bear':('Black bear','They live in the valley. Never leave food in your pack or car where they can smell it.'),'steller':('Steller’s jay','A dark blue jay with a black crest. Loud, and very interested in your snacks.')},
     dict(h2='A 101-foot waterfall that makes rainbows',p='Rainbow Falls is in Devils Postpile National Monument, near Mammoth Lakes, California. The Middle Fork of the San Joaquin River pours over a cliff of volcanic rock, and on sunny summer days the mist is full of rainbows. Click anything on the trail for a quick note.',numbers='Plain numbers mark spots both trails share; lettered stops belong to one trail. Stop 3 is the falls overlook.',wild_h='Wildlife around Reds Meadow',note='Devils Postpile National Monument is run by the National Park Service. The road into the valley is usually open only from about mid-June through October, and in summer day visitors ride the shuttle bus. Day hikes don’t need a permit.'+NOTE),
     {'A':[('Rainbow Falls · National Park Service','https://www.nps.gov/places/deporainbowfalls.htm'),('Rainbow Falls Trailhead · USDA Forest Service','https://www.fs.usda.gov/r05/inyo/recreation/rainbow-falls-trailhead'),('Reds Meadow to Rainbow Falls Overlook · AllTrails',AT+'california/reds-meadow-to-rainbow-falls-overlook')],'B':[('Rainbow Falls · National Park Service','https://www.nps.gov/places/deporainbowfalls.htm'),('Reds Meadow Resort to Lower Falls · AllTrails',AT+'california/red-meadow-resort-to-lower-falls')]},{'all':-1.69,'A':-1.69,'B':-1.9},
     'Rainbow Falls near Mammoth Lakes, California: the Devils Postpile trail to the 101-foot waterfall and Lower Rainbow Falls as an interactive 3D map with stops, wildlife and wildflowers.')
    ground('rainbow-falls'); tune('rainbow-falls',{'A':3.4,'B':2.6},[[-2495,-4092,320],[-2563,-4197,120],[-3940,-6530,200]])
