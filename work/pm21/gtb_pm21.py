import sys,json,math
_P='/home/user/claude/parks/'
_q=open(_P+'gtb_f18pm.py').read().split("if WH=='kilgore':")[0]
exec(_q)
_G=json.load(open('/mnt/files/gtb/pm21ph.json'))
for _k,_v in _G['sph'].items(): _J['sph'][_k]=_v
for _k,_v in _G['pm'].items(): _J['pm'][_k]=_v

SPK.update({'elbert':{'Mount Elbert summit':['2','3'],'The northeast ridge':['0'],'Above the trees':['1']}})
_fin=finalize
def finalize(folder,cfg,*a,**k):
    cfg['treeline_ft']=11800
    return _fin(folder,cfg,*a,**k)
if WH=='elbert':
    p=Park('elbert',39.15166,-106.41234)
    TH=(0,0); SU=(-9298,-12332)
    R={'A':route_xy(p,TH,SU,TH)}
    for q in R: Park.smooth_E(R[q],9); p.describe(R[q],q)
    R0=route_xy(p,TH,SU); JN=p.at_mile(R0,1.17)[0]; TL=p.at_mile(R0,2.8)[0]; RG=p.at_mile(R0,3.9)[0]
    if len(sys.argv)>2 and sys.argv[2]=='dry': sys.exit(0)
    G=(-11300,2800,-13900,1300)
    run('elbert','mount-elbert','Mount Elbert','Mount Elbert by the North Mount Elbert Trail in San Isabel National Forest, Colorado',p,R,
     {'A1':(TH[0],TH[1],'A'),'A2':(JN[0],JN[1],'A'),'A3':(TL[0],TL[1],'A'),'A4':(RG[0],RG[1],'A'),'A5':(SU[0],SU[1],'A')},
     [('A1','A','North Mount Elbert Trailhead','The trailhead is on Halfmoon Road (Forest Road 110), just past Elbert Creek Campground, southwest of Leadville. The hike starts south on the Colorado Trail into the forest.'),
      ('A2','A','North Mount Elbert Trail junction','The route turns right off the Colorado Trail onto the North Mount Elbert Trail, #1484, and starts to climb in earnest.'),
      ('A3','A','Above the trees','Around here the spruce and fir forest ends and the trail climbs onto open tundra. Storms build fast on summer afternoons, and there is no shelter above this point.'),
      ('A4','A','The northeast ridge','The trail follows the long ridge toward the top. A few bumps on the ridge look like the summit before you reach the real one.'),
      ('A5','A','Mount Elbert summit','At 14,433 feet, Mount Elbert is the highest peak in Colorado and the second highest in the lower 48 states. The Sawatch Range spreads out in every direction.')],
     [dict(id='A',name='North Mount Elbert Trail',short='Mount Elbert',official=10.0,unit='round trip',route='Out and back',time='7–9 hr',level='Strenuous',every=160,desc='From Halfmoon Road south on the Colorado Trail, then up the North Mount Elbert Trail through the forest, above treeline and along the northeast ridge to the summit. Back the same way. The Forest Service lists the North Elbert Trail itself as 4.3 miles; AllTrails lists 10 mi round trip with about 4,460 feet of climbing, and it measures 9.7 mi on the map.')],
     G,100,1.0,99999,'conifer',[],KIT2,[],
     along(R,'A',150,55),
     [sp('springbeauty','Alpine springbeauty','Claytonia megarhiza','#F3E6EE','star',[6,7,8],'The flower people record most up here: a rosette of thick leaves on the rocks, with small white to pink flowers.',600),
      sp('rossavens','Ross’ avens','Geum rossii','#F2C21B','cup',[6,7,8],'Bright yellow cups on a low mat of leaves that turn red in fall.',700),
      sp('forgetmenot','Pale alpine forget-me-not','Eritrichium argenteum','#5E8FE0','dome',[6,7],'Tiny sky-blue flowers on a fuzzy cushion, hugging the ground in the wind.',600),
      sp('alpsun','Alpine sunflower','Hymenoxys grandiflora','#F4B32A','star',[6,7,8],'Big yellow flower heads on short, woolly stems, all facing east. Also called old-man-of-the-mountain.',800),
      sp('campion','Moss campion','Silene acaulis','#E07AB0','dome',[6,7,8],'A tight cushion of tiny leaves covered in small pink flowers. A cushion can take many years to grow, so please step around it.',600)],
     [('chipmunk','A',0.1,1,70,'at'),('deer','A',0.22,-1,300,'path'),('marmot','A',0.32,1,110,'at'),('pika','A',0.54,-1,90,'at'),('goat','A',0.44,1,520,'at'),('marmot','A',0.62,-1,110,'at')],
     ['marmot','pika','chipmunk','goat','deer','nutcracker','ptarmigan'],
     dict(marmot=('Yellow-bellied marmot','The mammal people record most here: a big, chunky rodent that suns itself on boulders and whistles when worried.'),pika=('American pika','A tiny round relative of rabbits that lives in rock piles and squeaks loudly.'),chipmunk=('Golden-mantled ground squirrel','Like a big chipmunk without stripes on its face. Please don’t feed it.'),goat=('Mountain goat','People sometimes see them on the high slopes. Give them lots of room.'),deer=('Mule deer','Big ears and a black-tipped tail, most often in the forest at dawn and dusk.'),nutcracker=('Canada jay','The bird people record most here: soft gray and very curious. Please don’t feed it.'),ptarmigan=('White-tailed ptarmigan','A grouse of the tundra that turns white in winter and mottled brown in summer, so it is very hard to spot.')),
     dict(h2='The top of Colorado',p='Mount Elbert is the highest peak in Colorado, in the Sawatch Range southwest of Leadville. The North Mount Elbert Trail is its standard route: through the forest, above treeline, and up a long ridge to the summit. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A5 is the summit.',wild_h='Wildlife above treeline',note='Mount Elbert is in San Isabel National Forest (Leadville Ranger District). In summer 2026 the Willow Fire closed the Mount Elbert trails; the North Mount Elbert Trail and Halfmoon Road reopened on August 20, 2026. Check the Forest Service alerts before you go. Start early to be off the summit before afternoon thunderstorms, and expect snow on the trail from fall to early summer.'+NOTE),
     {'A':[('Mount Elbert (Fourteener) · USDA Forest Service','https://www.fs.usda.gov/r02/psicc/recreation/mount-elbert-fourteener'),('North Mount Elbert Trail · AllTrails',AT+'colorado/north-mount-elbert-trail--3')]},
     {'all':0.0,'A':0.0},
     'Mount Elbert in San Isabel National Forest, Colorado: the North Mount Elbert Trail to the 14,433-foot summit, the highest point in Colorado, as an interactive 3D map with stops, wildlife and wildflowers.',
     pal={"ground":"#E3DFD0","groundN":"#D9D4C2","rock":"#CDC8BA","rockDeep":"#B1AB9C","ridge":"#EFECE3","oak":"#5E7A4A","shrub":"#8E9A6E"})
    ground('mount-elbert')
