import sys,json,math
_P='/home/user/claude/parks/'
_q=open(_P+'gtb_f18pm.py').read().split("if WH=='kilgore':")[0]
exec(_q)
_G=json.load(open('/mnt/files/gtb/h20ph.json'))
for _k,_v in _G['sph'].items(): _J['sph'][_k]=_v
for _k,_v in _G['pm'].items(): _J['pm'][_k]=_v
SPK.update({'cucamonga':{'Icehouse Canyon Trailhead':['42','41','51'],'Icehouse Saddle':['39'],'Cucamonga Peak':['0']}})
if WH=='cucamonga':
    p=Park('cucamonga',34.25005,-117.63613)
    S0=(40,5); IS=(12528,-3942); CP=(15259,-9924)
    R={'A':route_xy(p,S0,IS,S0),'B':route_xy(p,S0,IS,CP,IS,S0)}
    for q in R: Park.smooth_E(R[q],9); p.describe(R[q],q)
    print('peak snap',p.near(*CP)[1],'saddle snap',p.near(*IS)[1])
    if len(sys.argv)>2 and sys.argv[2]=='dry': sys.exit(0)
    G=(-3800,19200,-13400,3500)
    m1=p.at_mile(R['A'],1.2)[0]
    run('cucamonga','cucamonga-peak','Cucamonga Peak','Cucamonga Peak and Icehouse Saddle from Icehouse Canyon, above Mount Baldy Village, California',p,R,
     {'1':(S0[0],S0[1],'AB'),'2':(m1[0],m1[1],'AB'),'3':(IS[0],IS[1],'AB'),'B1':(CP[0],CP[1],'B')},
     [('1','AB','Icehouse Canyon Trailhead','The trail starts at the end of the parking lot, a short way past Mount Baldy Village on the Angeles National Forest. You need a Forest Adventure Pass to park, and the lot fills early on weekends.'),
      ('2','AB','Up Icehouse Canyon','The first miles follow the creek through a shady canyon of alders, oaks and pines, then the trail climbs in earnest toward the saddle.'),
      ('3','AB','Icehouse Saddle','A saddle at about 7,580 feet where five trails meet. Going on toward Cucamonga Peak you enter the Cucamonga Wilderness on the San Bernardino National Forest, where a free wilderness permit is required.'),
      ('B1','B','Cucamonga Peak','The summit is 8,859 feet high. On a clear day you can see much of Southern California’s high country, including Mount San Antonio (Mount Baldy) and San Gorgonio, and the valleys far below.')],
     [dict(id='A',name='Icehouse Canyon to Icehouse Saddle',short='Icehouse Saddle',official=7.2,unit='round trip',route='Out and back',time='5–5.5 hr',level='Hard',every=160,desc='Up Icehouse Canyon beside the creek, then steadily up through the pines to Icehouse Saddle, where five trails meet. Back the same way. Measured 6.6 mi on the map; AllTrails lists 7.2 mi.'),
      dict(id='B',name='Icehouse Canyon to Cucamonga Peak',short='Cucamonga Peak',official=11.7,unit='round trip',route='Out and back',time='8–8.5 hr',level='Hard',every=200,desc='On past Icehouse Saddle into the Cucamonga Wilderness (free permit required) and up the switchbacks to the 8,859-foot summit, with about 4,100 feet of climbing in all. Snow can stay on the north-facing slopes late in spring. Measured 11.2 mi on the map; AllTrails lists 11.7 mi.')],
     G,90,1.0,99999,'conifer',[],KIT2,[],
     along(R,'A',160,60)+along(R,'B',160,60),
     [sp('columbine','Western columbine','Aquilegia formosa','#E0402A','star',[5,6,7],'The flower people record most here: red and yellow flowers that hang down with long spurs, near water.',350),
      sp('fuchsia','California fuchsia','Epilobium canum','#E8452A','tube',[7,8,9,10,11],'Red-orange trumpets on rocky slopes from late summer into fall.',700),
      sp('wallflower','Western wallflower','Erysimum capitatum','#F2B21E','star',[4,5,6],'Round heads of bright yellow-orange flowers among the rocks in spring.',700),
      sp('yucca','Chaparral yucca','Hesperoyucca whipplei','#F4EFD8','spike',[4,5,6,7],'One giant stalk of creamy bells rising from a ball of sharp gray leaves on the sunny lower slopes.',900),
      sp('monkeyflower','Scarlet monkeyflower','Erythranthe cardinalis','#D8262E','tube',[6,7,8,9],'Bright red flowers by the creek.',300),
      sp('snowplant','Snow plant','Sarcodes sanguinea','#D81E2E','spike',[5,6,7],'A rare sight: a bright red stalk with no green leaves that pushes up through the needles under the pines. Please leave it be.',700)],
     [('squirrel','A',0.08,1,90,'at'),('deer','A',0.25,-1,280,'path'),('snake','A',0.15,-1,60,'at'),('bighorn','B',0.44,1,360,'at'),('squirrel','B',0.3,-1,90,'at')],
     ['squirrel','bighorn','deer','snake','steller','nutcracker'],
     dict(squirrel=('Western gray squirrel','The mammal people record most here: silver-gray with a big bushy tail, busy in the oaks and pines.'),bighorn=('Bighorn sheep','A special one: wild bighorn sheep live on these steep, rocky slopes. Watch quietly from far away.'),deer=('Mule deer','Big ears and a black-tipped tail. Out most at dawn and dusk.'),snake=('Southern Pacific rattlesnake','Watch where you step and where you put your hands on warm rocks. Give it room.'),steller=('Steller’s jay','The bird people record most here: dark blue with a black crest, loud and bold.'),nutcracker=('Clark’s nutcracker','A gray mountain bird with black-and-white wings that buries pine seeds to eat later.')),
     dict(h2='From a shady canyon to an 8,859-foot summit',p='Icehouse Canyon climbs from just past Mount Baldy Village in the San Gabriel Mountains to Icehouse Saddle, where five trails meet. From there a trail climbs into the Cucamonga Wilderness to Cucamonga Peak, high above Rancho Cucamonga. Click anything on the trail for a quick note.',numbers='Numbered stops are shared by both trails; B1 is the summit.',wild_h='Wildlife in Icehouse Canyon',note='Parking at the Icehouse Canyon Trailhead needs a Forest Adventure Pass. A free wilderness permit is required past Icehouse Saddle, where the trail enters the Cucamonga Wilderness on the San Bernardino National Forest. These are long, steep hikes with snow and ice in winter; check conditions with the forest before you go.'+NOTE),
     {'A':[('Cucamonga Wilderness · San Bernardino National Forest','https://www.fs.usda.gov/r05/sanbernardino/recreation/cucamonga-wilderness'),('Icehouse Canyon to Icehouse Saddle · AllTrails',AT+'california/icehouse-canyon-to-icehouse-saddle')],
      'B':[('Cucamonga Wilderness · San Bernardino National Forest','https://www.fs.usda.gov/r05/sanbernardino/recreation/cucamonga-wilderness'),('Icehouse Canyon to Cucamonga Peak · AllTrails',AT+'california/icehouse-canyon-to-cucamonga-peak-trail')]},
     {'all':3.0,'A':3.0,'B':3.0},
     'Cucamonga Peak and Icehouse Saddle from Icehouse Canyon, above Mount Baldy Village, California, as an interactive 3D map with stops, wildlife and wildflowers.',
     pal={"ground":"#E4E0D2","groundN":"#DAD5C4","rock":"#C9C4B6","rockDeep":"#AEA898","ridge":"#EFECE2","oak":"#5E7A4A","shrub":"#8E9A6E"})
    ground('cucamonga-peak')
