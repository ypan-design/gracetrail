import sys,json,math
_P='/home/user/claude/parks/'
_q=open(_P+'gtb_f18pm.py').read().split("if WH=='kilgore':")[0]
exec(_q)
_G=json.load(open('/mnt/files/gtb/g19ph.json'))
for _k,_v in _G['sph'].items(): _J['sph'][_k]=_v
for _k,_v in _G['pm'].items(): _J['pm'][_k]=_v
SPK.update(_G['spk'])

def nearest_cross(R,k,creek_pts):
    best=None
    for i,(x,n) in enumerate(R[k]['pts']):
        d=min(math.dist((x,n),c) for c in creek_pts)
        if best is None or d<best[0]: best=(d,i,x,n)
    return best

CABIN="""
  {const cabin=(x,n,ry)=>{const q=G(x,n),g=new THREE.Group();g.position.copy(q);g.rotation.y=ry;world.add(g);
    // Pratt Cabin (photos): one-story cabin of pale gray stone, steep stone-slab gable roof, green doors and shutters, low dry-stone walls around the yard
    part(g,box,"#D3CBBB",0,0.75,0,3.6,1.5,2.2,1.04);
    part(g,box,"#CFC6B5",-1.2,0.6,1.4,1.2,1.2,0.9,1.04);
    const r1=part(g,box,"#9A9282",0,1.82,0.55,3.9,0.14,1.35,1.03);rot(r1,0.62,0,0);
    const r2=part(g,box,"#9A9282",0,1.82,-0.55,3.9,0.14,1.35,1.03);rot(r2,-0.62,0,0);
    part(g,box,"#C9C0AE",0,1.55,0,3.5,0.5,0.9,0);
    [-0.9,0.3,1.2].forEach(u=>part(g,box,"#2F6B4A",u,0.55,1.12,0.42,0.9,0.06,0));
    part(g,box,"#BFB6A3",1.5,2.15,0,0.36,0.7,0.36,1.03);
    part(g,box,"#B8AE9A",0,0.22,2.9,6.2,0.44,0.32,1.02);part(g,box,"#B8AE9A",-3.1,0.22,0.6,0.32,0.44,4.6,1.02);part(g,box,"#B8AE9A",3.1,0.22,0.6,0.32,0.44,4.6,1.02);};
   %s}
"""
GROTTO="""
  {const grotto=(x,n,ry)=>{const q=G(x,n),g=new THREE.Group();g.position.copy(q);g.rotation.y=ry;world.add(g);
    // The Grotto (photos): a shallow cave under a lumpy overhang of tan-gray limestone, dark inside, with stone tables and benches in deep shade
    part(g,box,"#B9A88C",0,1.0,-0.6,4.4,2.0,1.4,1.04);
    const lip=part(g,box,"#A89678",0,2.0,0.4,4.8,0.5,2.2,1.04);rot(lip,-0.12,0,0);
    part(g,box,"#3B3128",0,0.75,0.12,3.2,1.25,0.2,0);
    [[-1.5,2.25,0.9],[0.4,2.35,1.1],[1.7,2.2,0.7]].forEach(([u,y,s])=>part(g,ico,"#9E8C70",u,y,0.3,s,s*0.6,s*0.8,1.03));
    [-0.8,0.8].forEach(u=>{part(g,box,"#8E8576",u,0.32,1.3,0.9,0.08,0.55,1.03);part(g,box,"#8E8576",u,0.16,1.3,0.18,0.3,0.18,0);});};
   %s}
"""

if WH=='mckittrick':
    p=Park('mckittrick',31.9776,-104.7521)
    S0=(-71,59)
    R={'A':route_xy(p,S0,(-1360,189),(-1961,-187),(-793,-218),S0),
       'B':route_xy(p,S0,(-8761,2208),S0),
       'C':route_xy(p,S0,(-11296,-2958),S0)}
    for q in R: Park.smooth_E(R[q],9); p.describe(R[q],q)
    CR=[p.xy(q) for q in p.WID['1171679232']['p']]+[p.xy(q) for q in p.WID['1171679224']['p']]
    xc=nearest_cross({'B':{'pts':R['B']['pts'][:len(R['B']['pts'])//2]}},'B',CR); print('crossing',xc)
    hi=max(R['A']['pts'],key=lambda q:p.elev(*q)); print('A high',hi,p.elev(*hi))
    if len(sys.argv)>2 and sys.argv[2]=='dry': sys.exit(0)
    G=(-12400,800,-4200,3400)
    pc=(-8740,2205); gr=(-11140,-2590)
    CL=KIT2+CABIN%'cabin(%d,%d,0.35);'%pc+GROTTO%'grotto(%d,%d,2.6);'%gr
    run('mckittrick','mckittrick-canyon','McKittrick Canyon','McKittrick Canyon in Guadalupe Mountains National Park, Texas',p,R,
     {'1':(S0[0],S0[1],'ABC'),'A1':(hi[0],hi[1],'A'),'2':(xc[2],xc[3],'BC'),'3':(-8700,2150,'BC'),'C1':(-11150,-2620,'C')},
     [('1','ABC','McKittrick Canyon Visitor Center','All three trails start behind the visitor center, where there are restrooms and outdoor exhibits. The canyon is a day-use area, open 8 a.m. to 5 p.m. Mountain Time, and the gate closes at 5.'),
      ('A1','A','Top of the nature trail','The loop climbs a dry slope of Chihuahuan Desert plants. At the top you look down on the mouth of McKittrick Canyon, and signs explain the Permian reef the mountains are made of.'),
      ('2','BC','Stream crossing','Not far from the start the trail crosses McKittrick Creek, the first of the stream crossings on the way up the canyon. Please stay on the trail and out of the fragile stream.'),
      ('3','BC','Pratt Cabin','A stone cabin built in 1931–32 as a summer home by the oil geologist Wallace Pratt, at the meeting of North and South McKittrick canyons. It is on the National Register of Historic Places, and its porch makes a shady rest stop.'),
      ('C1','C','The Grotto','A shallow, cave-like hollow in the rock with stone picnic tables and benches in deep shade. A little farther on is the Hunter Line Shack, a 1924 line cabin of the Hunter Ranch that is closed to entry.')],
     [dict(id='A',name='McKittrick Canyon Nature Trail',short='Nature Trail',official=0.9,unit='loop',route='Loop',time='30–60 min',level='Moderate',every=40,desc='A short loop up the dry slope behind the visitor center and back down the shadier side, with signs about desert plants, wildfire and the Permian reef. AllTrails lists 1.0 mi.'),
      dict(id='B',name='Pratt Cabin via McKittrick Canyon Trail',short='Pratt Cabin',official=4.8,unit='round trip',route='Out and back',time='2–4 hr',level='Moderate',every=120,desc='The shortest way into the heart of the canyon: west on a gentle grade through desert, then into the trees by the creek, crossing it on the way to the historic stone cabin. Back the same way. AllTrails lists 4.9 mi.'),
      dict(id='C',name='The Grotto and Hunter Line Shack',short='The Grotto',official=7.0,unit='round trip',route='Out and back',time='3–5 hr',level='Moderate',every=140,desc='Past Pratt Cabin and on up South McKittrick Canyon to the Grotto, a shady rock hollow with stone picnic tables, with less than 600 feet of climbing from the trailhead. The park lists 7.0 mi round trip to the Grotto; AllTrails lists 7.2 mi to the Hunter Line Shack.')],
     G,56,1.9,99999,'desert',[dict(id='mk',**p.creek(['1171679232'],G,minor=False,every=110)),dict(id='smk',**p.creek(['1171679224'],G,minor=True,every=110)),dict(id='nmk',**p.creek(['1171679225'],G,minor=True,every=130))],CL,[],
     [(pc[0],pc[1],140),(gr[0],gr[1],120),(S0[0],S0[1],60)]+along(R,'A',60,30)+along(R,'B',140,45)+along(R,'C',140,45),
     [sp('hedgehog','Scarlet hedgehog cactus','Echinocereus coccineus','#E8402A','cup',[4,5],'Low clumps of spiny stems that open bright red-orange cups in spring. People record it here more than any other wildflower.',700),
      sp('columbine','Golden columbine','Aquilegia chrysantha','#F2CF2A','star',[4,5,6,7,8],'Long-spurred yellow flowers in shady, damp spots near the creek.',500),
      sp('agave','Parry’s agave','Agave parryi','#E9C33A','spike',[6,7],'A tight rosette of gray-green, spine-tipped leaves. After many years it sends up one tall stalk of yellow flowers, then dies.',800),
      sp('sage','Mealy blue sage','Salvia farinacea','#5A6FD0','spike',[5,6,7,8,9],'Slim spikes of small violet-blue flowers on a low, gray-green plant.',700),
      sp('milkweed','Butterfly milkweed','Asclepias tuberosa','#F07A1E','star',[6,7,8],'Flat clusters of bright orange flowers that butterflies love.',700),
      sp('apacheplume','Apache plume','Fallugia paradoxa','#FBF8F0','cup',[4,5,6],'A shrub with white, rose-like flowers that turn into feathery pink seed plumes.',700)],
     [('deer','B',0.2,1,260,'path'),('squirrel','A',0.4,-1,80,'at'),('chipmunk','C',0.42,1,90,'at'),('deer','C',0.75,-1,300,'at'),('snake','A',0.7,1,60,'at'),('lion','C',0.88,1,520,'at')],
     ['deer','squirrel','chipmunk','woodpecker','bluebird','snake','lion'],
     dict(deer=('Mule deer','The mammal people record most here. Big ears and a black-tipped tail; out most at dawn and dusk.'),squirrel=('Rock squirrel','A big gray ground squirrel with a bushy tail that suns itself on boulders.'),chipmunk=('Gray-footed chipmunk','A small striped chipmunk of these mountains, quick and curious.'),woodpecker=('Acorn woodpecker','The bird people record most here. Red cap, clown-like face, and a loud waka-waka call in the oaks.'),bluebird=('Western bluebird','Blue on top with a rusty chest, often in small flocks in the canyon trees.'),snake=('Eastern black-tailed rattlesnake','A rattlesnake with a black tail. Watch where you put your hands and feet, and give it room.'),lion=('Mountain lion','Mountain lions live in the Guadalupe Mountains but are very rarely seen. Keep children close.')),
     dict(h2='The “most beautiful spot in Texas”',p='McKittrick Canyon cuts into the northeast side of the Guadalupe Mountains in West Texas, inside Guadalupe Mountains National Park. A spring-fed stream runs through a desert canyon lined with bigtooth maples, oaks and Texas madrones, and the park calls it especially well known for its fall colors in late October. Click anything on the trail for a quick note.',numbers='Plain numbers mark spots more than one trail shares: all three start at the visitor center (1), and B and C share the stream crossing (2) and Pratt Cabin (3). C1 is the Grotto.',wild_h='Wildlife in McKittrick Canyon',note='McKittrick Canyon is a day-use area of Guadalupe Mountains National Park, open 8 a.m. to 5 p.m. Mountain Time; you must be out before the gate closes. A park entry fee is required for adults. Pets are not allowed on the trails. Parking is limited and often fills on fall-color weekends.'+NOTE),
     {'A':[('McKittrick Canyon Nature Trail · NPS','https://www.nps.gov/thingstodo/gumo_hike_mckittrick_canyon_nature_trail.htm'),('McKittrick Canyon Nature Loop Trail · AllTrails',AT+'texas/mckittrick-canyon-nature-loop-trail')],
      'B':[('Pratt Cabin · NPS','https://www.nps.gov/thingstodo/gumo_hiketoprattcabin.htm'),('Pratt Cabin via McKittrick Canyon Trail · AllTrails',AT+'texas/pratt-cabin-via-mckittrick-canyon-trail')],
      'C':[('The Grotto and Hunter Line Shack · NPS','https://www.nps.gov/thingstodo/gumo_hiketogrottohunter.htm'),('McKittrick Canyon Trail to Hunter Line Shack · AllTrails',AT+'texas/mckittrick-canyon-trail-to-hunter-line-shack')]},
     {'all':0.2,'A':0.2,'B':0.2,'C':0.2},
     'McKittrick Canyon in Guadalupe Mountains National Park, Texas: the nature trail and the hikes to Pratt Cabin and the Grotto as an interactive 3D map with stops, wildlife and wildflowers.',
     pal={"ground":"#E8DEC8","groundN":"#DED1B6","rock":"#CDBB9C","rockDeep":"#B5A281","ridge":"#EFE6D2","oak":"#6F8A55","shrub":"#A9A878"})
    ground('mckittrick-canyon')

NATENT="""
  {const nat=(x,n,ry)=>{const q=G(x,n),g=new THREE.Group();g.position.copy(q);g.rotation.y=ry;world.add(g);
    // Natural Entrance of Carlsbad Cavern (photos): a huge dark arched mouth sunk into pale limestone, a paved switchback path winding down into it, and the curved stone Bat Flight Amphitheater facing it from above
    const m=part(g,new THREE.CylinderGeometry(1,1,0.1,30),"#17120E",0,0.05,0,3.4,1,2.2,0,false);
    for(let i=0;i<15;i++){const a=-1.75+3.5*i/14;part(g,ico,i%2?"#E3D8C3":"#D2C5AC",3.5*Math.sin(a),0.35+0.25*Math.cos(a),-2.3*Math.cos(a),0.9,0.7+0.4*Math.cos(a),0.8,1.03);}
    const arch=part(g,box,"#D8CCB4",0,0.9,-2.0,5.2,0.6,0.9,1.04);rot(arch,0.35,0,0);
    [[-1.6,0.6],[1.2,0.9],[-0.6,1.4],[0.9,1.8]].forEach(([u,v],k)=>{const w=part(g,box,"#BDB3A3",u*0.7,0.12+0.04*k,v,2.2,0.06,0.32,0);rot(w,0,k%2?0.5:-0.5,0);});
    for(let r=0;r<5;r++){const R=4.4+r*0.55,y=0.15+r*0.22;for(let i=0;i<11;i++){const a=-1.0+2.0*i/10,s=part(g,box,"#CBBFA8",R*Math.sin(a),y,R*Math.cos(a),0.62,0.2,0.4,1.02);rot(s,0,a,0);}}
   };%s}
"""
if WH=='carlsbad':
    p=Park('carlsbad',32.1753,-104.4436)
    R={'A':route_xy(p,(2977,2420),(2971,2844),(2977,2420)),'B':route_xy(p,(680,526),(18856,275))}
    for q in R: Park.smooth_E(R[q],9); p.describe(R[q],q)
    b1=p.at_mile(R['B'],1.0)[0]; b2=p.at_mile(R['B'],2.3)[0]
    if len(sys.argv)>2 and sys.argv[2]=='dry': sys.exit(0)
    G=(-900,19600,-2300,3600)
    cv=(791,648); ry=math.atan2(-154-791,0-648)
    CL=KIT2+NATENT.replace('%s','nat(%d,%d,%.2f);'%(cv[0],cv[1],ry))
    run('carlsbad','carlsbad-caverns','Carlsbad Caverns','The surface trails of Carlsbad Caverns National Park, near Carlsbad and White’s City, New Mexico',p,R,
     {'A1':(2977,2420,'A'),'A2':(2971,2844,'A'),'B1':(680,526,'B'),'B2':(b1[0],b1[1],'B'),'B3':(b2[0],b2[1],'B'),'B4':(18856,275,'B')},
     [('A1','A','Walnut Canyon Overlook parking','A small pullout on the road near the visitor center, where the short walk to the overlook begins.'),
      ('A2','A','Walnut Canyon Overlook','A view down into Walnut Canyon, the canyon the park road climbs through on its way up from White’s City.'),
      ('B1','B','Natural Entrance and Bat Flight Amphitheater','The trail starts on the dirt road beside the Natural Entrance of Carlsbad Cavern and the amphitheater where people watch the bats fly out at dusk. This end of the trail is closed during Bat Flight programs.'),
      ('B2','B','Guano mining ruins','About a mile from the entrance you pass ruins and debris from the guano mining of the early 1900s. The trail follows the old road used to haul guano out of the cavern.'),
      ('B3','B','Down the escarpment','The first 2.3 miles drop gently. From here the last 1.4 miles are steep, losing 572 feet down the face of the escarpment.'),
      ('B4','B','White’s City','The trail ends at the White’s City campground, near the park entrance on US 62/180.')],
     [dict(id='A',name='Walnut Canyon Overlook',short='Overlook',official=0.2,unit='round trip',route='Out and back',time='15 min',level='Easy',every=20,desc='A short walk from the road to a view over Walnut Canyon. Measured on the map; AllTrails lists 0.4 mi.'),
      dict(id='B',name='Old Guano Trail',short='Old Guano',official=3.7,unit='one way',route='One way',time='About 2 hr one way',level='Moderate',every=150,desc='The historic road used to haul bat guano out of the cavern in the early 1900s, from the Natural Entrance down the escarpment to White’s City. Little shade. Most people arrange a ride at the bottom or walk back up; AllTrails lists 7.5 mi out and back.')],
     G,70,1.8,99999,'desert',[dict(id='bc',**p.creek(['1377225915'],G,minor=True,every=160))],CL,[],
     [(cv[0],cv[1],160)]+along(R,'A',30,20)+along(R,'B',160,40),
     [sp('mtlaurel','Texas mountain laurel','Dermatophyllum secundiflorum','#8E6BC9','cup',[2,3,4],'People record it here more than any other flowering shrub. Purple clusters in late winter that smell like grape soda. The seeds are poisonous.',800),
      sp('strawhedgehog','Strawberry hedgehog cactus','Echinocereus stramineus','#D8278A','cup',[4,5],'Mounds of long-spined stems with big magenta flowers in spring.',900),
      sp('buckeye','Mexican buckeye','Ungnadia speciosa','#E58FC0','cup',[3,4],'A small tree covered in fragrant pink flowers before its leaves come out.',900),
      sp('desertwillow','Desert willow','Chilopsis linearis','#D9A1D6','tube',[5,6,7,8,9],'Not a willow at all: a desert tree with long thin leaves and pink-lavender trumpet flowers in the draws.',900),
      sp('dalea','Feather dalea','Dalea formosa','#B03FA0','cup',[4,5,6],'A low, wiry shrub with tiny purple and yellow flowers and feathery tufts.',900)],
     [('squirrel','B',0.05,1,80,'at'),('deer','B',0.3,-1,300,'path'),('javelina','B',0.55,1,260,'at'),('coyote','B',0.75,-1,320,'at'),('snake','B',0.45,1,70,'at')],
     ['squirrel','deer','javelina','coyote','snake','vulture'],
     dict(squirrel=('Rock squirrel','A big gray ground squirrel that suns itself on the rocks near the visitor center.'),deer=('Mule deer','Big ears and a black-tipped tail. Out most at dawn and dusk.'),javelina=('Collared peccary (javelina)','Pig-like animals that travel in small groups. Give them room.'),coyote=('Coyote','Usually shy. Never feed them.'),snake=('Western diamond-backed rattlesnake','Watch where you step and give it plenty of room.'),vulture=('Turkey vulture','Big dark birds that rock from side to side as they soar over the escarpment.')),
     dict(h2='The desert above the cave',p='Carlsbad Caverns National Park is in the Guadalupe Mountains of southeastern New Mexico, near Carlsbad and White’s City. Under the ground is the famous cave; on top is the Chihuahuan Desert, rocky, dry and spiny. In the warm months Mexican free-tailed bats pour out of the Natural Entrance at dusk. Click anything on the trail for a quick note.',numbers='Lettered stops belong to one trail each: A2 is the overlook, and B1 is the Natural Entrance at the top of the Old Guano Trail.',wild_h='Wildlife on the escarpment',note='The surface trails have little shade and no dependable water, so carry plenty. Pets are not allowed on park trails. The trail by the Natural Entrance closes during Bat Flight programs. Going into the cave itself is a separate visit with its own rules; check the park website first.'+NOTE),
     {'A':[('Desert Hiking Trails · NPS','https://www.nps.gov/cave/surface-hiking-trails.htm'),('Walnut Canyon Trail · AllTrails',AT+'new-mexico/walnut-canyon-trail')],
      'B':[('Old Guano Trail · NPS','https://www.nps.gov/cave/old-guano-road.htm'),('Old Guano Trail to White’s City · AllTrails',AT+'new-mexico/old-guano-trail-to-white-s-city')]},
     {'all':0.0,'A':0.0,'B':0.0},
     'Carlsbad Caverns National Park, New Mexico: the Old Guano Trail from the Natural Entrance down to White’s City, and the Walnut Canyon Overlook, as an interactive 3D map with stops, wildlife and wildflowers.',
     pal={"ground":"#EADFC8","groundN":"#E0D2B6","rock":"#D3C2A2","rockDeep":"#BBA785","ridge":"#F0E7D4","oak":"#7A8A55","shrub":"#A9A878"})
    ground('carlsbad-caverns')
