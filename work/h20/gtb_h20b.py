import sys,json,math
_P='/home/user/claude/parks/'
_q=open(_P+'gtb_f18pm.py').read().split("if WH=='kilgore':")[0]
exec(_q)
_G=json.load(open('/mnt/files/gtb/h20ph.json'))
for _k,_v in _G['sph'].items(): _J['sph'][_k]=_v
for _k,_v in _G['pm'].items(): _J['pm'][_k]=_v
SPK.update({'livingdesert':{}})
if WH=='livingdesert':
    p=Park('livingdesert',32.44202,-104.27757)
    S0=(14,10); OT=(645,-1613); OE=(3282,142)
    R={'A':route_xy(p,OT,(1416,-1979),(1094,-1338),(2102,-821),OE,(2102,-821),(1094,-1338),(1416,-1979),OT,avoid=('path',))}
    for q in R: Park.smooth_E(R[q],5); p.describe(R[q],q)
    hi=max(R['A']['pts'],key=lambda q:p.elev(*q)); print('B high',[round(v) for v in hi],round(p.elev(*hi)))
    if len(sys.argv)>2 and sys.argv[2]=='dry': sys.exit(0)
    G=(-400,4300,-2900,950)
    m1=p.at_mile(R['A'],0.55)[0]
    run('livingdesert','carlsbad-living-desert','Living Desert & Ocotillo Hills','The Ocotillo Hills Nature Trail next to Living Desert Zoo and Gardens State Park, Carlsbad, New Mexico',p,R,
     {'A1':(OT[0],OT[1],'A'),'A2':(m1[0],m1[1],'A'),'A3':(OE[0],OE[1],'A')},
     [('A1','A','Top of the trail','The trail starts south of the Living Desert Zoo and Gardens State Park visitor center on Miehls Drive, up in the Ocotillo Hills, with wide views over Carlsbad and the Pecos River valley.'),
      ('A2','A','Down the canyon','The trail winds down a dry canyon south of the Living Desert, on State Park and other public land, past ocotillo, yucca and desert grasses. There is almost no shade, so bring sun protection and water.'),
      ('A3','A','Lower end of the trail','The trail’s lower end is behind Southeast New Mexico College. From here it is about 245 feet back up to the top. The City of Carlsbad maintains the trail, and it is free.')],
     [dict(id='A',name='Ocotillo Hills Nature Trail',short='Ocotillo Hills',official=2.1,unit='round trip',route='Out and back',time='30 min–1 hr',level='Easy',every=60,desc='From the top near the Living Desert Zoo and Gardens State Park visitor center, the trail drops about 245 feet through a dry canyon of the Ocotillo Hills to its lower end behind Southeast New Mexico College, then climbs back the same way. New Mexico State Parks lists it as 0.9 mile one way; AllTrails lists 2.1 mi out and back.')],
     G,24,2.0,99999,'desert',[],KIT2,[],
     along(R,'A',60,30),
     [sp('ocotillo','Ocotillo','Fouquieria splendens','#E0402A','spike',[4,5],'The plant these hills are named for: tall, thorny, whip-like stems that leaf out after rain and carry red flower tips in spring.',600),
      sp('groundcherry','Purple groundcherry','Quincula lobata','#7A4FC4','star',[3,4,5,6,7,8,9,10],'The wildflower people record most here: low, flat purple flowers close to the ground.',500),
      sp('hedgehog','Scarlet hedgehog cactus','Echinocereus coccineus','#E8402A','cup',[4,5],'Low clumps of spiny stems that open bright red cups in spring.',600),
      sp('yucca','Torrey’s yucca','Yucca torreyi','#F4EFD8','cup',[3,4],'Stiff, sword-like leaves and tall clusters of creamy white bells in early spring.',700),
      sp('desertwillow','Desert willow','Chilopsis linearis','#D9A1D6','tube',[5,6,7,8,9],'Not a willow at all: a desert tree with long thin leaves and pink-lavender trumpet flowers in the draws.',700),
      sp('bouquet','Devil’s bouquet','Nyctaginia capitata','#E8452A','star',[5,6,7,8,9,10],'Round clusters of red-orange trumpet flowers on a low, sprawling plant.',600)],
     [('squirrel','A',0.08,1,80,'at'),('quail','A',0.25,-1,90,'at'),('javelina','A',0.4,1,220,'at'),('snake','A',0.6,-1,60,'at'),('deer','A',0.78,1,260,'path')],
     ['squirrel','quail','javelina','snake','deer','vulture'],
     dict(squirrel=('Rock squirrel','The mammal people record most here. A big gray ground squirrel that suns itself on the rocks.'),quail=('Scaled quail','A gray-blue desert quail with a white, cotton-like crest. It often runs instead of flying.'),javelina=('Collared peccary (javelina)','Pig-like animals that travel in small groups. Give them room.'),snake=('Western diamond-backed rattlesnake','Watch where you step and where you put your hands, and give it plenty of room.'),deer=('Mule deer','Big ears and a black-tipped tail. Out most at dawn and dusk.'),vulture=('Turkey vulture','Look up: big dark birds circling on tilted wings over the hills.')),
     dict(h2='Desert hills above Carlsbad',p='Living Desert Zoo and Gardens State Park sits in the Ocotillo Hills on the edge of Carlsbad, New Mexico, overlooking the Pecos River valley. It shows more than 40 kinds of animals and hundreds of plants native to the Chihuahuan Desert. Next to it, the free Ocotillo Hills Nature Trail winds down a canyon on State Park and other public land. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map.',wild_h='Wildlife in the Ocotillo Hills',note='The zoo is open 9 a.m. to 5 p.m. (last entry 3:30 p.m.); regular entrance fees apply, and no pets are allowed except service dogs. Its 1.3-mile walking tour through the zoo is not drawn here, because its full path is not on OpenStreetMap yet. The Ocotillo Hills Nature Trail is free and maintained by the City of Carlsbad.'+NOTE),
     {'A':[('Living Desert Zoo and Gardens State Park · NM State Parks','https://www.emnrd.state.nm.us/spd/livingdesertstatepark.html'),('Ocotillo Hills Nature Trail · AllTrails',AT+'new-mexico/ocotillo-hills-nature-trail')]},
     {'all':0.0,'A':0.0},
     'The Ocotillo Hills Nature Trail next to Living Desert Zoo and Gardens State Park in Carlsbad, New Mexico, as an interactive 3D map with stops, wildlife and wildflowers.',
     pal={"ground":"#EADFC8","groundN":"#E0D2B6","rock":"#D3C2A2","rockDeep":"#BBA785","ridge":"#F0E7D4","oak":"#7A8A55","shrub":"#A9A878"})
    ground('carlsbad-living-desert')
