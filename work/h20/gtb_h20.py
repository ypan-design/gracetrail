import sys,json,math
_P='/home/user/claude/parks/'
_q=open(_P+'gtb_f18pm.py').read().split("if WH=='kilgore':")[0]
exec(_q)
_G=json.load(open('/mnt/files/gtb/h20ph.json'))
for _k,_v in _G['sph'].items(): _J['sph'][_k]=_v
for _k,_v in _G['pm'].items(): _J['pm'][_k]=_v
SPK.update({'mist':{'Mist Falls':['4'],'Up the South Fork':['0','1','2'],'Road’s End':['6','5'],'Zumwalt Meadow':['25','17','26','15'],'River by the meadow':['13','8','9']}})
if WH=='mist':
    p=Park('mist',36.79451,-118.58307)
    S0=(178,36); MF=(9932,6930); BJ=(8700,-1910)
    R={'A':route_xy(p,S0,BJ,MF,BJ,S0),
       'B':route_xy(p,S0,BJ,(8860,-2080),(9000,-2550),(5065,-2434),(1961,-842),(-198,-713),(-245,-42),S0),
       'C':route_xy(p,(-4645,-270),(-4537,-510),(-5088,-1175),(-5025,-1330),(-4587,-1427),(-4206,-1591),(-3594,-1319),(-3121,-860),(-3635,-657),(-4087,-565),(-4408,-711),(-4463,-1242),(-4587,-1427),(-5025,-1330),(-5088,-1175),(-4537,-510),(-4645,-270))}
    for q in R: Park.smooth_E(R[q],9); p.describe(R[q],q)
    c=(9952,6860); e1=round(p.elev(*c)); e0=e1+200; print('falls elev',e1,e0, 'lip ground',round(p.elev(c[0]+41,c[1]+155)))
    G=(-7600,12800,-4500,9700)
    cv=p.at_mile(R['A'],3.0)[0]; kz=p.at_mile(R['B'],3.1)[0]
    if len(sys.argv)>2 and sys.argv[2]=='dry': sys.exit(0)
    GR=['#B9B6AD','#C9C6BC','#A8A49A','#D3D0C6']; az=15
    CL=KIT2+"""
  // Mist Falls (photos): the South Fork of the Kings River pours in a wide white fan down a sloping slab of pale gray granite, about 45 ft, between rounded boulders, with dark conifers on both banks and spray rising off the foot
"""+LF(c,340,az,62,dict(e0=e0,e1=e1,nc=23,jit=0.1,taper=0.22,tj=0.5,mf=0.15,L=[[0,1,1.0,GR,90],[0.35,1,1.1,GR,60,13]],st=[[-6,210,400,240,6],[24,70,150,200,4],[-30,60,120,190,-4]],pool=0.6,pf=0.15,pc='#7FB7B0',blocks=12,bs=0.45,bc=GR,moss='#6F8048',seed=6,mist=0.5))
    CVS=[CV(c,350,az,e0,e1)]
    run('mist','kings-canyon-mist-falls','Mist Falls','Mist Falls and Road’s End in Kings Canyon National Park, California',p,R,
     {'1':(S0[0],S0[1],'AB'),'2':(BJ[0],BJ[1],'AB'),'A1':(cv[0],cv[1],'A'),'A2':(MF[0],MF[1],'A'),'B1':(kz[0],kz[1],'B'),'B2':(-131,-419,'B'),'C1':(-4645,-270,'C'),'C2':(-3600,-680,'C'),'C3':(-3933,-1476,'C')},
     [('1','AB','Road’s End','The paved road ends here, deep in Kings Canyon. Trails start just past the Road’s End Permit Station, where wilderness permits for overnight trips are issued. There is a restroom, but no other services.'),
      ('2','AB','Bubbs Creek junction and Bailey Bridge','About 2 miles in, the Paradise Valley Trail meets the Bubbs Creek Trail. For Mist Falls keep left. The loop turns right over the Bailey Bridge, a steel bridge across the South Fork just below where Bubbs Creek flows in.'),
      ('A1','A','Up the South Fork','After the junction the trail leaves the flat, open valley floor and climbs beside the river through the woods, with views up the granite walls of the canyon. The last mile gains about 600 feet.'),
      ('A2','A','Mist Falls','The South Fork of the Kings River pours down a wide slope of granite, about 45 feet high, and throws off the spray that gives the falls its name. The park warns that mist makes the rocks slippery: stay back from the edge and out of the water.'),
      ('B1','B','Kanawyer Loop Trail','Coming back on the south bank, the Kanawyer Loop Trail runs through cedar and pine forest, at times right beside the river.'),
      ('B2','B','Muir Rock','A big, flat granite boulder at the river’s edge, near the footbridge by Road’s End. The water is cold and fast here, and the park says drowning is the most common cause of death in Sequoia and Kings Canyon.'),
      ('C1','C','Zumwalt Meadow parking','The trailhead parking for Zumwalt Meadow is about 4.5 miles east of Cedar Grove Village, on the way to Road’s End.'),
      ('C2','C','Zumwalt Meadow','A green meadow along the South Fork of the Kings River, ringed by granite walls. In spring, snowmelt can flood the trail.'),
      ('C3','C','River by the meadow','The loop follows the river and crosses a field of big fallen boulders (talus) at the foot of the canyon wall.')],
     [dict(id='A',name='Mist Falls',short='Mist Falls',official=8.0,unit='round trip',route='Out and back',time='4–5 hr',level='Moderate',every=160,desc='From Road’s End along the Paradise Valley Trail: about 2 fairly flat, open miles to the Bubbs Creek junction, then up the South Fork through the woods, climbing about 600 feet in the last mile to the falls. Back the same way. Measured 7.7 mi on the map; the park and AllTrails list 8 mi.'),
      dict(id='B',name='Road’s End to the Bailey Bridge',short='Bailey Bridge',official=4.6,unit='loop',route='Loop',time='2–3 hr',level='Easy',every=120,desc='A nearly flat loop on both sides of the South Fork: out on the Paradise Valley Trail, across the river on the Bailey Bridge, and back on the Kanawyer Loop Trail past Muir Rock. AllTrails lists 4.6 mi.'),
      dict(id='C',name='Zumwalt Meadow Loop',short='Zumwalt Meadow',official=1.5,unit='loop',route='Loop',time='45 min–1 hr',level='Easy',every=50,desc='A short loop around a meadow by the river, partly on boardwalk and partly over a boulder field under the canyon wall. Measured 1.6 mi from the parking area; AllTrails lists 1.5 mi.')],
     G,80,1.2,99999,'conifer',[dict(id='sf',**p.creek(['77313843','76626667','76469105','77297051','76543782','77234229'],G,minor=False,every=140)),dict(id='bc',**p.creek(['76552976'],G,minor=True,every=150)),dict(id='cc',**p.creek(['76474737'],G,minor=True,every=150))],CL,CVS,
     cone(c,MF,500,340,160)+cone(c,(10300,5900),1000,420,220)+cone((10300,5900),(10500,4200),1700,260,200)+[(MF[0],MF[1],90),(BJ[0],BJ[1],70)]+along(R,'A',160,60)+along(R,'B',120,45)+along(R,'C',50,30),
     [sp('mariposa','Leichtlin’s mariposa lily','Calochortus leichtlinii','#FBF8F0','cup',[6,7,8],'The flower people record most here: three white petals with a yellow center and a dark spot at the base of each.',600),
      sp('snowplant','Snow plant','Sarcodes sanguinea','#D81E2E','spike',[5,6,7],'A rare sight: a bright red stalk with no green leaves that pushes up through the needles under the conifers. It lives off fungi in the soil, so please leave it be.',700),
      sp('kelleylily','Kelley’s lily','Lilium kelleyanum','#F08A1E','cup',[6,7,8],'Nodding orange lilies with small dark spots, in wet places along streams.',350),
      sp('columbine','Western columbine','Aquilegia formosa','#E0402A','star',[6,7,8],'Red and yellow flowers that hang down with long spurs. Hummingbirds visit them.',450),
      sp('monkeyflower','Scarlet monkeyflower','Erythranthe cardinalis','#D8262E','tube',[6,7,8,9],'Bright red flowers in wet spots right by the water.',300),
      sp('fuchsia','California fuchsia','Epilobium canum','#E8452A','tube',[8,9,10],'Red-orange trumpets on rocky slopes late in summer, when most other flowers are done.',700)],
     [('bear','B',0.55,1,420,'at'),('deer','C',0.35,1,260,'path'),('squirrel','B',0.3,-1,90,'at'),('quail','A',0.2,-1,80,'at'),('snake','C',0.75,1,60,'at'),('deer','B',0.6,-1,300,'at')],
     ['bear','deer','squirrel','quail','snake','steller'],
     dict(bear=('American black bear','The mammal people record most here. Kings Canyon is an active bear area: keep food and anything with a smell in the bear lockers, and give bears lots of room.'),deer=('Mule deer','Big ears and a black-tipped tail. Out most at dawn and dusk.'),squirrel=('Western gray squirrel','Silver-gray with a big bushy tail, busy in the oaks and pines.'),quail=('Mountain quail','A plump ground bird with a long, straight head plume. You often hear it calling before you see it.'),snake=('Western rattlesnake','Watch where you step and where you put your hands on warm rocks. Give it room and it will move off.'),steller=('Steller’s jay','The bird people record most here: dark blue with a black crest, loud and bold around picnic spots.')),
     dict(h2='A misty waterfall at the end of the road',p='Mist Falls is on the South Fork of the Kings River in Kings Canyon National Park, California, at the end of the Kings Canyon Scenic Byway past Cedar Grove. From Road’s End, trails follow the river between granite walls: up to the falls, across the Bailey Bridge, and around Zumwalt Meadow. Click anything on the trail for a quick note.',numbers='Numbered stops are shared by trails A and B; lettered stops belong to one trail. A2 is the falls.',wild_h='Wildlife at Road’s End',note='You can only drive to Cedar Grove and Road’s End while Highway 180 is open, usually from late April to mid-November. Kings Canyon is an active bear area: store food and scented things in the bear lockers. The river is cold and fast, and the park warns that drowning is the most common cause of death in Sequoia and Kings Canyon.'+NOTE),
     {'A':[('Mist Falls · NPS','https://www.nps.gov/thingstodo/mist-falls.htm'),('Mist Falls · AllTrails',AT+'california/mist-falls')],
      'B':[('Cedar Grove Trails · NPS','https://www.nps.gov/seki/planyourvisit/cgdayhikesum.htm'),('Road’s End to the Bailey Bridge · AllTrails',AT+'california/roads-end-to-the-bailey-bridge')],
      'C':[('Cedar Grove Trails · NPS','https://www.nps.gov/seki/planyourvisit/cgdayhikesum.htm'),('Zumwalt Meadow · AllTrails',AT+'california/zumwalt-meadow')]},
     {'all':0.0,'A':0.39,'B':0.0,'C':0.0},
     'Mist Falls in Kings Canyon National Park, California: the hike from Road’s End to the falls, the Bailey Bridge loop and Zumwalt Meadow as an interactive 3D map with stops, wildlife and wildflowers.',
     pal={"ground":"#E2E0D4","groundN":"#D8D5C6","rock":"#C8C5BB","rockDeep":"#ACA89E","ridge":"#EEEDE6","oak":"#5E7A4A","shrub":"#8E9A6E"})
    ground('kings-canyon-mist-falls'); tune('kings-canyon-mist-falls',{'A':2.2},[[c[0],c[1],420],[MF[0],MF[1],80]])
