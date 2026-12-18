import sys,json,math
_P='/home/user/claude/parks/'
_q=open(_P+'gtb_f18.py').read().split("if WH=='tumalo':")[0].replace("'ph18.json'","'ph18pm.json'")
exec(_q)
SPK.update({'kilgore':{'Kilgore Falls':['5','14']},'ozone':{},
 'mccloud':{'Lower Falls':['2','10'],'Upper Falls overlook':['25','30'],'Below Middle Falls':['1','3','22']},
 'feather':{'Feather Falls Trailhead':['1'],'Feather Falls overlook':['6','0','10']},
 'hawk':{'Hawk Falls Trailhead':['23'],'Bridge over Hawk Run':['2'],'Hawk Falls':['5','10','29']}})
DECK="""
  {const deck=(x,n,ry,w)=>{const q=G(x,n),g=new THREE.Group();g.position.copy(q);g.rotation.y=ry;world.add(g);part(g,box,"#8A6A4A",0,0.4,0,w,0.14,1.4,1.04);[-0.45,-0.15,0.15,0.45].forEach(k=>part(g,box,"#6E5236",k*w,0.8,-0.65,0.08,0.75,0.08,0));part(g,box,"#6E5236",0,1.15,-0.65,w,0.08,0.08,0);};%s}
"""
EAST=dict(squirrel=('Eastern gray squirrel','Gray, with a bushy tail, busy in the oaks and tulip trees.'),chipmunk=('Eastern chipmunk','Striped, fast, and usually carrying something in its cheeks.'))

if WH=='kilgore':
    p=Park('kilgore',39.68995,-76.42291)
    R={'A':route_xy(p,(0,0),(-1087,1012),(0,0))}
    for q in R: Park.smooth_E(R[q],5); p.describe(R[q],q)
    G=(-1750,450,-350,1650); c=(-1140,1045); RK=['#6E6B63','#7C786E','#5F5C55','#8A857A']
    CL=KIT2+"""
  // Kilgore Falls (photos): one white sheet dropping straight off a dark gray ledge of schist into a wide, clear pool, with big blocky rocks and a rock wall on the left
"""+LF(c,46,355,60,dict(e0=441,e1=409,nc=17,jit=0.12,taper=0.1,tj=0.6,mf=0.6,L=[[0,1,1.0,RK,34],[0.15,1,1.08,RK,22,11]],st=[[0,16,22,14,0]],pool=0.8,pf=0.12,pc='#8FC0B8',blocks=14,bs=0.7,bc=RK,moss='#5F7F3C',seed=5))
    CVS=[CV(c,50,355,441,409),CV((-1115,975),34,355,411,404),CV((-1110,930),30,0,406,399)]
    run('kilgore','kilgore-falls','Kilgore Falls','Kilgore Falls in Rocks State Park, near Pylesville, Maryland',p,R,
     {'A1':(0,0,'A'),'A2':(-458,68,'A'),'A3':(-1087,1012,'A')},
     [('A1','A','Falling Branch parking','A small lot at 1026 Falling Branch Road with room for about 28 cars. On weekends and holidays from Memorial Day weekend through Labor Day you need a parking reservation.'),
      ('A2','A','Footbridge','The trail crosses a little side stream on a footbridge, then follows Falling Branch upstream through the woods.'),
      ('A3','A','Kilgore Falls','Falling Branch drops 17 feet over a ledge of hard schist into a pool. Maryland DNR calls it the state’s second-highest vertical drop waterfall.')],
     [dict(id='A',name='Falling Branch Trail to Kilgore Falls',short='Kilgore Falls',official=0.8,unit='round trip',route='Out and back',time='20–30 min',level='Easy',every=40,desc='From the Falling Branch parking lot over a footbridge and along the creek to the pool below Kilgore Falls. Back the same way.')],
     G,14,1.5,99999,'mixed',[dict(id='fb',**p.creek(['775243931'],G,minor=False,every=50)),dict(id='sc',**p.creek(['1325487656'],G,minor=True,every=60))],CL,CVS,
     cone(c,(-1087,1012),110,80,50)+[(-1087,1012,50),(-458,68,40)]+along(R,'A',50,30),
     [sp('skunkcabbage','Eastern skunk cabbage','Symplocarpus foetidus','#6B2A3A','cup',[2,3],'People record it here more than any other plant. The dark, spotted hood comes up in late winter and makes its own warmth.',350),
      sp('mayapple','Mayapple','Podophyllum peltatum','#FBF8EE','cup',[4,5],'Big umbrella leaves cover the forest floor in spring, with one white flower hiding underneath.',500),
      sp('mtlaurel','Mountain laurel','Kalmia latifolia','#F4C6D4','cup',[5,6],'Pink-and-white cup flowers on an evergreen shrub in late spring. The leaves are poisonous.',500),
      sp('jewelweed','Common jewelweed','Impatiens capensis','#F08A2A','tube',[7,8,9],'Orange flowers in wet spots by the creek. Touch a ripe seed pod and it pops open.',300),
      sp('rplantain','Downy rattlesnake plantain','Goodyera pubescens','#F7F4E8','spike',[7,8],'A small orchid with white-netted evergreen leaves. A spike of tiny white flowers comes up in summer.',500),
      sp('partridgeberry','Partridgeberry','Mitchella repens','#FBFAF4','star',[6],'A tiny creeping vine with round leaves. Each red berry comes from two flowers joined together.',500,[9,10])],
     [('deer','A',0.3,1,200,'path'),('chipmunk','A',0.6,-1,60,'at'),('squirrel','A',0.15,1,90,'at'),('raccoon','A',0.8,1,110,'at'),('turtle','A',0.97,-1,70,'at')],
     ['raccoon','deer','chipmunk','squirrel','turtle','cardinal'],
     dict(raccoon=('Raccoon','The mammal people record most here, often by its tracks in the mud by the creek. Mostly out at night.'),deer=('White-tailed deer','Look for the white tail flashing as they run off. Early morning is best.'),turtle=('Eastern painted turtle','It suns itself on logs and rocks. Look for red and yellow lines on its head and neck.'),cardinal=('Northern cardinal','Bright red males, brown females, and both have a crest.'),**EAST),
     dict(h2='A 17-foot waterfall in a rocky gorge',p='Kilgore Falls is in the Falling Branch area of Rocks State Park, near Pylesville in northern Harford County, Maryland. A short trail follows Falling Branch through the woods to a pool where the creek drops over a ledge of hard schist. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A3 is the falls.',wild_h='Wildlife along Falling Branch',note='The Falling Branch area is part of Rocks State Park (Maryland DNR) and is open sunrise to sunset. Pets must be on a leash. The lot is small, and on summer weekends and holidays you need a parking reservation.'+NOTE),
     {'A':[('Falling Branch / Kilgore Falls · Maryland DNR','https://dnr.maryland.gov/publiclands/pages/central/rocks/falling-branch.aspx'),('Falling Branch Trail to Kilgore Falls · AllTrails',AT+'maryland/falling-branch-trail-to-kilgore-falls')]},{'all':0.09,'A':0.09},
     'Kilgore Falls near Pylesville, Maryland: the short Rocks State Park trail to a 17-foot waterfall as an interactive 3D map with stops, wildlife and wildflowers.')
    ground('kilgore-falls'); tune('kilgore-falls',{'A':5.0},[[-1140,1045,90],[-1087,1012,40]])

if WH=='ozone':
    p=Park('ozone',35.8815261,-84.8101043)
    R={'A':route_xy(p,(-41,-24),(-66,-278),(-41,-24)),'B':route_xy(p,(-41,-24),(-146,-397),(-41,-24))}
    for q in R: Park.smooth_E(R[q],3); p.describe(R[q],q)
    G=(-950,600,-1100,450); c=(-10,-455); SS=['#8C8273','#9E9483','#7A7064','#A89C88']; DK=['#5E5850','#6A635A','#544F48']
    CL=KIT2+"""
  // Ozone Falls (photos and TDEC): one white column plunging 110 ft off a flat sandstone cap rock into a deep, rock-strewn pool inside a half-dome bowl of darker, undercut rock
"""+LF(c,112,42,72,dict(e0=1606,e1=1496,nc=25,jit=0.08,taper=0.15,tj=0.3,mf=0.35,L=[[0,0.2,1.1,SS,36],[0.18,1,0.93,DK,40],[0.5,1,1.0,SS,26,13]],st=[[0,12,22,36,0]],pool=0.6,pf=0.14,pc='#7FB0A8',blocks=18,bs=0.9,bc=SS,moss='#5F7F3C',seed=6,mist=0.3))
    CVS=[CV(c,118,42,1606,1496),CV((-110,-530),50,60,1500,1490),CV((-230,-600),50,60,1492,1484)]
    run('ozone','ozone-falls','Ozone Falls','Ozone Falls State Natural Area in Ozone, Tennessee',p,R,
     {'1':(-41,-24,'AB'),'A1':(-66,-278,'A'),'B1':(-146,-397,'B')},
     [('1','AB','Ozone Falls parking','A small parking area right beside US 70. Ozone Falls is one of the most visited state natural areas in Tennessee because it’s so close to I-40.'),
      ('A1','A','Top of the falls','A short path to the rim, where Fall Creek slides over the edge. The rock up here is slippery, so stay well back from the drop.'),
      ('B1','B','Bottom of the gorge','The trail drops steeply over rocks to the pool. Ozone Falls plunges 110 feet over a sandstone cap rock, and Fall Creek disappears underground below the pool, then comes back out a little way downstream.')],
     [dict(id='A',name='Ozone Falls Trail (top)',short='Top of the falls',official=0.1,unit='round trip',route='Out and back',time='5–10 min',level='Easy',every=20,desc='A few steps from the parking area to the rim above the falls. Back the same way.'),
      dict(id='B',name='Ozone Falls Trail (base)',short='Bottom of the falls',official=0.3,unit='round trip',route='Out and back',time='20–30 min',level='Moderate',every=25,desc='Steeply down rocks and roots into the gorge to the pool at the bottom of the falls. Back the same way.')],
     G,12,1.3,99999,'mixed',[dict(id='fc',**p.creek(['1228860896','1228860897','1391863869'],G,minor=False,every=40))],CL,CVS,
     cone(c,(-66,-278),150,110,60)+[(-146,-397,40),(-66,-278,30)]+along(R,'B',30,24),
     [sp('strillium','Southern red trillium','Trillium sulcatum','#8E2A3A','star',[4],'Three dark red petals held up above three big leaves in early spring.',500),
      sp('ladyslipper','Pink lady’s slipper','Cypripedium acaule','#E58FB0','cup',[4,5],'An orchid with a puffy pink pouch. It takes years to bloom, so please don’t pick it.',500),
      sp('mtlaurel','Mountain laurel','Kalmia latifolia','#F4C6D4','cup',[5,6],'Pink-and-white cup flowers on the rim in late spring. The leaves are poisonous.',500),
      sp('rhododendron','Great rhododendron','Rhododendron maximum','#F7E6EC','dome',[6,7],'Big evergreen bushes down in the gorge, with balls of pale pink flowers in early summer.',300),
      sp('rcolumbine','Red columbine','Aquilegia canadensis','#D9452E','tube',[4,5],'Red and yellow lanterns that hang from rocky ledges. Hummingbirds feed on them.',400),
      sp('lsviolet','Long-spurred violet','Viola rostrata','#B9A6E0','star',[4,5],'A pale purple violet with a long spur sticking out the back.',400)],
     [('turkey','A',0.5,1,140,'at'),('deer','B',0.4,-1,180,'path'),('bear','B',0.6,1,240,'at'),('turtle','B',0.85,-1,60,'at')],
     ['deer','bear','turkey','woodpecker','turtle'],
     dict(deer=('White-tailed deer','The mammal people record most around Ozone. Look for the white tail.'),bear=('American black bear','Black bears live on the Cumberland Plateau. Keep food packed away and give them lots of room.'),turkey=('Wild turkey','Big brown birds that walk through the woods in groups. In spring the males gobble and fan their tails.'),woodpecker=('Red-headed woodpecker','A bright red head, white belly and big white wing patches. Easy to spot when it flies.'),turtle=('Eastern box turtle','A slow land turtle with a high, patterned shell. If you see one on the trail, leave it where it is.')),
     dict(h2='A 110-foot plunge on the Cumberland Plateau',p='Ozone Falls is in a small state natural area in Ozone, Tennessee, right off US 70 between Crossville and Rockwood. Fall Creek drops 110 feet over a sandstone cap rock into a deep pool in a bowl of rock. In the 1800s there were grist and sawmills above the falls; the last one washed over the edge in a flood in 1900. Click anything on the trail for a quick note.',numbers='Plain numbers mark the spot both trails share; lettered stops belong to one trail.',wild_h='Wildlife around Ozone Falls',note='Ozone Falls State Natural Area is part of Cumberland Trail State Park. Rappelling is not allowed. The rocks in the gorge are steep and slippery, especially when wet.'+NOTE),
     {'A':[('Ozone Falls State Natural Area · Tennessee Dept. of Environment and Conservation','https://www.tn.gov/environment/program-areas/na-natural-areas/natural-areas-east-region/east-region-/na-na-ozone-falls.html'),('Ozone Falls Trail · AllTrails',AT+'tennessee/ozone-falls-trail')],'B':[('Ozone Falls State Natural Area · Tennessee Dept. of Environment and Conservation','https://www.tn.gov/environment/program-areas/na-natural-areas/natural-areas-east-region/east-region-/na-na-ozone-falls.html'),('Ozone Falls Trail · AllTrails',AT+'tennessee/ozone-falls-state-natural-area')]},{'all':-0.73,'A':-0.73,'B':-0.73},
     'Ozone Falls in Ozone, Tennessee: the short trails to the top and the bottom of a 110-foot waterfall as an interactive 3D map with stops, wildlife and wildflowers.')
    ground('ozone-falls'); tune('ozone-falls',{'A':7.0,'B':6.0},[[-10,-455,160],[-66,-278,40],[-146,-397,40]])

if WH=='mccloud':
    p=Park('mccloud',41.24424,-122.00848)
    R={'A':route_xy(p,(-4520,-1378),(-4569,-1118),(-4520,-1378)),'B':route_xy(p,(-208,-1928),(-49,-1412),(-208,-1928)),'C':route_xy(p,(0,0),(-337,-258),(0,0))}
    for q in R: Park.smooth_E(R[q],5); p.describe(R[q],q)
    G=(-5000,600,-2300,450); BA=['#4A4744','#57524D','#3F3C3A','#625B54']; MO='#6F8F48'
    CL=KIT2+"""
  // Lower Falls (photos): the river pours through a notch in dark basalt and drops about 15 ft into a deep, round green pool ringed by cliffs
"""+LF((-4520,-1030),120,338,58,dict(e0=3262,e1=3200,nc=17,jit=0.1,taper=0.1,tj=0.5,mf=0.3,L=[[0,1,1.0,BA,60],[0.3,1,1.08,BA,40,9]],st=[[0,50,64,30,0]],pool=0.7,pf=0.12,pc='#5FA38F',blocks=6,bs=1.2,bc=BA,moss=MO,seed=5))+"""
  // Middle Falls (photos): a wide white curtain, over 50 ft high and 100 ft across, off a straight wall of dark columnar basalt into a big pool
"""+LF((-180,-330),210,128,50,dict(e0=3450,e1=3328,nc=27,jit=0.06,taper=0.05,tj=0.3,mf=0.3,L=[[0,1,1.0,BA,70],[0.2,1,1.06,BA,44,13]],st=[[-14,140,160,44,0],[16,100,120,44,0]],pool=0.75,pf=0.14,pc='#5FA38F',blocks=6,bs=1.4,bc=BA,moss=MO,seed=7,mist=0.35))+"""
  // Upper Falls (photos): the river shoots out of a narrow slot in a basalt canyon and drops into a pool
"""+LF((-120,-1360),130,221,48,dict(e0=3530,e1=3440,nc=17,jit=0.1,taper=0.1,tj=0.5,mf=0.3,L=[[0,1,1.0,BA,60],[0.25,1,1.1,BA,40,9]],st=[[0,34,56,40,0]],pool=0.65,pf=0.12,pc='#5FA38F',blocks=5,bs=1.2,bc=BA,moss=MO,seed=3))+DECK%'deck(0,0,2.2,1.8);deck(-49,-1412,-2.4,1.6);'
    CVS=[CV((-4520,-1030),126,338,3262,3200),CV((-180,-330),218,128,3450,3328),CV((-120,-1360),136,221,3530,3440),CV((-380,-260),90,110,3330,3324)]
    run('mccloud','mccloud-falls','McCloud Falls','McCloud River Falls near McCloud, California',p,R,
     {'A1':(-4520,-1378,'A'),'A2':(-4569,-1118,'A'),'B1':(-208,-1928,'B'),'B2':(-49,-1412,'B'),'C1':(0,0,'C'),'C2':(-337,-258,'C')},
     [('A1','A','Lower Falls Day Use Area','Nine picnic sites, a vault toilet and drinking water, about half a mile below Fowlers Campground.'),
      ('A2','A','Lower Falls','The McCloud River pours through a notch in dark lava rock into a deep, round pool. The McCloud River Trail to the other falls starts at the staircase by the overlook.'),
      ('B1','B','Upper Falls parking','The paved McCloud River Loop road goes to the Upper and Middle Falls parking lots, so you can also drive between the falls.'),
      ('B2','B','Upper Falls overlook','From the rim you look down into a narrow canyon, where the river shoots out of a slot and falls into a pool.'),
      ('C1','C','Middle Falls overlook','A viewpoint on the cliff right by the parking lot looks across at the widest of the three falls.'),
      ('C2','C','Below Middle Falls','A short switchback and staircase trail drops to the river. The Forest Service says Middle Falls is over 50 feet high and 100 feet across.')],
     [dict(id='A',name='McCloud Lower Falls',short='Lower Falls',official=0.1,unit='round trip',route='Out and back',time='10–15 min',level='Easy',every=30,desc='A short walk from the day-use area down a few steps to the overlook above the pool. Back the same way. Distance measured on the map; AllTrails lists 0.2 mi.'),
      dict(id='B',name='McCloud Upper Falls',short='Upper Falls',official=0.2,unit='round trip',route='Out and back',time='10–15 min',level='Easy',every=30,desc='From the parking lot along the canyon rim to the overlook. Back the same way. Distance measured on the map; AllTrails lists 0.3 mi.'),
      dict(id='C',name='McCloud Middle Falls',short='Middle Falls',official=0.8,unit='round trip',route='Out and back',time='30 min',level='Easy',every=40,desc='From the overlook by the parking lot down the switchbacks and stairs to the river below the falls. Back the same way.')],
     G,26,1.5,99999,'conifer',[dict(id='mr',**p.creek(['90375046'],G,minor=False,every=60))],CL,CVS,
     [(-4520,-1030,200),(-180,-330,300),(-120,-1360,200),(0,0,40),(-49,-1412,40)]+along(R,'A',40,30)+along(R,'B',40,30)+along(R,'C',40,30),
     [sp('umbrella','Umbrella plant','Darmera peltata','#E7A1C4','dome',[4,5],'People record it here more than any other plant. Pink flower balls come up on bare stalks among the river rocks before the giant round leaves open.',250),
      sp('dogwood','Pacific dogwood','Cornus nuttallii','#FBFAF2','cup',[5,6],'A small tree under the pines with big white “petals” that are really leaves around a tiny button of flowers.',600),
      sp('wcolumbine','Western columbine','Aquilegia formosa','#D9452E','tube',[5,6,7],'Red and yellow lanterns that hang down. Hummingbirds feed on them.',400),
      sp('warriorsplume','Warrior’s plume','Pedicularis densiflora','#C8202E','spike',[3,4,5],'Dark red, fuzzy spikes on the dry forest floor in spring.',600),
      sp('pineviolet','Pine violet','Viola lobata','#F2CF2A','star',[4,5,6],'A yellow violet with deeply cut leaves, under the pines.',600),
      sp('iris','Longtube iris','Iris tenuissima','#F3EBCF','star',[5,6],'A pale cream iris with fine purple veins and long, thin petals.',600)],
     [('chipmunk','C',0.3,1,60,'at'),('deer','B',0.5,-1,200,'path'),('squirrel','A',0.4,1,80,'at'),('heron','A',0.95,1,50,'at'),('chipmunk','B',0.6,1,60,'at')],
     ['chipmunk','deer','squirrel','heron','swift','osprey'],
     dict(chipmunk=('Golden-mantled ground squirrel','The mammal people record most here. It looks like a big chipmunk with no stripes on its face. Please don’t feed it.'),deer=('Mule deer','Big ears and a black-tipped tail. Early morning and evening are best.'),squirrel=('Douglas squirrel','A small, loud squirrel that chatters at you from the pines.'),heron=('Great blue heron','A tall gray bird that stands perfectly still in the shallows, waiting for fish.'),swift=('American dipper','The bird people record most along this river: a gray songbird that walks underwater to find food and bobs up and down on the rocks.'),osprey=('Osprey','A fish-eating hawk with a white belly. It dives feet-first into the river.')),
     dict(h2='Three waterfalls on the McCloud River',p='The McCloud River Falls are in the Shasta-Trinity National Forest, about five miles east of McCloud, California, on the south side of Mount Shasta. Within a couple of miles the river drops over three ledges of dark lava rock: Lower, Middle and Upper Falls. The Forest Service says they range from 15 to 50 feet high. Click anything on the trail for a quick note.',numbers='Lettered stops belong to one trail each: A2 is Lower Falls, B2 Upper Falls and C2 the bottom of Middle Falls.',wild_h='Wildlife along the McCloud River',note='The falls are in the Shasta-Trinity National Forest. The McCloud River Trail also links all three falls, about three miles round trip from Fowlers Campground. Dispersed camping is not allowed along the falls.'+NOTE),
     {'A':[('Lower Falls Picnic Area · USDA Forest Service','https://fs.usda.gov/r05/shasta-trinity/recreation/lower-falls-picnic-area'),('McCloud Lower Falls · AllTrails',AT+'california/mccloud-lower-falls-short-hike')],'B':[('Upper McCloud River Loop · USDA Forest Service','https://www.fs.usda.gov/r05/shasta-trinity/recreation/upper-mccloud-river-loop'),('McCloud Upper Falls · AllTrails',AT+'california/mccloud-upper-falls-short-hike')],'C':[('McCloud River Trail · USDA Forest Service (PDF)','https://www.fs.usda.gov/media/134654'),('McCloud Middle Falls · AllTrails',AT+'california/mccloud-middle-falls-short-hike')]},{'all':-2.23,'A':0.38,'B':2.43,'C':-2.23},
     'McCloud Falls near McCloud, California: short walks to the Lower, Middle and Upper Falls of the McCloud River as an interactive 3D map with stops, wildlife and wildflowers.')
    ground('mccloud-falls'); tune('mccloud-falls',{'A':6.0,'B':6.0,'C':5.0},[[-4520,-1030,200],[-180,-330,300],[-120,-1360,200]])

if WH=='feather':
    p=Park('feather',39.6143731,-121.266733)
    R={'A':route_xy(p,(0,0),(-2366,9978),(-1693,9538),(179,1588),(0,0))}
    for q in R: Park.smooth_E(R[q],9); p.describe(R[q],q)
    G=(-4700,1800,-900,11800); c=(-2155,10400); GR=['#8E8A80','#A19C90','#7A766D','#B0AA9C']
    sm=p.at_mile(R['A'],0.25)[0]
    CL=KIT2+"""
  // Feather Falls (photos): one long white column plunging about 410 ft off a gray granite cliff streaked with dark water stains, into a canyon full of trees
"""+LF(c,140,13,46,dict(e0=1900,e1=1500,nc=21,jit=0.08,taper=0.12,tj=0.4,mf=0.2,L=[[0,1,1.0,GR,50],[0.1,1,1.06,GR,30,11]],st=[[0,26,46,80,0]],pool=0.55,pf=0.16,pc='#6FA89E',blocks=16,bs=1.2,bc=GR,moss='#6F8048',seed=9,mist=0.45))+DECK%'deck(-2366,9978,0.6,2.2);'
    CVS=[CV(c,148,13,1900,1500),CV((-2300,10330),80,40,1505,1460)]
    FR=[w['id'] for w in p.W if w['n']=='Fall River']
    run('feather','feather-falls','Feather Falls','Feather Falls in the Plumas National Forest, near Oroville, California',p,R,
     {'A1':(0,0,'A'),'A2':(sm[0],sm[1],'A'),'A3':(-2366,9978,'A')},
     [('A1','A','Feather Falls Trailhead','At the end of a paved forest road off Lumpkin Road, northeast of Oroville. There’s a small campground next to the trailhead.'),
      ('A2','A','Where the loop splits','About a quarter mile in, the trail splits. One side is shorter and steeper, the other longer and more gradual, and both reach the falls.'),
      ('A3','A','Feather Falls overlook','A railed platform on a rock point looks across at the falls. The Fall River plunges about 410 feet here, one of the tallest waterfalls in California.')],
     [dict(id='A',name='Feather Falls Loop',short='Feather Falls',official=6.8,unit='loop',route='Loop',time='4–5 hr',level='Moderate',every=160,desc='A National Recreation Trail through pine and oak forest to a platform facing the falls, out on one side of the loop and back on the other. Distance measured on the map; AllTrails lists 8.7 mi for its version.')],
     G,52,1.3,99999,'conifer',[dict(id='fr',**p.creek(FR,G,minor=False,every=90)),dict(id='mf',**p.creek(['93180820'],G,minor=False,every=150))],CL,CVS,
     cone(c,(-2366,9978),420,220,120)+[(-2366,9978,80)]+along(R,'A',120,60),
     [sp('catchfly','Cardinal catchfly','Silene laciniata','#D7263D','star',[5,6,7],'Bright red flowers with fringed petals on dry, rocky slopes. People record it here more than any other plant.',900),
      sp('hlupine','Harlequin lupine','Lupinus stiversii','#C79BE0','spike',[4,5,6],'A small lupine with yellow, pink and purple all on the same flower.',900),
      sp('startulip','Yellow star-tulip','Calochortus monophyllus','#F2CF2A','cup',[4,5],'A small yellow cup lined with soft hairs inside, under the oaks and pines.',900),
      sp('bleedingheart','Pacific bleeding heart','Dicentra formosa','#E58FB0','tube',[3,4,5],'Pink, heart-shaped flowers hanging over lacy leaves in damp shade.',600),
      sp('monkeyflower','Largeflower bush monkeyflower','Diplacus grandiflorus','#F6C58A','tube',[4,5,6],'A shrubby monkeyflower with big pale orange flowers on rocky banks.',900),
      sp('shootingstar','Henderson’s shooting star','Primula hendersonii','#C64FA0','star',[2,3,4],'Pink-purple petals swept straight back, so each flower looks like it’s flying.',900)],
     [('deer','A',0.15,1,260,'path'),('squirrel','A',0.3,-1,100,'at'),('bear','A',0.6,1,500,'at'),('squirrel','A',0.75,1,120,'at'),('deer','A',0.85,-1,300,'at')],
     ['bear','deer','squirrel','peregrine'],
     dict(bear=('American black bear','The mammal people record most here. Keep food packed away and give bears lots of room.'),deer=('Mule deer','Big ears and a black-tipped tail. They’re out most at dawn and dusk.'),squirrel=('Douglas squirrel','A small, loud squirrel that chatters from the pines and firs.'),peregrine=('Peregrine falcon','The fastest bird in the world when it dives. Look for one around the canyon cliffs.')),
     dict(h2='A 410-foot waterfall above Lake Oroville',p='Feather Falls is in the Plumas National Forest, northeast of Oroville, California. The Fall River plunges about 410 feet over a granite cliff, close to where it meets the Middle Fork of the Feather River. Along the way the trail has views of Bald Rock Dome and Bald Rock Canyon. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A3 is the overlook.',wild_h='Wildlife on the way to the falls',note='The Feather Falls National Recreation Trail is the most popular trail on the Plumas National Forest’s Feather River Ranger District. Some older signs and pages say the falls are 640 feet tall; measured, they are about 410 feet.'+NOTE),
     {'A':[('Feather Falls Trail · National Recreation Trails','https://nrtapplication.org/trails/feather-falls-trail'),('Feather Falls Loop · AllTrails',AT+'california/feather-falls-loop-trail')]},{'all':-0.23,'A':-0.23},
     'Feather Falls near Oroville, California: the loop trail to a 410-foot waterfall in the Plumas National Forest as an interactive 3D map with stops, wildlife and wildflowers.')
    ground('feather-falls'); tune('feather-falls',{'A':2.2},[[-2155,10400,260],[-2366,9978,80]])

if WH=='hawk':
    p=Park('hawk',41.01057,-75.63431)
    R={'A':route_xy(p,(0,0),(165,-1726),(0,0)),'B':route_xy(p,(0,0),(165,-1726),(2310,-2162),(4495,-2818),(2658,-1603),(0,0))}
    for q in R: Park.smooth_E(R[q],5); p.describe(R[q],q)
    G=(-1000,5200,-3600,600); c=(125,-1700); SL=['#6E675C','#7D7568','#5E584F','#8A8274']
    bm=p.at_mile(R['B'],1.35)[0]
    CL=KIT2+"""
  // Hawk Falls (photos): Hawk Run slides 25 ft down a steep, tilted slab of brown-gray rock in a white fan, into a pool just above Mud Run; rhododendron all around
"""+LF(c,50,350,44,dict(e0=1386,e1=1350,nc=15,jit=0.1,taper=0.2,tj=0.5,mf=0.5,L=[[0,1,1.0,SL,30],[0.3,1,1.12,SL,22,9]],st=[[-4,10,26,30,10]],pool=0.6,pf=0.15,pc='#7FA9A0',blocks=12,bs=0.6,bc=SL,moss='#5F7F3C',seed=4))+"""
  // the Pennsylvania Turnpike Northeast Extension (I-476) high bridge over Mud Run, next to the falls: twin decks on tall concrete piers
  {const A=G(-72,-2341),B=G(-200,-1634),y=Math.max(A.y,B.y)+0.2;[-0.9,0.9].forEach(s=>{const d=new THREE.Vector3(B.x-A.x,0,B.z-A.z).normalize(),o=new THREE.Vector3(-d.z,0,d.x).multiplyScalar(s);const a=new THREE.Vector3(A.x,y,A.z).add(o),b=new THREE.Vector3(B.x,y,B.z).add(o);bar(a,b,1.3,"#BDB8AD",0.22);[[a,b]].forEach(()=>{});const ra=a.clone(),rb=b.clone();ra.y+=0.3;rb.y+=0.3;bar(ra,rb,0.1,"#9A958A",0.14);
   [0.14,0.28,0.42,0.56,0.7,0.84].forEach(f=>{const x=-72-128*f,n=-2341+707*f,g=G(x,n),h=y-g.y;if(h>0.3)part(world,box,"#A8A398",g.x+o.x,g.y+h/2-0.1,g.z+o.z,0.4,h,0.4,1.02);});});}
"""+DECK%'deck(136,-1120,0.2,1.2);'
    CVS=[CV(c,54,350,1386,1350),CV((140,-1780),40,320,1352,1346)]
    run('hawk','hickory-run-hawk-falls','Hawk Falls','Hawk Falls in Hickory Run State Park, near White Haven, Pennsylvania',p,R,
     {'1':(0,0,'AB'),'2':(136,-1120,'AB'),'3':(165,-1726,'AB'),'B1':(bm[0],bm[1],'B'),'B2':(2658,-1603,'B')},
     [('1','AB','Hawk Falls Trailhead','A parking area on PA 534, just east of the Turnpike’s Northeast Extension.'),
      ('2','AB','Bridge over Hawk Run','The trail crosses Hawk Run on a footbridge, then winds down the hill through a tunnel of rhododendron.'),
      ('3','AB','Hawk Falls','Hawk Run slides 25 feet down a tilted rock face into a pool, right where it meets Mud Run. Swimming is not allowed at Hawk Falls.'),
      ('B1','B','Along Mud Run','The trail follows Mud Run upstream. The Mud Run Natural Area is along here, and the creek is a delayed-harvest, artificial-lures-only trout stream.'),
      ('B2','B','Orchard Trail parking','A second small parking area on PA 534. From here the loop heads back west to where you started.')],
     [dict(id='A',name='Hawk Falls Trail',short='Hawk Falls',official=1.2,unit='round trip',route='Out and back',time='30–45 min',level='Easy',every=50,desc='Across Hawk Run and down through the rhododendron to the bottom of the falls. Back the same way.'),
      dict(id='B',name='Orchard Loop via Hawk Falls Trail',short='Orchard Loop',official=3.1,unit='loop',route='Loop',time='1.5–2 hr',level='Moderate',every=80,desc='Down to Hawk Falls, then upstream along Mud Run, around the Orchard Trail loop on the hill, and back to the start.')],
     G,28,1.5,99999,'mixed',[dict(id='mr',**p.creek(['61386967'],G,minor=False,every=60)),dict(id='hr',**p.creek(['56298307','1535702838','1436856623'],G,minor=True,every=50))],CL,CVS,
     cone(c,(165,-1726),90,80,50)+[(165,-1726,50),(136,-1120,40)]+[(-72-128*f,-2341+707*f,60) for f in (0.14,0.28,0.42,0.56,0.7,0.84)]+along(R,'A',50,30)+along(R,'B',70,36),
     [sp('rhododendron','Great rhododendron','Rhododendron maximum','#F7E6EC','dome',[6,7],'People record it here more than any other plant. It makes the tunnel the trail walks through, with balls of pale pink flowers in early summer.',400),
      sp('teaberry','Eastern teaberry','Gaultheria procumbens','#FBF6EE','cup',[7,8],'A low evergreen with shiny leaves that smell like wintergreen when you crush them. White bells in summer, red berries later.',500,[10,11]),
      sp('starflower','Northern starflower','Lysimachia borealis','#FBFBF6','star',[5,6],'One tiny white star of a flower above a ring of pointed leaves.',500),
      sp('ghostpipe','Ghost pipe','Monotropa uniflora','#F3F1EC','tube',[7,8],'A plant with no green at all. It gets its food from fungi in the soil, so it can grow in deep shade.',400),
      sp('ptrillium','Painted trillium','Trillium undulatum','#F7DCE6','star',[5],'Three white petals with a pink splash in the middle.',500)],
     [('deer','B',0.5,1,250,'path'),('chipmunk','A',0.3,-1,60,'at'),('bear','B',0.7,-1,380,'at'),('fox','B',0.35,1,200,'at'),('turkey','B',0.82,1,180,'at')],
     ['deer','chipmunk','bear','fox','turkey','eagle'],
     dict(deer=('White-tailed deer','The mammal people record most here. Look for the white tail.'),chipmunk=EAST['chipmunk'],bear=('American black bear','Black bears live in the Poconos. Keep food packed away and give them lots of room.'),fox=('Red fox','Orange with a white-tipped tail. Most active at dawn and dusk.'),turkey=('Wild turkey','Big brown birds that walk through the woods in groups. In spring the males gobble and fan their tails.'),eagle=('Bald eagle','Bald eagles hunt along the rivers and lakes of the Poconos. Look up.')),
     dict(h2='A 25-foot waterfall in the Poconos',p='Hawk Falls is in Hickory Run State Park, near White Haven in the western Pocono Mountains of Pennsylvania. Hawk Run slides down a tilted rock face into a pool just before it joins Mud Run, near the high bridge of the Turnpike’s Northeast Extension. Click anything on the trail for a quick note.',numbers='Plain numbers mark spots both trails share; lettered stops belong to the Orchard Loop.',wild_h='Wildlife in Hickory Run State Park',note='Hickory Run State Park is run by Pennsylvania DCNR. The Hawk Falls Trail is often icy in winter, and swimming is not allowed at the falls.'+NOTE),
     {'A':[('Hiking at Hickory Run State Park · Pennsylvania DCNR','https://www.dcnr.pa.gov/StateParks/FindAPark/HickoryRunStatePark/Pages/Hiking.aspx'),('Hawk Falls Trail · AllTrails',AT+'pennsylvania/hawk-falls-trail--2')],'B':[('Hiking at Hickory Run State Park · Pennsylvania DCNR','https://www.dcnr.pa.gov/StateParks/FindAPark/HickoryRunStatePark/Pages/Hiking.aspx'),('Orchard Loop via Hawk Falls Trail · AllTrails',AT+'pennsylvania/orchard-trail')]},{'all':0.17,'A':0.17,'B':0.17},
     'Hawk Falls near White Haven, Pennsylvania: the Hickory Run State Park trail to a 25-foot waterfall and the Orchard Loop as an interactive 3D map with stops, wildlife and wildflowers.')
    ground('hickory-run-hawk-falls'); tune('hickory-run-hawk-falls',{'A':5.0,'B':3.0},[[125,-1700,90],[165,-1726,40]])
