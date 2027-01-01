
import sys,json,math,os
exec(open('/home/user/claude/parks/gtb_m23h.py').read())
_g=json.load(open('/home/user/gtb/mtrose/ph_mtrose_final.json')); _J['sph']['mtrose']=_g['sph']; _J['pm']['mtrose']=_g['pm']
SPK['mtrose']={'Mount Rose Summit Trailhead':['64'],'Lake Tahoe view':['72'],'First look at Mount Rose':['101'],'Galena Falls':['gf'],'Above the trees':['0'],'Mount Rose summit':['6','81']}
_TL23['mtrose']=10100
for _k,_n,_c in [('marmot','Yellow-bellied marmot','#8A6A3E'),('nutcracker',"Clark's nutcracker",'#8C8C88'),('chickadee','Mountain chickadee','#5E6268'),('frog','Sierran treefrog','#6E9A4A'),('squirrel','Golden-mantled ground squirrel','#A07A4E'),('bear','American black bear','#3A2E26')]:
    _mk.WILD_LIB.setdefault(_k,_k+':{name:"%s",color:"'+_c+'",sum:"%s"}'); _mk.WILD_DEFAULT.setdefault(_k,(_n,''))
if WH=='mtrose':
    p=Park('mtrose',39.328,-119.908)
    TH=(2982,-5405); S=(-2803,5755); GF=(-5104,-707)
    R={'A':route_xy(p,TH,S,TH)}
    for q in R: Park.smooth_E(R[q],9); p.describe(R[q],q)
    G=bounds(R,3000); print('bounds',G)
    A_=R['A']
    def at(mi): return tuple(p.at_mile(A_,mi)[0])
    L2=at(0.3); L3=at(1.7); L5=at(4.45)
    print('stops',L2,L3,L5,[p.mile_of(A_,*q) for q in (TH,L2,L3,GF,L5,S)])
    if DRY: sys.exit(0)
    import fauna as _fa
    _fa.TREE_RULES['mr']='if(e>10150){type=null;}\n    else if(e>9700){type=tr()<.55?"conifer":null;p=0.10;}\n    else if(g>1.2)type=null;\n    else{type="conifer";p=0.26+cl*.2;}'
    RK=["#8A4B3A","#A0603F","#7A7470","#8E8A84","#6E3F33","#9A948C"]; DK=["#4A4744","#5C5955","#3F3D3B","#6B6763","#53504C"]
    GX,GN=-5120,-662
    SX,SN=S
    CL=KIT2+"""
  // Galena Falls (photo, Ken Lund): a narrow white cascade tumbling down a slope of broken red-brown and gray volcanic rock into a willow meadow; drawn about 2.5x life size
"""+LF([GX,GN],210,270,62,dict(e0=9200,e1=9045,nc=19,jit=0.25,taper=0.15,tj=0.5,mf=0,L=[[0,0.24,1.0,RK,44,13],[0.18,0.44,0.86,RK,44,15],[0.38,0.64,0.72,DK+RK,44,15],[0.58,0.84,0.58,RK,44,13],[0.78,1,0.45,DK,44,11]],st=[[0,14,32,112,8],[-9,6,12,84,-6]],pool=0.3,pf=0.16,pc='#8FC8CC',blocks=0,seed=11,mist=0.25))+"""
  // talus of broken volcanic rock around the cascade
  {const r=rng(27),rk=%s;for(let i=0;i<120;i++){const a=(270+(r()*2-1)*80)*Math.PI/180,d=210*(0.35+r()*0.95),x=%d+Math.sin(a)*d,n=%d+Math.cos(a)*d,q=G(x,n),s=(0.4+r()*0.9)*S*11;const m=part(world,ico,rk[i%%rk.length],q.x,q.y+s*0.25,q.z,s*1.3,s*0.8,s*1.1,1.04);rot(m,r(),r()*3,r());}}
"""%(json.dumps(RK+DK),GX,GN)+"""
  // willow meadow below the falls
  {const r=rng(14);for(let i=0;i<90;i++){const a=r()*6.283,d=Math.sqrt(r())*260,x=%d+150+Math.sin(a)*d,n=%d+Math.cos(a)*d*1.2,q=G(x,n),s=(0.6+r()*0.6)*S*14;part(world,ico,["#7FA35A","#8DB066","#6F944E"][i%%3],q.x,q.y+s*0.4,q.z,s*1.6,s*1.0,s*1.6,1.03);}}
  // Mount Rose summit (photos): a broad cap of dark, broken volcanic rock; rocks drawn larger than life
  {const r=rng(21),rk=%s,SX=%d,SN=%d;for(let i=0;i<170;i++){const a=r()*6.283,d=Math.sqrt(r())*480,x=SX+Math.sin(a)*d,n=SN+Math.cos(a)*d,q=G(x,n),s=(0.6+r()*1.3)*S*30;part(world,ico,rk[i%%5],q.x,q.y+s*0.2,q.z,s*(1+r()*.6),s*(0.45+r()*.4),s*(1+r()*.5),1.04);}}
"""%(GX,GN,json.dumps(DK),SX,SN)
    AT_MR=AT+'nevada/mount-rose-trail'
    FS1='https://fs.usda.gov/r05/laketahoebasin/recreation/mt-rose-wilderness'; FS2='https://www.fs.usda.gov/wildflowers/regions/intermountain/MtRoseMeadows/index.shtml'
    run('mtrose','mount-rose','Mount Rose','Mount Rose, the 10,776-foot summit between Reno and Lake Tahoe in the Mount Rose Wilderness, Nevada',p,R,
     {'A1':(TH[0],TH[1],'A'),'A2':(round(L2[0]),round(L2[1]),'A'),'A3':(round(L3[0]),round(L3[1]),'A'),'A4':(GF[0],GF[1],'A'),'A5':(round(L5[0]),round(L5[1]),'A'),'A6':(SX,SN,'A')},
     [('A1','A','Mount Rose Summit Trailhead','The trail starts at the Mount Rose Highway summit rest area on Nevada State Route 431, between Reno and Incline Village. There are restrooms and a big Tahoe Rim Trail map board.'),
      ('A2','A','Lake Tahoe view','In the first half mile the trail climbs a little above the highway, and Lake Tahoe opens up to the southwest, with Tahoe Meadows below.'),
      ('A3','A','First look at Mount Rose','Between the lodgepole pines and mountain hemlocks you can see where you are going: the bare, rounded top of Mount Rose across the Galena Creek valley.'),
      ('A4','A','Galena Falls','Galena Creek spills down a slope of broken red and gray volcanic rock into a green meadow of willows. Past the falls, the summit trail leaves the Tahoe Rim Trail and crosses small streams that can run even in summer.'),
      ('A5','A','Above the trees','The trees get shorter and fewer as the trail climbs the open, rocky slope toward the top. There is no shade from here on, and it is often windy.'),
      ('A6','A','Mount Rose summit','At 10,776 feet, the top is a wide pile of dark, broken rock. On a clear day you can see Lake Tahoe on one side and Reno and the valleys on the other.')],
     [dict(id='A',name='Mount Rose Trail',short='Mount Rose summit',official=round(R['A']['mi'],1),unit='round trip',route='Out and back',time='6–7 hr',level='Hard',every=90,desc='From the Mount Rose Summit trailhead on the highway, the trail follows the Tahoe Rim Trail through open forest with views back to Lake Tahoe, reaches the meadow at Galena Falls, then leaves the Rim Trail and climbs about 1,700 feet in the last 2.5 miles, above the trees to the rocky summit. Back the same way. The Forest Service calls it a strenuous 12-mile round trip and AllTrails lists 11 mi; the route on this map measures %.1f mi.'%R['A']['mi'])],
     G,82,1.0,99999,'mr',[dict(id='gc',**p.creek(['42059375'],G,minor=False,every=120))],CL,(),
     [(GX,GN,260),(GX-120,GN,160),(SX,SN,560)],
     [sp('roseb','Mount Rose buckwheat','Eriogonum rosense','#F4C430','dome',[7,8],'A tiny, low cushion of woolly gray leaves with little yellow flower heads, on high rocky ground. It is named after Mount Rose.',420),
      sp('columbine','Crimson columbine','Aquilegia formosa','#E0522F','tube',[6,7,8],'Red and yellow nodding flowers by the creeks and in the wet meadow at the falls. Hummingbirds love them.',400),
      sp('monkey','Primrose monkeyflower','Erythranthe primuloides','#F5D22E','tube',[6,7,8],'Small yellow flowers, often with tiny red dots, in wet meadows and seeps.',380),
      sp('mulesears','Woolly mule’s ears','Wyethia mollis','#F3C21B','star',[6,7],'Big fuzzy gray-green leaves and large yellow daisies on the open slopes in early summer.',450),
      sp('buckwheat','Sulphur buckwheat','Eriogonum umbellatum','#F2D13A','dome',[6,7,8],'Round clusters of tiny yellow flowers on dry, rocky ground.',420),
      sp('wallflower','Western wallflower','Erysimum capitatum','#F2A431','dome',[5,6,7,8],'Bright yellow-orange clusters of four-petaled flowers on dry slopes.',420)],
     [('marmot','A',0.42,1,140,'at'),('squirrel','A',0.06,1,90,'at'),('bear','A',0.16,-1,420,'path'),('squirrel','A',0.3,-1,120,'at'),('marmot','A',0.445,-1,300,'at')],
     ['marmot','squirrel','bear','nutcracker','chickadee','junco','frog'],
     dict(marmot=('Yellow-bellied marmot','A big, chunky rodent that suns itself on the rocks up high and whistles when it sees you.'),squirrel=('Golden-mantled ground squirrel','Looks like a big chipmunk, but with no stripes on its face. Often sitting on rocks and logs by the trail. Please don’t feed it.'),bear=('American black bear','Black bears live in these forests, and many of them are brown or cinnamon. Keep your food packed away.'),nutcracker=('Clark’s nutcracker','A gray bird with black and white wings and a loud, scratchy call. It buries pine seeds in fall and finds most of them again later.'),chickadee=('Mountain chickadee','A tiny gray bird with a white eyebrow, calling from the pines.'),junco=('Dark-eyed junco','A small gray bird that flashes white tail feathers when it flies up from the trail.'),frog=('Sierran treefrog','A tiny green or brown frog of wet meadows, like the one at Galena Falls.')),
     dict(h2='The big climb between Lake Tahoe and Reno',p='Mount Rose rises in the Mount Rose Wilderness, with Lake Tahoe on one side and Reno on the other. The trail starts high, at the highway summit, passes Galena Falls, and climbs to a bare summit with views of both. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A4 is Galena Falls and A6 is the summit.',wild_h='Wildlife on Mount Rose',note='Mount Rose is on the Humboldt-Toiyabe National Forest (Carson Ranger District, 775-882-2766), and the upper trail is in the Mount Rose Wilderness, where bikes and other wheeled carts are not allowed and groups are limited to 15 people. There is no drinking water on the trail. In winter and spring the trail is under snow, so call the Carson Ranger District about conditions before you go, and carry layers: it is much colder and windier on top.'+NOTE),
     {'A':[('Mount Rose Wilderness · USDA Forest Service',FS1),('Mt. Rose Meadows · USDA Forest Service',FS2),('Mount Rose Peak Trail · AllTrails',AT_MR)]},
     {'all':0.0,'A':1.57},
     'Mount Rose, Nevada: the Mount Rose Trail past Galena Falls to the 10,776-foot summit between Reno and Lake Tahoe, as an interactive 3D map with stops, wildlife and wildflowers.')
    ground('mount-rose')
