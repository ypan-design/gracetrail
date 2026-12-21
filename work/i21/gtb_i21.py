import sys,json,math
_P='/home/user/claude/parks/'
_q=open(_P+'gtb_f18pm.py').read().split("if WH=='kilgore':")[0]
exec(_q)
_G=json.load(open('/mnt/files/gtb/i21ph.json'))
for _k,_v in _G['sph'].items(): _J['sph'][_k]=_v
for _k,_v in _G['pm'].items(): _J['pm'][_k]=_v
SPK.update({'clouds':{'Clouds Rest summit':['4','12','19'],'The summit ridge':['5','10']},
 'sanjac':{'San Jacinto Peak':['0','19'],'Through the pines':['10','13']},
 'dipsea':{'Dipsea Steps':['17','10','21'],'Cardiac Hill':['9'],'Steep Ravine':['8','7'],'Down to Stinson Beach':['23','0'],'Redwood Creek':['2']}})
if WH=='clouds':
    p=Park('clouds',37.82560,-119.46990)
    S0=(151,81); J=(3265,-9045); CR=(-5563,-21022)
    R0=route_xy(p,S0,J,CR)
    RG=p.at_mile(R0,5.6)[0]; SW=p.at_mile(R0,1.6)[0]
    R={'A':route_xy(p,S0,J,CR,J,S0)}
    for q in R: Park.smooth_E(R[q],9); p.describe(R[q],q)
    print('junction mile',p.mile_of(R0,*J), 'ridge',RG)
    if len(sys.argv)>2 and sys.argv[2]=='dry': sys.exit(0)
    G=(-9500,5500,-24000,2600)
    run('clouds','clouds-rest','Clouds Rest','Clouds Rest from Tenaya Lake in Yosemite National Park, California',p,R,
     {'A1':(S0[0],S0[1],'A'),'A2':(SW[0],SW[1],'A'),'A3':(J[0],J[1],'A'),'A4':(RG[0],RG[1],'A'),'A5':(CR[0],CR[1],'A')},
     [('A1','A','Sunrise Lakes Trailhead','At the west end of Tenaya Lake on Tioga Road. You can only drive here when Tioga Road is open, usually from late May or June until October or November.'),
      ('A2','A','Up the switchbacks','After an easy start through the forest, the trail climbs a steep set of switchbacks up a granite slope.'),
      ('A3','A','Sunrise Lakes junction','The trail splits: the Sunrise Lakes Trail goes left toward the lakes, and the trail to Clouds Rest goes right.'),
      ('A4','A','The summit ridge','The last part follows a narrow granite ridge with steep drop-offs on both sides. The park asks hikers to stay off the ridge and summit during thunderstorms or when the rock is wet.'),
      ('A5','A','Clouds Rest summit','At 9,926 feet, Clouds Rest is higher than Half Dome, and you look down on it. The view takes in Yosemite Valley, Half Dome and Tenaya Lake.')],
     [dict(id='A',name='Clouds Rest Trail',short='Clouds Rest',official=14.0,unit='round trip',route='Out and back',time='8–10 hr',level='Strenuous',every=170,desc='From Tenaya Lake through the forest, up the switchbacks, past the Sunrise Lakes junction and over a long gentle stretch to the narrow summit ridge of Clouds Rest. Back the same way. The park lists 14 miles with about 2,300 feet of climbing; AllTrails lists 12.6 mi, and it measures 12.0 mi on the map.')],
     G,110,1.0,99999,'conifer',[],KIT2,[],
     along(R,'A',150,55),
     [sp('mtpride','Mountain pride','Penstemon newberryi','#E04C9A','tube',[6,7,8],'The flower people record most around here: bright pink tubes spilling out of cracks in the granite.',800),
      sp('mariposa','Leichtlin’s mariposa lily','Calochortus leichtlinii','#FBF8F0','cup',[6,7,8],'Three white petals with a yellow center and a dark spot at the base of each.',600),
      sp('jewelflower','Mountain jewelflower','Streptanthus tortuosus','#C9A33A','tube',[6,7,8],'Odd little flowers like tiny urns, held over round leaves that wrap the stem.',700),
      sp('heath','Purple mountain-heath','Phyllodoce breweri','#D9579A','dome',[6,7,8],'A low shrub with needle-like leaves and clusters of rose-pink flowers in damp, rocky spots.',500),
      sp('snowplant','Snow plant','Sarcodes sanguinea','#D81E2E','spike',[5,6,7],'A bright red stalk with no green leaves at all. It lives off fungi in the soil, so please leave it be.',600),
      sp('tigerlily','Sierra tiger lily','Lilium parvum','#F07A1E','star',[7,8],'Small orange lilies with dark spots, in wet places by creeks.',300)],
     [('chipmunk','A',0.08,1,70,'at'),('marmot','A',0.44,-1,110,'at'),('pika','A',0.47,1,90,'at'),('deer','A',0.2,-1,320,'path'),('bear','A',0.3,1,460,'at'),('chipmunk','A',0.49,-1,60,'at')],
     ['chipmunk','marmot','pika','deer','bear','ptarmigan','steller'],
     dict(chipmunk=('Golden-mantled ground squirrel','The mammal people record most here: like a big chipmunk without stripes on its face. Please don’t feed it, even at the top.'),marmot=('Yellow-bellied marmot','A big, chunky rodent that suns itself on boulders and whistles when worried.'),pika=('American pika','A tiny round relative of rabbits that lives in rock piles and squeaks loudly.'),deer=('Mule deer','Big ears and a black-tipped tail, out most at dawn and dusk.'),bear=('American black bear','Bears live all over Yosemite. Keep your food with you and give bears lots of room.'),ptarmigan=('Sooty grouse','The bird people record most here. In early summer the males make deep hooting calls from the trees.'),steller=('Steller’s jay','Dark blue with a black crest, loud and bold.')),
     dict(h2='Higher than Half Dome',p='Clouds Rest is a granite summit in Yosemite National Park, between Tenaya Lake and Yosemite Valley. The trail starts at Tenaya Lake on Tioga Road and ends on a narrow ridge that looks straight down on Half Dome. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A5 is the summit.',wild_h='Wildlife on the way to Clouds Rest',note='Clouds Rest is in Yosemite National Park (National Park Service). You can reach the trailhead by car only while Tioga Road is open. Stay off the ridge and summit in thunderstorms or when the rock is wet, and carry plenty of water.'+NOTE),
     {'A':[('Sunrise Lakes Trailhead · NPS','https://www.nps.gov/places/000/sunrise-lakes-trailhead.htm'),('Clouds Rest Trail · AllTrails',AT+'california/clouds-rest--6')]},
     {'all':0.0,'A':0.0},
     'Clouds Rest in Yosemite National Park, California: the trail from Tenaya Lake to the 9,926-foot summit ridge above Half Dome as an interactive 3D map with stops, wildlife and wildflowers.',
     pal={"ground":"#E4E0D2","groundN":"#DAD5C4","rock":"#CFCBC0","rockDeep":"#B3AEA2","ridge":"#F0EEE8","oak":"#5E7A4A","shrub":"#8E9A6E"})
    ground('clouds-rest')
if WH=='sanjac':
    p=Park('sanjac',33.81317,-116.63866)
    MS=(0,0); LV=(-1063,-219); RV=(-7459,-2948); WD=(-10732,-5071); HUT=(-12209,-370); SJ=(-12323,561)
    R={'A':route_xy(p,MS,LV,RV,WD,HUT,SJ,HUT,WD,RV,LV,MS)}
    for q in R: Park.smooth_E(R[q],9); p.describe(R[q],q)
    R0=route_xy(p,MS,LV,RV,WD,HUT,SJ); PN=p.at_mile(R0,1.3)[0]
    if len(sys.argv)>2 and sys.argv[2]=='dry': sys.exit(0)
    G=(-13600,1400,-6200,2200)
    run('sanjac','san-jacinto-peak','San Jacinto Peak','San Jacinto Peak from the Palm Springs Aerial Tramway in Mount San Jacinto State Park, California',p,R,
     {'A1':(MS[0],MS[1],'A'),'A2':(LV[0],LV[1],'A'),'A3':(PN[0],PN[1],'A'),'A4':(RV[0],RV[1],'A'),'A5':(WD[0],WD[1],'A'),'A6':(HUT[0],HUT[1],'A'),'A7':(SJ[0],SJ[1],'A')},
     [('A1','A','Mountain Station','The Palm Springs Aerial Tramway climbs from the desert floor to Mountain Station, at 8,516 feet. A paved path leads down into Long Valley.'),
      ('A2','A','Long Valley Ranger Station','Pick up the free day-use wilderness permit here and carry it while you hike.'),
      ('A3','A','Through the pines','The trail climbs gently through tall pines and firs, with granite boulders between the trees.'),
      ('A4','A','Round Valley','A meadow at about 9,100 feet, roughly 2.5 miles from the tram.'),
      ('A5','A','Wellman Divide','A saddle where the trail meets the Peak Trail and turns north for the last climb.'),
      ('A6','A','Stone shelter','Just below the peak is a stone hut built by the Civilian Conservation Corps, a shelter for hikers caught in sudden storms.'),
      ('A7','A','San Jacinto Peak','The top is 10,834 feet high, on a pile of granite boulders. On a clear day you look down on the desert around Palm Springs, more than two miles below.')],
     [dict(id='A',name='San Jacinto Peak from the Tramway',short='San Jacinto Peak',official=10.4,unit='round trip',route='Out and back',time='6–8 hr',level='Strenuous',every=150,desc='From the top of the tram through Long Valley, up the Round Valley Trail to Wellman Divide, then up the Peak Trail past the stone shelter to the boulders on top. Back the same way. State Parks lists about 11 to 12 miles with about 2,400 feet of climbing; AllTrails lists 10.4 mi, and it measures 10.2 mi on the map.')],
     G,90,1.0,99999,'conifer',[],KIT2,[],
     along(R,'A',140,55),
     [sp('sjlupine','San Jacinto lupine','Lupinus hyacinthinus','#8E7BD6','spike',[6,7,8],'A rare one: this lupine grows only in the mountains of Southern California, and people record it here more than any other flower.',700),
      sp('snowplant','Snow plant','Sarcodes sanguinea','#D81E2E','spike',[5,6,7],'A bright red stalk with no green leaves that pushes up through the needles. It lives off fungi in the soil, so please leave it be.',600),
      sp('rangerbuttons','Ranger buttons','Angelica capitellata','#F7F4EA','dome',[7,8],'Round white flower heads on tall stems in wet meadows, like buttons on a ranger’s coat.',400),
      sp('wallflower','Western wallflower','Erysimum capitatum','#F4B32A','dome',[5,6,7],'Bright yellow to orange clusters of four-petaled flowers on open, rocky slopes.',700),
      sp('catchfly','Parish’s catchfly','Silene parishii','#E8D96A','star',[7,8],'Pale yellow, fringed flowers on rocky slopes high in these mountains.',700)],
     [('squirrel','A',0.12,1,90,'at'),('deer','A',0.25,-1,320,'path'),('chipmunk','A',0.4,1,70,'at'),('snake','A',0.18,-1,60,'at'),('chipmunk','A',0.08,-1,60,'at')],
     ['squirrel','chipmunk','deer','snake','steller','bluebird'],
     dict(squirrel=('Western gray squirrel','The mammal people record most here: silver-gray with a big bushy tail, busy in the pines.'),chipmunk=('Merriam’s chipmunk','A small striped chipmunk that darts between the boulders. Please don’t feed it.'),deer=('Mule deer','Big ears and a black-tipped tail, often in the meadows at dawn and dusk.'),snake=('Southern Pacific rattlesnake','Watch where you step and where you put your hands on warm rocks. Give it room and it will move off.'),steller=('Steller’s jay','Dark blue with a black crest, loud and bold around the picnic spots.'),bluebird=('Western bluebird','The bird people record most here: blue on top with a rusty-orange chest.')),
     dict(h2='A tram ride and a granite summit',p='San Jacinto Peak is the high point of Mount San Jacinto State Park, above Palm Springs, California. The Palm Springs Aerial Tramway does the first 5,000 feet of climbing for you, and the trail from the top goes through pine forest and meadows to a summit of granite boulders. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A7 is the summit.',wild_h='Wildlife in the high country',note='San Jacinto Peak is in Mount San Jacinto State Park (California State Parks). Hikers need a free day-use wilderness permit from the Long Valley Ranger Station. It is much colder at the top than in Palm Springs, and snow can cover the trail in winter and spring.'+NOTE),
     {'A':[('Mount San Jacinto State Park · California State Parks','https://www.parks.ca.gov/?page_id=636'),('San Jacinto Peak from the Tramway · AllTrails',AT+'california/san-jacinto-peak-from-the-tramway')]},
     {'all':0.0,'A':0.0},
     'San Jacinto Peak in Mount San Jacinto State Park, California: the trail from the Palm Springs Aerial Tramway to the 10,834-foot summit as an interactive 3D map with stops, wildlife and wildflowers.',
     pal={"ground":"#E3DFD0","groundN":"#D9D4C2","rock":"#CDC8BA","rockDeep":"#B1AB9C","ridge":"#EFECE3","oak":"#5E7A4A","shrub":"#8E9A6E"})
    ground('san-jacinto-peak')
if WH=='dipsea':
    p=Park('dipsea',37.90585,-122.54935)
    OM=(-926,-159); ST=(-25244,-2915); CH=(-15019,-3066); PT=(-15704,-774); MD=(-25285,-2240); SR=(-20768,-5421)
    W1=(-2999,-2016); W2=(-3474,-3486); RC=(-8513,-5381)
    R={'A':route_xy(p,OM,W1,W2,RC,CH,ST),'B':route_xy(p,PT,SR,ST,MD,PT),'C':route_xy(p,ST,CH,ST)}
    for q in R: Park.smooth_E(R[q],9); p.describe(R[q],q)
    DS=p.at_mile(R['A'],0.35)[0]; SD=p.at_mile(R['A'],6.1)[0]; SRv=p.at_mile(R['B'],1.0)[0]
    if len(sys.argv)>2 and sys.argv[2]=='dry': sys.exit(0)
    G=(-27600,1400,-7800,3400)
    run('dipsea','dipsea-trail','Dipsea Trail','The Dipsea Trail from Mill Valley to Stinson Beach, Mount Tamalpais State Park, California',p,R,
     {'A1':(OM[0],OM[1],'A'),'A2':(DS[0],DS[1],'A'),'A3':(RC[0],RC[1],'A'),'1':(CH[0],CH[1],'AC'),'2':(SD[0],SD[1],'ABC'),'3':(ST[0],ST[1],'ABC'),'B1':(PT[0],PT[1],'B'),'B2':(SRv[0],SRv[1],'B'),'B3':(MD[0],MD[1],'B')},
     [('A1','A','Old Mill Park','The Dipsea starts in downtown Mill Valley, by Old Mill Park. The Dipsea Race has started here every year since 1905; the National Park Service calls it the oldest cross-country trail race in the United States.'),
      ('A2','A','Dipsea Steps','Right away the trail climbs three long flights of stairs through the neighborhood, about 700 steps in all.'),
      ('A3','A','Redwood Creek','The trail drops down to Redwood Creek near Muir Woods and then climbs back up the other side.'),
      ('1','AC','Cardiac Hill','The high point of the Dipsea Race, about 1,360 feet above sea level, with open views over the hills to the ocean.'),
      ('2','ABC','Down to Stinson Beach','The last part drops through grassland and scrub with Stinson Beach and Bolinas Lagoon below.'),
      ('3','ABC','Stinson Beach','The Dipsea ends at Stinson Beach on Highway 1. The Matt Davis Trail starts nearby.'),
      ('B1','B','Pantoll','A trailhead and ranger station on Panoramic Highway in Mount Tamalpais State Park, where the Steep Ravine and Matt Davis trails start.'),
      ('B2','B','Steep Ravine','The Steep Ravine Trail follows Webb Creek down a shady canyon of redwoods and ferns, with footbridges and a short wooden ladder.'),
      ('B3','B','Matt Davis Trail','From Stinson Beach the Matt Davis Trail climbs back to Pantoll, first through forest and then across open grassy slopes.')],
     [dict(id='A',name='Dipsea Trail',short='Dipsea Trail',official=7.5,unit='one way',route='Point to point',time='4–5 hr',level='Hard',every=170,desc='The whole Dipsea, from Mill Valley to the sea: up the Dipsea Steps, down to Redwood Creek near Muir Woods, over Cardiac Hill and down to Stinson Beach. The Dipsea Race course is about 7.5 miles; it measures 6.7 mi on the map. Most hikers arrange a ride or a bus back.'),
      dict(id='B',name='Steep Ravine, Dipsea and Matt Davis Loop',short='Steep Ravine loop',official=6.8,unit='loop',route='Loop',time='3.5–4.5 hr',level='Moderate',every=150,desc='From Pantoll down Steep Ravine beside Webb Creek, along the end of the Dipsea to Stinson Beach, and back up the Matt Davis Trail. AllTrails lists 6.8 mi; it measures 7.1 mi on the map.'),
      dict(id='C',name='Cardiac Hill via the Dipsea Trail',short='Cardiac Hill',official=5.9,unit='round trip',route='Out and back',time='3–4 hr',level='Moderate',every=120,desc='The Dipsea backwards from Stinson Beach, up to Cardiac Hill and back down the same way. AllTrails lists 5.9 mi; it measures 5.2 mi on the map.')],
     G,110,1.0,99999,'mixed',[],KIT2,[],
     along(R,'A',170,50)+along(R,'B',150,45)+along(R,'C',120,45),
     [sp('trillium','Pacific trillium','Trillium ovatum','#FBF7F2','cup',[2,3,4],'Three white petals over three big leaves in the redwood shade. The petals turn pink as they age.',400),
      sp('calypso','Fairy-slipper','Calypso bulbosa','#D97BC0','cup',[3,4],'A tiny pink orchid with a single leaf, easy to miss on the forest floor. Please don’t pick it.',350),
      sp('iris','Douglas iris','Iris douglasiana','#7D6BC8','star',[3,4,5],'Purple to lavender irises along the grassy edges of the trail.',700),
      sp('milkmaids','Milkmaids','Cardamine californica','#F7F3F6','cup',[1,2,3],'One of the first flowers of the year: small white or pale pink flowers in the woods.',450),
      sp('monkeyflower','Orange bush monkeyflower','Diplacus aurantiacus','#F2A03A','tube',[4,5,6],'A shrub covered in orange trumpet flowers on dry, sunny slopes.',800),
      sp('warriorsplume','Warrior’s plume','Pedicularis densiflora','#C0283E','spike',[2,3,4],'Dark red flower spikes over fern-like leaves under the oaks and manzanita.',650)],
     [('deer','A',0.6,1,330,'path'),('chipmunk','B',0.2,-1,60,'at'),('coyote','C',0.5,1,380,'at'),('bobcat','A',0.75,-1,300,'at'),('fox','B',0.7,1,220,'at'),('snake','C',0.3,-1,60,'at'),('turkey','A',0.3,1,200,'at')],
     ['deer','chipmunk','coyote','bobcat','fox','snake','turkey'],
     dict(deer=('Black-tailed deer','The mammal people record most here, often grazing on the grassy slopes.'),chipmunk=('Sonoma chipmunk','A striped chipmunk of the coastal woods. Please don’t feed it.'),coyote=('Coyote','Often seen trotting across the open hills. Keep your distance and keep dogs close.'),bobcat=('Bobcat','A short-tailed wild cat, most often seen at dawn or dusk in the grassland.'),fox=('Gray fox','A small gray fox with a rusty neck that can climb trees.'),snake=('Pacific gopher snake','A big, harmless snake with brown blotches. It can look like a rattlesnake, but it has no rattle.'),turkey=('Wild turkey','Flocks wander the trails and even the streets of Mill Valley.')),
     dict(h2='From Mill Valley to the sea',p='The Dipsea Trail runs from downtown Mill Valley over the shoulder of Mount Tamalpais to Stinson Beach, through redwoods, oak woods and open grassland. It is also the course of the Dipsea Race, run every year since 1905. Click anything on the trail for a quick note.',numbers='Numbered stops are shared by more than one trail; lettered stops belong to one. 1 is Cardiac Hill.',wild_h='Wildlife on the Dipsea',note='The Dipsea crosses Mill Valley streets, Muir Woods National Monument land and Mount Tamalpais State Park (California State Parks). The trail is steep in places and can be muddy after rain. Watch for poison oak beside the trail.'+NOTE),
     {'A':[('The Dipsea Race · NPS','https://www.nps.gov/goga/learn/historyculture/the-dipsea-race.htm'),('Dipsea Trail · AllTrails',AT+'california/dipsea-trail--2')],
      'B':[('Mount Tamalpais State Park · California State Parks','https://www.parks.ca.gov/?page_id=471'),('Steep Ravine, Dipsea and Matt Davis Loop · AllTrails',AT+'california/dipsea-steep-ravine-matt-davis-loop-trail-from-pantoll')],
      'C':[('Mount Tamalpais State Park · California State Parks','https://www.parks.ca.gov/?page_id=471'),('Cardiac Hill via Dipsea Trail · AllTrails',AT+'california/cardiac-hill-via-dipsea-trail')]},
     {'all':0.0,'A':0.0,'B':0.0,'C':0.0},
     'The Dipsea Trail from Mill Valley to Stinson Beach in Marin County, California, with the Steep Ravine loop and Cardiac Hill, as an interactive 3D map with stops, wildlife and wildflowers.',
     pal={"ground":"#DFE3CC","groundN":"#D5DAC0","rock":"#C4C2B2","rockDeep":"#A8A695","ridge":"#ECEEE0","oak":"#4F7240","shrub":"#86955E"})
    ground('dipsea-trail')

SPK.update({'laluz':{'Sandia Peak Tramway':['12','16'],'Views near the top':['15','18','22']}})
if WH=='laluz':
    p=Park('laluz',35.21997,-106.48106)
    TH=(192,-240); TJ=(1624,-2316); J64=(9983,-5591); TT=(13747,-8371)
    R={'A':route_xy(p,TH,TJ,J64,TT,J64,TJ,TH,avoid=('Old La Luz','Chimney Canyon','Royce','Crest Upper','Crest House Spur','Crest Spur','steps'))}
    for q in R: Park.smooth_E(R[q],9); p.describe(R[q],q)
    R0=route_xy(p,TH,TJ,J64,TT,avoid=('Old La Luz','Chimney Canyon','Royce','Crest Upper','Crest House Spur','Crest Spur','steps'))
    print('tj mile',p.mile_of(R0,*TJ),'j64',p.mile_of(R0,*J64))
    MID=p.at_mile(R0,3.6)[0]; VW=p.at_mile(R0,7.0)[0]
    if len(sys.argv)>2 and sys.argv[2]=='dry': sys.exit(0)
    G=(-1500,15500,-10500,1500)
    run('laluz','la-luz-trail','La Luz Trail','The La Luz Trail up the west face of the Sandia Mountains above Albuquerque, New Mexico',p,R,
     {'A1':(TH[0],TH[1],'A'),'A2':(TJ[0],TJ[1],'A'),'A3':(MID[0],MID[1],'A'),'A4':(J64[0],J64[1],'A'),'A5':(VW[0],VW[1],'A'),'A6':(TT[0],TT[1],'A')},
     [('A1','A','La Luz Trailhead','At the end of Forest Road 333 in the foothills of Albuquerque. The Forest Service charges a $5 day-use fee per vehicle here.'),
      ('A2','A','Tramway Trail junction','About a mile up, the Tramway Trail branches off south toward the lower tram terminal. La Luz keeps climbing.'),
      ('A3','A','Up the west face','The trail climbs long switchbacks below the granite cliffs. Down low it passes cactus, juniper and piñon; higher up come pines, firs and aspens.'),
      ('A4','A','Crest Spur junction','About 6.4 miles up, a spur trail goes left toward Sandia Crest, and La Luz turns right toward the tram. The Forest Service has closures and construction around Sandia Crest through fall 2027, so check before you go.'),
      ('A5','A','Views near the top','The last stretch follows the top of the mountain through fir forest, with views down over Albuquerque and the Rio Grande valley.'),
      ('A6','A','Sandia Peak Tramway','The trail ends near the tram’s upper terminal, at 10,378 feet. Some hikers ride the tram down and use the Tramway Trail to get back to the trailhead.')],
     [dict(id='A',name='La Luz Trail #137',short='La Luz Trail',official=15.6,unit='round trip',route='Out and back',time='Most of a day',level='Strenuous',every=170,desc='From the foothills up the west face of the Sandias, past the Tramway Trail and the Crest Spur junction, to the upper tram terminal. Back the same way. The Forest Service lists 7.5 miles one way with about 3,200 feet of climbing; AllTrails lists 15.6 mi out and back, and it measures 15.2 mi on the map.')],
     G,90,1.0,99999,'mixed',[],KIT2,[],
     along(R,'A',160,55),
     [sp('wallflower','Western wallflower','Erysimum capitatum','#F4B32A','dome',[5,6,7],'The flower people record most here: bright yellow-orange clusters of four-petaled flowers.',700),
      sp('whipple','Whipple’s penstemon','Penstemon whippleanus','#7A2E6E','tube',[7,8,9],'Dark wine-purple tubes that nod on the stem, in the forest up high.',500),
      sp('rmbeard','Rocky Mountain beardtongue','Penstemon strictus','#6A5BC8','tube',[6,7],'Spikes of deep blue-purple tubes on sunny slopes.',650),
      sp('cholla','Tree cholla','Cylindropuntia imbricata','#C2457A','cup',[5,6],'A branching cactus with magenta flowers, low on the trail. Its spines grab, so keep your distance.',800),
      sp('hedgehog','Scarlet hedgehog cactus','Echinocereus coccineus','#D8262E','cup',[4,5,6],'A low clump of spiny stems that bursts into bright red cups in spring.',700),
      sp('columbine','Western red columbine','Aquilegia elegantula','#E0402A','star',[5,6,7],'Red and yellow flowers that hang down with long spurs, in shady spots up high.',450)],
     [('deer','A',0.12,1,320,'path'),('squirrel','A',0.4,-1,90,'at'),('chipmunk','A',0.46,1,70,'at'),('bear','A',0.34,-1,460,'at'),('snake','A',0.05,-1,60,'at')],
     ['deer','squirrel','chipmunk','bear','snake','jay'],
     dict(deer=('Mule deer','The mammal people record most here: big ears and a black-tipped tail.'),squirrel=('Abert’s squirrel','A dark gray squirrel with long tufts on its ears that lives in the ponderosa pines.'),chipmunk=('Colorado chipmunk','A small striped chipmunk of the rocks and pines. Please don’t feed it.'),bear=('American black bear','Black bears live in the Sandias. Keep food packed and give them lots of room.'),snake=('Gopher snake','A big, harmless snake with brown blotches. It can look like a rattlesnake, but it has no rattle.'),jay=('Woodhouse’s scrub-jay','A blue and gray jay of the piñon and juniper, loud and curious.')),
     dict(h2='From the desert to the top of the Sandias',p='The La Luz Trail climbs the steep west face of the Sandia Mountains in the Cibola National Forest, from the edge of Albuquerque, New Mexico, almost to the top. It starts among cactus and juniper and ends in fir and aspen forest more than 10,000 feet up. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A6 is the upper tram terminal.',wild_h='Wildlife in the Sandias',note='The La Luz Trail is in the Sandia Mountain Wilderness, Cibola National Forest (USDA Forest Service). It is long and steep, with little water. It can be hot at the bottom and cold, snowy or icy at the top on the same day. Check Forest Service updates for closures near Sandia Crest.'+NOTE),
     {'A':[('La Luz Trailhead and Trail 137 · USDA Forest Service','https://www.fs.usda.gov/r03/cibola/recreation/la-luz-trailhead-and-la-luz-trail-137'),('La Luz Trail #137 · AllTrails',AT+'new-mexico/la-luz-trail')]},
     {'all':0.0,'A':0.0},
     'The La Luz Trail in the Sandia Mountains above Albuquerque, New Mexico: the climb from the foothills to the Sandia Peak Tramway as an interactive 3D map with stops, wildlife and wildflowers.',
     pal={"ground":"#E6DDC8","groundN":"#DCD2BC","rock":"#CBBFA8","rockDeep":"#AFA28A","ridge":"#EFE8DA","oak":"#5E7A4A","shrub":"#8E9A6E"})
    ground('la-luz-trail')

SPK.update({'tahquitz':{'Tahquitz Canyon Visitor Center':['15','0'],'Rock steps':['24','12'],'Along Tahquitz Creek':['16','17','2'],'Tahquitz Falls':['20','21','19']}})
if WH=='tahquitz':
    p=Park('tahquitz',33.8048,-116.5408)
    VC=(-3739,1857)
    R={'A':route_xy(p,VC,(-4387,1393),(-4900,900),(-5400,40),(-6356,-425),(-5737,72),(-4986,717),(-4315,1678),VC)}
    for q in R: Park.smooth_E(R[q],7); p.describe(R[q],q)
    RS=p.at_mile(R['A'],0.35)[0]; CK=p.at_mile(R['A'],1.15)[0]
    if len(sys.argv)>2 and sys.argv[2]=='dry': sys.exit(0)
    G=(-7600,-2600,-1500,2900)
    PL=['#CFCAC0','#D9D5CB','#BEB9AE','#C8C2B5']; DK=['#9C968B','#8A847A','#ABA59A']
    c=(-6398,-418)
    CL=KIT2+"""
  // Tahquitz Falls (photos): one narrow white ribbon of water drops about 60 ft straight down a slot in smooth, pale gray granite walls, with a little green brush on the rim, into a dark green pool between big boulders
"""+LF(c,150,270,48,dict(e0=1040,e1=833,nc=17,jit=0.12,taper=0.15,tj=0.4,mf=0.3,L=[[0,1,1.0,PL,60],[0.12,1,1.05,DK,24,11],[0.28,1,1.1,PL,40,13]],st=[[0,22,36,60,0]],pool=0.6,pf=0.15,pc='#3F6157',blocks=12,bs=0.6,bc=PL,moss='#6F8A4A',seed=4,mist=0.3))
    CVS=[CV(c,160,270,1040,833)]
    run('tahquitz','tahquitz-canyon','Tahquitz Canyon','Tahquitz Canyon and Tahquitz Falls in Palm Springs, California, on the land of the Agua Caliente Band of Cahuilla Indians',p,R,
     {'A1':(VC[0],VC[1],'A'),'A2':(RS[0],RS[1],'A'),'A3':(-4488,1361,'A'),'A4':(CK[0],CK[1],'A'),'A5':(-6356,-425,'A')},
     [('A1','A','Tahquitz Canyon Visitor Center','The canyon is run by the Agua Caliente Band of Cahuilla Indians. You pay admission at the visitor center, which has cultural exhibits and a short video, The Legend of Tahquitz. Ranger-led hikes start here too.'),
      ('A2','A','Rock steps','The trail climbs uneven rock steps, some 12 to 15 inches high, with very little shade. Good shoes help a lot, especially on the way down.'),
      ('A3','A','Sacred Rock','A boulder beside the trail with very old red rock paintings. Please look without touching, and stay on the marked trail near cultural sites.'),
      ('A4','A','Along Tahquitz Creek','The water of Tahquitz Creek has supported Cahuilla communities here for a very long time. Around 1830 a ditch was built to carry creek water toward the village for drinking and farming.'),
      ('A5','A','Tahquitz Falls','The falls drop about 60 feet into a pool between the granite walls. They flow mostly in winter and spring and can be just a trickle at other times.')],
     [dict(id='A',name='Tahquitz Canyon Loop',short='Tahquitz Falls',official=1.8,unit='loop',route='Loop',time='1.5–2 hr',level='Moderate',every=45,desc='From the visitor center up rock steps into the canyon, past Sacred Rock and along Tahquitz Creek to the falls, then back down the other side of the loop. The canyon lists 1.8 miles with about 350 feet of climbing and rates the steps strenuous; AllTrails lists 2.0 mi, and it measures 1.7 mi on the map.')],
     G,30,1.4,99999,'desert',[],CL,CVS,
     cone(c,(-6300,-425),260,200,120)+along(R,'A',50,28),
     [sp('chuparosa','Chuparosa','Justicia californica','#D8262E','tube',[2,3,4,5],'The flower people record most here: bright red tubes on a gray-green shrub. Its name means hummingbird in Spanish, and hummingbirds love it.',500),
      sp('brittlebush','Brittlebush','Encelia farinosa','#F2CF2A','dome',[2,3,4],'A round silver-gray shrub covered in yellow daisies in spring.',700),
      sp('barrel','California barrel cactus','Ferocactus cylindraceus','#E8B83A','cup',[3,4,5],'A round, spiny cactus that wears a crown of yellow flowers in spring. Its curved red spines are a good reason to keep your distance.',700),
      sp('beavertail','Beavertail cactus','Opuntia basilaris','#D85BA8','cup',[3,4],'Flat gray-blue pads with tiny, very itchy bristles and bright magenta flowers.',700),
      sp('lavender','Desert lavender','Condea emoryi','#9C8FD0','spike',[1,2,3,4],'A tall, sweet-smelling shrub with fuzzy gray leaves and small purple flowers that bees love.',500),
      sp('datura','Sacred datura','Datura wrightii','#F7F3F6','cup',[4,5,6],'Big white trumpet flowers that open in the evening. Every part of this plant is poisonous, so only look.',500)],
     [('bighorn','A',0.42,1,380,'at'),('squirrel','A',0.15,-1,80,'at'),('squirrel','A',0.8,1,80,'at')],
     ['bighorn','squirrel','raven'],
     dict(bighorn=('Peninsular bighorn sheep','A rare one: these bighorn are an endangered group that lives only in the mountains here and south into Mexico. People often see them on the rocky slopes above the canyon. Watch quietly from far away.'),squirrel=('California ground squirrel','A brown, speckled squirrel that lives in burrows and sits up on rocks to look around.'),raven=('Common raven','A big black bird that soars along the canyon walls and makes deep croaking calls.')),
     dict(h2='A waterfall in a sacred canyon',p='Tahquitz Canyon is at the edge of Palm Springs, California, in the homeland of the Agua Caliente Band of Cahuilla Indians. The tribe looks after the canyon and runs the trail, which climbs rock steps past ancient sites and along Tahquitz Creek to a 60-foot waterfall. In the Cahuilla story, Tahquitz was a powerful shaman who turned selfish and was sent away to this canyon. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A4 is the falls.',wild_h='Wildlife in Tahquitz Canyon',note='Tahquitz Canyon is open daily from October 1 to July 4, and Friday to Sunday from July 5 to September 30, from 7:30 a.m. to 5 p.m.; the last hikers start by 3:30 p.m. There is an admission fee, no dogs are allowed, and every hiker must carry at least 32 ounces of water. Check the canyon’s own website before you go.'+NOTE),
     {'A':[('Tahquitz Canyon · Agua Caliente Band of Cahuilla Indians','https://www.tahquitzcanyon.com/hours'),('Tahquitz Canyon Loop · AllTrails',AT+'california/tahquitz-canyon-loop-trail')]},
     {'all':0.0,'A':1.57},
     'Tahquitz Canyon in Palm Springs, California: the loop trail from the visitor center past Sacred Rock to 60-foot Tahquitz Falls as an interactive 3D map with stops, wildlife and wildflowers.',
     pal={"ground":"#EADFC8","groundN":"#E0D4BC","rock":"#CFC5B0","rockDeep":"#B4A890","ridge":"#F2EBDC","oak":"#6F8A4A","shrub":"#9AA070"})
    ground('tahquitz-canyon'); tune('tahquitz-canyon',{'A':3.0},[[c[0],c[1],220]])
