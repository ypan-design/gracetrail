
import sys
_P='/home/user/claude/parks/'
_h=open(_P+'gtb_d16.py').read().split("AT_=AT")[0]
_h=_h.replace("_sp=json.load(open('/mnt/files/gtb_d16/sph16.json'))","_sp={}").replace("PICK=json.load(open('/mnt/files/gtb_d16/pick16.json'))","PICK={}")
exec(_h)
_J=json.load(open(_P+'ph1216pm.json')); KM={}
def photos(slug): return _J['sph'][slug]
def stop_ph(slug,stops):
    out={}
    for nm,ix in SPK[slug].items():
        sid=next(s['id'] for s in stops if s['name']==nm); out[sid]=[_J['pm'][slug][str(i)] for i in ix]
    return out
SPK={'minneopa':{'Upper falls':[11,13],'Lower falls overlook':[20,21,19]},
 'sweetcreek':{'Sweet Creek Falls':[3,4],'Upper viewpoint':[0],'Wagon Road Trailhead':[14],'Canyon rim':[13]},
 'mossglen':{'Moss Glen Falls overlook':[4,6,9],'Along the brook':[3]},
 'saltcreek':{'Salt Creek Falls overlook':[5,10],'Lower viewpoint':[11,6],'Base of Diamond Creek Falls':[0]},
 'naturalfalls':{'Falls overlook':[1,9,14],'Expansion bridge':[7],'Ghost Coon Trail':[6]}}
from gt_ground import patch as _gp
def cone(A,B,L,r0,r1,n=7):
    d=math.dist(A,B); ux,un=(B[0]-A[0])/d,(B[1]-A[1])/d
    return [(round(A[0]+ux*L*i/(n-1)),round(A[1]+un*L*i/(n-1)),round(r0+(r1-r0)*i/(n-1))) for i in range(n)]
def along(R,k,step,r): 
    o=[];last=None
    for x,n in R[k]['pts']:
        if last is None or math.dist(last,(x,n))>=step: last=(x,n); o.append((round(x),round(n),r))
    return o
def ground(folder):
    f=f'{SITE}/{folder}/index.html'; h=_gp(open(f).read()); assert h.count('/* gt-ground v1')==1 and 'dim.visible=!on' not in h; open(f,'w').write(h); print('ground ok',len(h))

if WH=='minneopa':
    p=Park('minneopa',44.14865,-94.09235); R={'A':route_xy(p,(86,-3),(475,15),(443,51),(718,23),(443,51),(475,15),(86,-3))}; Park.smooth_E(R['A'],7); p.describe(R['A'],'A'); G=(-352,1248,-448,560)
    RK=['#B89A72','#A5875F','#C9AE86','#8F7654']
    CL=CUR+"""
  // Minneopa Falls (photos): a low, wide upper falls over flat ledges, then the creek pours off a sandstone rim into a round, deep bowl
  curtainFall([360,52],[390,38],{w:70,e0:868,e1:850,n:11,bow:6,rim:1.2,off:15,rock:%s,st:[[-0.45,-0.45,0,0.5,0.52],[0.5,0.5,0,0.46,0.5]]});
  curtainFall([505,46],[533,48],{w:54,e0:864,e1:823,n:13,bow:12,rim:1.45,off:16,rock:%s,blocks:6,pool:46,st:[[0,0,0,0.94,1.0]]});
  // footbridge between the two falls, built in 1921
  {const a=G(475,15),b=G(443,51),y=Math.max(a.y,b.y)+0.35,th=-Math.atan2(b.z-a.z,b.x-a.x),L=Math.hypot(b.x-a.x,b.z-a.z)*1.25;const d=part(world,box,"#D9D2C4",(a.x+b.x)/2,y,(a.z+b.z)/2,L,0.14,0.5,1.04);rot(d,0,th,0);[-1,1].forEach(s=>{const m=part(world,box,"#C8BFAE",(a.x+b.x)/2+Math.sin(th)*0.24*s,y+0.3,(a.z+b.z)/2+Math.cos(th)*0.24*s,L,0.3,0.06,1.03);rot(m,0,th,0);});}
"""%(json.dumps(RK),json.dumps(RK))
    run('minneopa','minneopa-falls','Minneopa Falls','Minneopa Falls in Minneopa State Park near Mankato, Minnesota',p,R,
     {'A1':(86,-3,'A'),'A2':(443,51,'A'),'A3':(718,23,'A')},
     [('A1','A','Waterfall area parking','The waterfall side of the park is off County Road 69. The path is paved, and it’s only a few minutes to the water. You need a Minnesota state park vehicle permit.'),
      ('A2','A','Upper falls','The first drop is only about 10 feet, but it’s wide. The path crosses the creek on a bridge right between the two falls, so you can look at one and then turn around for the other.'),
      ('A3','A','Lower falls overlook','The bigger drop, about 39 feet, pours off a sandstone rim into a deep round bowl. Stay on the paved path behind the fence. The steps down to the creek were closed after a landslide in December 2023.')],
     [dict(id='A',name='Minneopa Falls Trail',short='Minneopa Falls',official=0.4,unit='round trip',route='Out and back',time='20–30 min',level='Easy',every=40,desc='A short paved walk past two waterfalls on the same creek, ending at an overlook above the gorge. Distance measured on the map to the overlook and back; AllTrails lists 0.5 mi for its version, which goes down to the creek.')],
     G,16,1.3,99999,'east',[dict(id='mc',**p.creek(['55666145'],G,minor=False,every=40))],CL,(),
     [(440,42,120),(380,44,70)]+cone((484,42),(512,44),330,90,130)+along(R,'A',45,40),
     [sp('bloodroot','Bloodroot','Sanguinaria canadensis','#FFFFFF','cup',[4],'One of the first flowers in spring, bright white, and it only lasts a few days. The root has red-orange juice, which is where the name comes from.'),
      sp('bluephlox','Blue phlox','Phlox divaricata','#A9B4EE','cup',[5,6],'Soft blue-purple flowers in the shade of the woods. They smell sweet if you get close.'),
      sp('bellflower','Tall bellflower','Campanulastrum americanum','#7C86E0','spike',[7,8],'Tall stems with flat, star-shaped blue flowers. People record it in this park more than almost any other plant.'),
      sp('bsusan','Black-eyed Susan','Rudbeckia hirta','#F6B92B','dome',[6,7,8,9],'Yellow petals around a dark brown center. Look for it in the sunny prairie parts.'),
      sp('jack','Jack-in-the-pulpit','Arisaema triphyllum','#8DAF62','tube',[4,5],'A green striped hood that folds over a little upright stalk, like a person standing in a pulpit.'),
      sp('columbine','Red columbine','Aquilegia canadensis','#D9463A','tube',[5,6],'Red and yellow flowers that hang upside down, often growing right out of rocky banks. Hummingbirds like it.')],
     [('turtle','A',0.22,-1,95,'at'),('squirrel','A',0.1,1,60,'at'),('deer','A',0.12,-1,220,'path')],
     ['deer','squirrel','turtle','eagle','cardinal'],
     {'deer':('White-tailed deer','Look for them at the edge of the woods early and late in the day.'),'squirrel':('American red squirrel','A small, loud, rusty-red squirrel. It scolds people from the trees.'),'turtle':('Common snapping turtle','A big turtle with a long tail and a strong bite. They live in the creek and the river. Never pick one up.'),'eagle':('Bald eagle','The park says they nest in the cottonwood trees along the Minnesota River.'),'cardinal':('Northern cardinal','The male is bright red all year, so he’s easy to spot in the snow.')},
     dict(h2='Water falling twice',p='Minneopa Falls is in Minneopa State Park, just outside Mankato, Minnesota. The name comes from the Dakota language and means “water falling twice,” because the creek drops over two waterfalls in a row. On the other side of the park there is a herd of bison you can see from your car. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A2 is the upper falls and A3 is the lower one.',wild_h='Wildlife in the park',note='Minneopa State Park (Minnesota DNR) is open 8 am to 10 pm and needs a vehicle permit. The steps and the creek level below the falls were closed after a landslide in 2023, so check the park’s page before you go and stay behind the fences. No swimming in Minneopa Creek. Dogs need a 6-foot leash.'+NOTE),
     {'A':[('Minneopa State Park · Minnesota DNR','https://www.dnr.state.mn.us/state-parks/minneopa/itinerary.html'),('Minneopa Falls Trail · AllTrails',AT+'minnesota/minneopa-falls-trail')]},{'all':1.25,'A':1.25},
     'Minneopa Falls near Mankato, Minnesota: the short paved trail past two waterfalls as an interactive 3D map with stops, wildlife and wildflowers.')
    ground('minneopa-falls')

if WH=='sweetcreek':
    p=Park('sweetcreek',43.94969,-123.9005); R={'A':route_xy(p,(73,174),(-178,-79),(-700,-1253),(-178,-79),(73,174)),'B':route_xy(p,(-90,-2980),(-928,-2312),(-816,-1181),(-928,-2312),(-90,-2980))}
    for q in R: Park.smooth_E(R[q],11); p.describe(R[q],q)
    G=(-1710,900,-3510,720); RK=['#5E6A3E','#6F7F45','#57503F','#746B55']
    CL=CUR+SF([-668,-1352],[-728,-1150],'w:34,e0:500,e1:424,ns:4,rim:2.1,rocks:2,sides:0.75,pool:60,ease:0.85,rock:%s'%json.dumps(RK))+"""
  // Sweet Creek Falls (photos): white chutes slipping between big mossy boulders into a dark pool
  {const r=rng(8);for(let i=0;i<34;i++){const t=r(),s=r()<0.5?-1:1,x=-668-60*t+s*(34+r()*42),n=-1352+202*t+s*(10+r()*10),q=G(x,n),k=0.35+r()*0.5;const m=part(world,ico,["#6F7F45","#5E6A3E","#7B735C","#8A9B55"][i%4],q.x,q.y+k*0.4,q.z,k*1.3,k*0.9,k,1.04);rot(m,r(),r()*3,r());}}
  // smaller cascades the catwalk passes on the way up
  [[[-316,-430],[-262,-240],362,338],[[-640,-1010],[-560,-850],424,396]].forEach(([a,b,e0,e1],i)=>stairFall(a,b,{w:24,e0:e0+14,e1:e1,ns:4,rim:1.8,sides:0.5,rock:["#5E6A3E","#6A6350"]}));
  // metal catwalk bolted to the canyon wall
  {const P=[[-196,-170],[-226,-246],[-257,-318],[-276,-410],[-296,-503]];for(let i=1;i<P.length;i++){const a=G(...P[i-1]),b=G(...P[i]),L=Math.hypot(a.x-b.x,a.z-b.z),th=-Math.atan2(b.z-a.z,b.x-a.x),y=(a.y+b.y)/2;[-1,1].forEach(s=>{const m=part(world,box,"#7C8A88",(a.x+b.x)/2+Math.sin(th)*0.22*s,y+0.55,(a.z+b.z)/2+Math.cos(th)*0.22*s,L,0.05,0.05,0);rot(m,0,th,Math.atan2(b.y-a.y,L));});part(world,box,"#7C8A88",b.x,b.y+0.28,b.z,0.05,0.6,0.5,0);}}
"""
    FS='https://www.fs.usda.gov/r06/siuslaw/recreation/trails/sweet-creek-falls-trail-1319'
    run('sweetcreek','sweet-creek-falls','Sweet Creek Falls','Sweet Creek Falls in the Siuslaw National Forest near Mapleton, Oregon',p,R,
     {'A1':(73,174,'A'),'A2':(-257,-318,'A'),'A3':(-673,-1151,'A'),'A4':(-700,-1253,'A'),'B1':(-90,-2980,'B'),'B2':(-928,-2312,'B'),'B3':(-816,-1181,'B')},
     [('A1','A','Sweet Creek Falls Trailhead','The second trailhead on Sweet Creek Road, and the one to use right now. The Homestead Trailhead, farther down the road, has been closed since a car damaged the boardwalk in 2025. No fee.'),
      ('A2','A','Catwalk','A metal walkway is bolted right to the canyon wall, with the creek rushing under you. Some dogs really don’t like walking on it.'),
      ('A3','A','Sweet Creek Falls','The biggest of the waterfalls here. It comes down in four steps, each 10 to 30 feet, between big mossy rocks.'),
      ('A4','A','Upper viewpoint','A short, steeper side trail climbs to a second look at the falls from above. The mossy rocks are slippery, so stay on the path.'),
      ('B1','B','Wagon Road Trailhead','Part of this trail follows an old wagon road. A sign tells the story of the Sweet family, who came from Illinois in 1845 with three yoke of oxen and settled here in 1879.'),
      ('B2','B','Canyon rim','The trail stays high on the side of the canyon, under Douglas-firs, alders and bigleaf maples, then drops toward the creek.'),
      ('B3','B','Falls from the other side','The end of the trail, across the water from Trail A. There is no bridge over Sweet Creek, so turn around here.')],
     [dict(id='A',name='Sweet Creek Falls Trail',short='Sweet Creek Falls',official=0.8,unit='round trip',route='Out and back',time='45 min–1 hr',level='Easy',every=70,desc='Up the canyon on a narrow path and a metal catwalk, past small cascades to the main falls. Back the same way.'),
      dict(id='B',name='Sweet Creek Falls from Wagon Road',short='Wagon Road',official=round(R['B']['mi'],1),unit='round trip',route='Out and back',time='45 min–1 hr',level='Easy',every=80,desc='A quieter way in, along an old wagon road on the other side of the canyon. Back the same way. Distance measured on the map; AllTrails lists 1.5 mi for its version.')],
     G,45,1.0,99999,'conifer',[dict(id='sc',**p.creek(['463933041'],G,minor=False,every=80))],CL,(),
     [(-690,-1330,110)]+cone((-668,-1352),(-728,-1150),700,130,220)+[(-290,-340,110),(-230,-250,90),(-600,-930,110)]+along(R,'A',110,70)+along(R,'B',110,60),
     [sp('fawnlily','Coast fawn lily','Erythronium revolutum','#E58FC0','tube',[3,4],'A pink lily that nods over spotted leaves. It only grows near the coast, and this canyon is a good place to find it.'),
      sp('trillium','Pacific trillium','Trillium ovatum','#FBF3F6','cup',[3,4],'Three leaves and three petals. The flower opens white and slowly turns pink and purple as it gets old.'),
      sp('salmonberry','Salmonberry','Rubus spectabilis','#E0459B','cup',[3,4,5],'Hot pink flowers on a thorny bush, then berries that look like salmon eggs.',450,[5,6]),
      sp('skunk','Western skunk cabbage','Lysichiton americanus','#F2D43A','cup',[3,4],'A bright yellow hood and the biggest leaves in the forest. It really does smell. People record it here more than any other plant.',200),
      sp('monkeyf','Coastal monkeyflower','Erythranthe dentata','#F5C92E','tube',[5,6,7],'Yellow flowers with red freckles that grow in the spray next to the water.',220)],
     [('elk','B',0.3,-1,420,'at'),('bobcat','A',0.25,1,380,'at'),('beaver','A',0.06,1,170,'at'),('elk','B',0.22,-1,520,'at')],
     ['elk','bobcat','beaver','swift'],
     {'elk':('Roosevelt elk','Really big deer that live in the Coast Range. Early morning is the best time to see them, and they need a lot of space.'),'bobcat':('Bobcat','A short-tailed wild cat about twice the size of a house cat. People do record them around here, but you’d have to be lucky.'),'beaver':('American beaver','They cut alders along the creek, mostly at night. Look for pointed stumps with teeth marks.'),'swift':('American dipper','A round gray bird that bobs up and down on wet rocks and walks underwater to find insects. Sweet Creek is perfect for it.')},
     dict(h2='Eleven waterfalls on one small creek',p='Sweet Creek runs through a mossy canyon in the Siuslaw National Forest, near Mapleton and Florence on the Oregon coast. The Forest Service counts eleven waterfalls along it. Rough-skinned newts like the wet trail too, so watch where you step. Click anything on the trail for a quick note.',numbers='Lettered stops belong to one trail: A3 is the third stop on Trail A.',wild_h='Wildlife in the canyon',note='Sweet Creek Falls Trail #1319, Siuslaw National Forest (USDA Forest Service). No fee. The Homestead Trailhead and the boardwalk next to it are closed, so start at the Sweet Creek Falls or Wagon Road trailhead and check the Forest Service alerts first. There is no drinking water. Dogs need a leash.'+NOTE),
     {'A':[('Sweet Creek Falls Trail · USDA Forest Service',FS),('Sweet Creek Falls · Eugene, Cascades & Coast','https://www.eugenecascadescoast.org/outdoor-adventures/natural-wonders/waterfalls/sweet-creek/')],'B':[('Sweet Creek Falls Trail · USDA Forest Service',FS),('Sweet Creek Falls via Wagon Road · AllTrails',AT+'oregon/sweet-creek-falls-via-wagon-road-trailhead')]},{'all':-2.7,'A':-2.75,'B':-2.5},
     'Sweet Creek Falls near Mapleton and Florence, Oregon: two short trails to the falls as an interactive 3D map with stops, wildlife and wildflowers.')
    ground('sweet-creek-falls')

if WH=='mossglen':
    p=Park('mossglen',44.4853,-72.6272); R={'A':route_xy(p,(-29,-12),(656,-920),(-29,-12))}; Park.smooth_E(R['A'],7); p.describe(R['A'],'A'); G=(-500,1516,-1812,400)
    RK=['#4A4B45','#5A5B53','#3F403B','#66665C','#56603F']
    CL="""
  // Moss Glen Falls (photos): white water zigzagging down a dark, narrow gorge, thin at the top and wider near the bottom
  veilFall([792,-1226],[590,-1030],{e0:1012,e1:884,w0:44,w1:130,nr:17,lift:0.55,pool:46,seed:9,rock:%s,st:[[0.1,-0.1,0.5,0.26],[-0.1,0.45,0.2,0.3],[0.0,-0.55,0.1,0.2]]});
  // boardwalk over the wet meadow
  {const P=[[78,-130],[110,-174],[142,-217],[121,-266],[100,-316],[122,-364],[145,-412]];for(let i=1;i<P.length;i++){const a=G(...P[i-1]),b=G(...P[i]),L=Math.hypot(a.x-b.x,a.z-b.z),m=part(world,box,"#B08A60",(a.x+b.x)/2,(a.y+b.y)/2+0.1,(a.z+b.z)/2,L*1.02,0.08,0.42,1.04);rot(m,0,-Math.atan2(b.z-a.z,b.x-a.x),0);}}
"""%json.dumps(RK)
    run('mossglen','moss-glen-falls','Moss Glen Falls','Moss Glen Falls in C.C. Putnam State Forest, Stowe, Vermont',p,R,
     {'A1':(-29,-12,'A'),'A2':(142,-217,'A'),'A3':(403,-757,'A'),'A4':(656,-920,'A')},
     [('A1','A','Moss Glen Falls parking','A small lot at a sharp bend in Moss Glen Falls Road. It’s free, and it fills up in summer and in leaf season.'),
      ('A2','A','Boardwalk','Wooden planks cross a wet meadow next to the brook. They keep your feet dry and keep people from squashing the plants.'),
      ('A3','A','Along the brook','Here the path splits. Staying low takes you toward the water. The way to the overlook goes left and up, and it’s short but steep, with a lot of roots.'),
      ('A4','A','Moss Glen Falls overlook','The brook drops 125 feet here in a few different jumps, first a straight drop, then a curve, then a wide fan. Many people call it the tallest waterfall in Vermont. The edge is steep, so hold on to little kids.')],
     [dict(id='A',name='Moss Glen Falls Trail',short='Moss Glen Falls',official=0.5,unit='round trip',route='Out and back',time='30–45 min',level='Moderate',every=55,desc='Flat boardwalk through a meadow, then a short, steep climb over roots to the overlook. Back the same way.')],
     G,28,1.0,99999,'east',[dict(id='mb',**p.creek(['296591603'],G,minor=False,every=55))],CL,(),
     cone((792,-1226),(590,-1030),640,90,170)+[(60,-250,110),(120,-380,90),(20,-100,90)]+along(R,'A',70,50),
     [sp('turtlehead','White turtlehead','Chelone glabra','#FBF6F0','spike',[8,9],'White flowers that look like a turtle poking its head out. Bees have to push their way in. People find a lot of it near here.',300),
      sp('jewelweed','Jewelweed','Impatiens capensis','#F08A2C','tube',[7,8,9],'Little orange trumpets with freckles, in wet spots. Touch a ripe seed pod and it pops.',260),
      sp('joepye','Spotted Joe-Pye weed','Eutrochium maculatum','#C77BA6','dome',[7,8,9],'Tall, dusty-pink flower heads in the wet meadow, covered in butterflies.',260),
      sp('bunchberry','Bunchberry','Cornus canadensis','#FBFAF2','cup',[5,6],'A tiny dogwood that only grows a few inches tall, with red berries later.',450,[7,8,9]),
      sp('ladyslipper','Pink lady’s slipper','Cypripedium acaule','#E58FB0','cup',[5,6],'An orchid with a puffy pink pouch. It takes years to bloom, so please don’t pick it.',500),
      sp('ghostpipe','Ghost pipe','Monotropa uniflora','#F5F3F0','tube',[7,8],'A plant that is completely white because it has no chlorophyll. It gets its food from fungi underground.',400)],
     [('deer','A',0.1,-1,210,'path'),('bear','A',0.33,1,420,'at'),('deer','A',0.28,-1,360,'at')],
     ['deer','bear','woodpecker'],
     {'deer':('White-tailed deer','They come out to the meadow edges early and late in the day.'),'bear':('Black bear','They live in these woods and usually leave when they hear people.'),'woodpecker':('Pileated woodpecker','A crow-sized woodpecker with a red crest that knocks big rectangular holes in old trees.')},
     dict(h2='A tall waterfall at the end of a very short walk',p='Moss Glen Falls is in C.C. Putnam State Forest, a few minutes from Stowe, Vermont. Careful, because Vermont has another Moss Glen Falls in Granville. Green frogs and red efts, the bright orange young of the eastern newt, are some of the animals people record here the most. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A4 is the overlook.',wild_h='Wildlife in the forest',note='Moss Glen Falls is in C.C. Putnam State Forest (Vermont Department of Forests, Parks and Recreation). Free. Leashed dogs are allowed. The boardwalk and roots are slippery when wet, and in winter people snowshoe here. A longer route keeps going on a snowmobile trail above the falls; it isn’t on this map.'+NOTE),
     {'A':[('Moss Glen Falls · Trail Finder','https://www.trailfinder.info/trails/trail/moss-glen-falls'),('Moss Glen Falls · New England Waterfalls','https://www.newenglandwaterfalls.com/vt-mossglenfalls-stowe.html'),('Moss Glen Falls · AllTrails',AT+'vermont/moss-glen-falls-2')]},{'all':-2.2,'A':-2.2},
     'Moss Glen Falls in Stowe, Vermont: the short trail to a 125-foot waterfall as an interactive 3D map with stops, wildlife and wildflowers.')
    ground('moss-glen-falls')

if WH=='saltcreek':
    p=Park('saltcreek',43.6120,-122.1276)
    R={'A':route_xy(p,(106,-280),(-146,274),(-256,342),(-131,181),(106,-280)),
       'B':route_xy(p,(106,-280),(-301,-628),(-1500,-600),(-4330,-1548),(-4537,-1610),(-4389,-1700),(-4330,-1548),(-4346,-3033),(-3015,-7124),(-4346,-3033),(-3000,-1250),(-1600,-1830),(-451,-701),(106,-280))}
    for q in R: Park.smooth_E(R[q],15); p.describe(R[q],q)
    G=(-6100,1700,-8700,2000); RK=['#8A8B84','#7A7B75','#9A9B93','#6E6F69']; MS=['#6E8F3F','#5F7F36','#6B6A58','#7E7C68']
    lk=[[round(v) for v in p.xy(q)] for q in p.WID['334266948']['p']][:-1]; le=round(p.elev(-900,-620)); print('lake',le)
    CL=CUR+"""
  // Salt Creek Falls (photos): one thick white column dropping straight off a gray basalt rim, with a bright green mossy mound beside the bottom
  {const r=rng(4);for(let i=0;i<26;i++){const a=r()*6.28,d=Math.sqrt(r())*150,x=-480+Math.cos(a)*d*0.8,n=60+Math.sin(a)*d,q=G(x,n),s=0.35+r()*0.35;part(world,ico,["#86B84A","#79AC42","#94C257"][i%%3],q.x,q.y+s*0.02,q.z,s*1.5,s*0.4,s*1.3,0);}}
  // Diamond Creek Falls (photo): a wide, lacy fan sliding down a steep mossy face
  veilFall([-4190,-1840],[-4350,-1650],{e0:4290,e1:4128,w0:90,w1:300,nr:12,lift:0.5,pool:60,seed:3,rock:%s,st:[[-0.2,-0.5,0.4,0.34],[0.25,0.45,0.35,0.36],[0,0.02,0.16,0.14]]});
  // Fall Creek Falls: the creek drops over a cliff below the Vivian Lake Trail
  curtainFall([-2915,-7110],[-2905,-7010],{w:190,e0:4950,e1:4790,n:11,bow:16,rim:1.25,rock:%s,st:[[-0.3,-0.35,0,0.5,0.56],[0.6,0.6,0,0.26,0.3]]});
  lakeAt(%s,%d);
"""%(json.dumps(MS),json.dumps(RK),json.dumps(lk),le)
    LMF=[dict(x0=-284,n0=-95,e0=4096,x1=-284,n1=40,e1=3783,w=62,wx=2.0,R=210,cols=17,arc=92,taper=0.1,out=0.4,rock=RK,moss='#6E8F4E')]
    W='https://www.fs.usda.gov/r06/willamette/recreation/trails/'
    run('saltcreek','salt-creek-falls','Salt Creek Falls','Salt Creek Falls, Diamond Creek Falls and Fall Creek Falls in the Willamette National Forest near Oakridge, Oregon',p,R,
     {'1':(106,-280,'AB'),'A1':(-131,181,'A'),'A2':(-256,342,'A'),'B1':(-301,-628,'B'),'B2':(-1181,-165,'B'),'B3':(-4330,-1548,'B'),'B4':(-4389,-1700,'B'),'B5':(-3015,-7124,'B')},
     [('1','AB','Salt Creek Falls parking','The observation site is off Highway 58, about 23 miles southeast of Oakridge. A $5 day-use fee or a recreation pass is required. It closes in winter, and then people walk in 0.4 mile from the sno-park.'),
      ('A1','A','Salt Creek Falls overlook','A railed viewpoint right across from the falls. The water drops 286 feet in one go, the second tallest single drop in Oregon. The first platform is wheelchair accessible.'),
      ('A2','A','Lower viewpoint','Stairs and switchbacks go partway down to a view straight at the falls. A sign here talks about the black swifts that nest behind the water. The path is steep and loose.'),
      ('B1','B','Footbridge','A bridge over Salt Creek, just above the falls. The loop starts on the other side.'),
      ('B2','B','Too Much Bear Lake','A small, quiet lake right by the trail, and probably the best lake name ever. The canyon viewpoint is just past it.'),
      ('B3','B','Diamond Creek Falls viewpoint','You can see the falls from up here. The side trail down to the bottom starts close by.'),
      ('B4','B','Base of Diamond Creek Falls','A steep log stairway and a footbridge take you to the bottom, where the water spreads out like lace over the mossy rock.'),
      ('B5','B','Fall Creek Falls','The Vivian Lake Trail keeps climbing beside Fall Creek to one more waterfall. This is the turnaround on this map.')],
     [dict(id='A',name='Salt Creek Falls Trail',short='Salt Creek Falls',official=0.7,unit='round trip',route='Out and back',time='30–45 min',level='Easy',every=60,desc='From the parking lot to the main overlook, then down stairs and switchbacks to a lower viewpoint. Back the same way.'),
      dict(id='B',name='Diamond Creek and Fall Creek Falls Loop',short='Three falls loop',official=round(R['B']['mi'],1),unit='loop',route='Loop with a spur',time='3–4 hr',level='Moderate',every=190,desc='Across the footbridge and along the canyon rim to Diamond Creek Falls, up the Vivian Lake Trail to Fall Creek Falls, then back on the other side of the loop. You can skip the climb to Fall Creek Falls and make it a lot shorter. Distance measured on the map; AllTrails lists 5.6 mi.')],
     G,100,1.0,99999,'conifer',[dict(id='sa',**p.creek(['199319218'],G,minor=False,every=150)),dict(id='fa',**p.creek(['1276167354','334329258'],G,minor=True,every=170)),dict(id='di',**p.creek(['563799780'],G,minor=True,every=170))],CL,LMF,
     cone((-284,-95),(-284,40),1500,260,420)+[(-480,60,200)]+cone((-4190,-1840),(-4350,-1650),1100,260,360)+cone((-2915,-7110),(-2905,-7010),1100,220,330)+along(R,'B',260,110)+[(a[0],a[1],130) for a in lk[::3]],
     [sp('rhodo','Pacific rhododendron','Rhododendron macrophyllum','#E77BB0','dome',[6,7],'Big pink flower bunches in the shade of the firs. People record it here more than any other plant, so June is a good month to come.',900),
      sp('bunchberryw','Western bunchberry','Cornus unalaschkensis','#FBFAF2','cup',[6,7],'A tiny dogwood, only a few inches tall, with red berries in late summer.',700,[8,9]),
      sp('beargrass','Beargrass','Xerophyllum tenax','#FBF7E6','yucca',[6,7],'Tall white torches over a clump of grassy leaves. It isn’t really a grass.',900),
      sp('coralroot','Pacific coralroot','Corallorhiza mertensiana','#B8476B','spike',[6,7],'A red-pink orchid with no green leaves. It gets its food from fungi in the soil.',700),
      sp('sugarstick','Sugarstick','Allotropa virgata','#E4536A','spike',[6,7],'Red and white stripes, exactly like a candy cane standing in the forest. It has no leaves to make food with, so it steals from fungi.',600),
      sp('twinflower','Twinflower','Linnaea borealis','#F4B6C6','tube',[6,7],'Pairs of tiny pink bells on one thin stem, trailing over moss and logs.',700)],
     [('squirrel','A',0.3,1,260,'at'),('squirrel','B',0.2,-1,300,'at'),('squirrel','B',0.8,1,300,'at')],
     ['squirrel','steller','nutcracker','swift'],
     {'squirrel':('Douglas’s squirrel','A small, bossy squirrel with an orange belly. It throws cones down from the tops of the firs.'),'steller':'A dark blue jay with a black pointy crest. Very loud, and interested in your lunch.','nutcracker':('Canada jay','A soft gray bird that follows hikers around. Please don’t feed it, even when it asks nicely.'),'swift':('Black swift','The special one. Black swifts build their nests on wet rock behind waterfalls, and they nest behind Salt Creek Falls. The chicks hatch in July.')},
     dict(h2='One giant waterfall, and two more if you keep walking',p='Salt Creek Falls is in the Willamette National Forest near Oakridge, Oregon. You can see it a minute from the car, but the loop goes on to Diamond Creek Falls and Fall Creek Falls too. Cascades frogs and western toads live around the lake, so look down sometimes. Click anything on the trail for a quick note.',numbers='Plain numbers are shared by both trails. Lettered stops belong to one trail.',wild_h='Wildlife near the falls',note='Salt Creek Falls Observation Site, Willamette National Forest (USDA Forest Service). Open sunrise to sunset, normally closed in winter. $5 per vehicle or a recreation pass. No drinking water. Mosquitoes are bad early in the season. Dogs need a leash. Please don’t climb down to the bottom of Salt Creek Falls.'+NOTE),
     {'A':[('Salt Creek Falls Trail · USDA Forest Service',W+'salt-creek-falls-trail-3673'),('Salt Creek Falls Trail · AllTrails',AT+'oregon/salt-creek-falls-trail')],'B':[('Diamond Creek Falls Trail · USDA Forest Service',W+'diamond-creek-falls-trail-3598'),('Salt Creek and Diamond Creek Falls Trail · AllTrails',AT+'oregon/salt-creek-diamond-creek-falls-trail')]},{'all':-2.8,'A':3.05,'B':-2.65},
     'Salt Creek Falls near Oakridge, Oregon: the overlook trail and the loop to Diamond Creek Falls and Fall Creek Falls as an interactive 3D map.')
    ground('salt-creek-falls')

if WH=='naturalfalls':
    p=Park('naturalfalls',36.1748,-94.6687); V=(247,-443); D=(34,-594)
    R={'A':route_xy(p,(425,-59),(344,-117),(212,-240),(268,-174),(314,-224),(348,-302),V,(-46,-522),V,(348,-302),(314,-224),(268,-174),(344,-117),(425,-59)),
       'B':route_xy(p,D,(-233,-794),(-171,-790),(300,-1282),(950,-1410),(966,-744),(859,-960),(716,-808),D),
       'C':route_xy(p,(-1144,-57),(-353,-797),(-1144,-57))}
    for q in R: Park.smooth_E(R[q],7); p.describe(R[q],q)
    G=(-1908,1908,-2052,756); RK=['#A98B68','#957857','#BC9E7A','#7F6849']
    lk=[[round(v) for v in p.xy(q)] for q in p.WID['1265875522']['p']][:-1]; le=968
    CL="""
  // Natural Falls, also called Dripping Springs (photos): a thin white column falling from a notch into a round turquoise pool, between mossy walls
  // railed wooden overlook deck
  {const q=G(212,-246),y=q.y+0.35;part(world,box,"#B08A60",q.x,y,q.z,1.5,0.12,1.2,1.04);[[-0.7,-0.55],[0.7,-0.55],[-0.7,0.55],[0.7,0.55]].forEach(([dx,dz])=>part(world,box,"#8C6A47",q.x+dx,y+0.3,q.z+dz,0.08,0.7,0.08,0));[[0,-0.55,1.45,0.06],[0,0.55,1.45,0.06],[0.7,0,0.06,1.1]].forEach(([dx,dz,w,d])=>part(world,box,"#A9825A",q.x+dx,y+0.6,q.z+dz,w,0.07,d,0));}
  // the long expansion bridge, rusty red steel trusses
  {const a=G(348,-302),b=G(247,-443);const y=Math.max(a.y,b.y)+0.25,th=-Math.atan2(b.z-a.z,b.x-a.x),L=Math.hypot(b.x-a.x,b.z-a.z);const d=part(world,box,"#B08A60",(a.x+b.x)/2,y,(a.z+b.z)/2,L,0.12,0.5,1.04);rot(d,0,th,0);[-1,1].forEach(s=>{const ox=Math.sin(th)*0.27*s,oz=Math.cos(th)*0.27*s;[0.12,0.75].forEach(h=>{const m=part(world,box,"#8C4A34",(a.x+b.x)/2+ox,y+h,(a.z+b.z)/2+oz,L,0.07,0.07,0);rot(m,0,th,0);});for(let i=0;i<=8;i++){const t=i/8;part(world,box,"#8C4A34",a.x+(b.x-a.x)*t+ox,y+0.43,a.z+(b.z-a.z)*t+oz,0.06,0.66,0.06,0);}});}
  lakeAt(%s,%d);
"""%(json.dumps(lk),le)
    CL=CL.replace('%%','%')
    LMF=[dict(x0=290,n0=-207,e0=1046,x1=258,n1=-248,e1=972,w=10,wx=2.4,R=44,cols=15,arc=100,taper=0.1,out=0.42,rock=RK,moss='#7FA04E')]
    PDF='https://d1pk12b7bb81je.cloudfront.net/okdataengine/appmedia/documents/5/5954/Trail%20Description.pdf'; TO='https://www.travelok.com/state-parks/natural-falls-state-park'
    bm=round(R['B']['mi'],1); cm=round(R['C']['mi'],1); am=round(R['A']['mi'],1)
    run('naturalfalls','natural-falls','Natural Falls','Natural Falls State Park near Colcord, Oklahoma',p,R,
     {'A1':(425,-59,'A'),'A2':(212,-240,'A'),'A3':(300,-370,'A'),'A4':(-46,-522,'A'),'B1':(34,-594,'B'),'B2':(-233,-794,'B'),'B3':(300,-1282,'B'),'B4':(950,-1410,'B'),'C1':(-1144,-57,'C'),'C2':(-850,-1390,'C'),'C3':(-353,-797,'C')},
     [('A1','A','Dripping Springs trailhead','The trail starts by the parking lot and the garden. The first part is concrete and goes down to the overlook.'),
      ('A2','A','Falls overlook','A railed platform above the 77-foot waterfall, and you can get here in a wheelchair. From here, 47 steps go down to a deck with benches at the bottom. Swimming isn’t allowed.'),
      ('A3','A','Expansion bridge','A long footbridge high over the stream, just below the falls. Look back for a different view of the little canyon.'),
      ('A4','A','Bluffs above the stream','The trail keeps going along the bluffs toward the small lake. This is the turnaround on this map.'),
      ('B1','B','Ghost Coon Trail','The trail starts in the woods past the bridge. It goes from forest to stream bank to open prairie, all in about a mile.'),
      ('B2','B','Lake viewpoint','A lookout over the small lake behind the dam, where people fish (you have to let them go).'),
      ('B3','B','Into the prairie','The trees end and the trail follows the edge of an open field.'),
      ('B4','B','Far corner','The farthest point from the falls. The trail turns north here and heads back past a pond.'),
      ('C1','C','Fox Den trailhead','The path starts at the edge of the campground, between the tent sites and the RV sites.'),
      ('C2','C','Down the hollow','The trail drops toward the stream. The park says there’s a rock overhang and a small cavern down here, and it rates this trail difficult.'),
      ('C3','C','Below the dam','The bottom of the trail, next to the stream that comes from the falls.')],
     [dict(id='A',name='Dripping Springs Trail',short='Dripping Springs',official=am,unit='round trip',route='Out and back',time='30–45 min',level='Easy',every=45,desc='The falls trail: down to the overlook, around the top of the falls on a boardwalk and over the long bridge. Back the same way. Distance measured on the map; the park lists half a mile and AllTrails lists 0.7 mi for its version.'),
      dict(id='B',name='Ghost Coon Trail',short='Ghost Coon',official=bm,unit='loop',route='Loop',time='45 min–1 hr',level='Moderate',every=70,desc='A loop through woods and prairie on the far side of the falls. You get to it from the expansion bridge on Trail A. Distance measured on the map; the park lists 1.3 mi with the connecting trails.'),
      dict(id='C',name='Fox Den Trail',short='Fox Den',official=cm,unit='round trip',route='Out and back',time='45 min–1 hr',level='Moderate',every=70,desc='From the campground down into a rocky hollow by the stream, then back up. The map shows the main path; the park lists 1.5 mi with its side branches.')],
     G,36,1.5,99999,'east',[dict(id='ds',**p.creek(['1265875257'],G,minor=False,every=70))],CL,LMF,
     cone((304,-192),(268,-238),420,110,170)+[(300,-370,110)]+along(R,'A',60,55)+along(R,'B',100,50)+along(R,'C',100,50)+[(a[0],a[1],90) for a in lk[::4]],
     [sp('jewelweed','Jewelweed','Impatiens capensis','#F08A2C','tube',[6,7,8,9],'Little orange trumpets with freckles that grow in the spray by the falls. Ripe seed pods pop when you touch them. People record it here more than any other plant.',350),
      sp('columbine','Red columbine','Aquilegia canadensis','#D9463A','tube',[4,5],'Red and yellow flowers that hang upside down from the rocky walls.',350),
      sp('mayapple','Mayapple','Podophyllum peltatum','#FBF8EE','dome',[4,5],'Umbrella leaves that cover the forest floor in spring. The single white flower hides underneath.'),
      sp('whydrangea','Wild hydrangea','Hydrangea arborescens','#F7F4E4','dome',[5,6,7],'A shrub with flat, lacy white flower heads on the shady bluffs.'),
      sp('dogwood','Flowering dogwood','Cornus florida','#FBF7F0','cup',[4],'A small tree covered in big white petals before its leaves come out.',600),
      sp('passion','Purple passionflower','Passiflora incarnata','#A98BE0','cup',[6,7,8],'A vine with a wild, fringed purple flower. It’s the state wildflower of Tennessee, but it grows in Oklahoma too.',700)],
     [('turtle','B',0.2,1,120,'at'),('armadillo','B',0.35,-1,200,'at'),('snake','A',0.5,1,90,'at'),('marmot','C',0.12,1,170,'at'),('armadillo','C',0.4,-1,200,'at')],
     ['turtle','armadillo','snake','marmot','cardinal'],
     {'turtle':('Pond slider','A turtle with a red or yellow stripe on its head. They pile up on logs by the lake to get warm.'),'armadillo':('Armadillo','It looks like it’s wearing armor. They dig around for bugs, mostly at night.'),'snake':('Common watersnake','A brown banded snake that swims and eats fish. It isn’t venomous, but it will bite if you grab it.'),'marmot':('Groundhog','A chubby brown digger that whistles when it gets nervous.'),'cardinal':('Northern cardinal','The male is bright red all year round.')},
     dict(h2='A 77-foot waterfall hiding in the Oklahoma woods',p='Natural Falls State Park is near Colcord in the northeast corner of Oklahoma, almost in Arkansas. People also call the waterfall Dripping Springs. Part of the 1974 movie Where the Red Fern Grows was filmed here. The animal people record here the most is the western slimy salamander, which is a great name. Click anything on the trail for a quick note.',numbers='Lettered stops belong to one trail: A2 is the waterfall overlook.',wild_h='Wildlife in the park',note='Natural Falls State Park (Oklahoma State Parks) is open dawn to dusk every day. Parking passes can be bought online. No swimming. Dogs need a leash. The steps to the bottom of the falls get slippery.'+NOTE),
     {'A':[('Natural Falls State Park · TravelOK',TO),('Trail descriptions · Natural Falls State Park',PDF),('Dripping Springs Trail · AllTrails',AT+'oklahoma/dripping-springs-trail')],'B':[('Trail descriptions · Natural Falls State Park',PDF),('Ghost Coon Trail · AllTrails',AT+'oklahoma/ghost-coon-trail')],'C':[('Trail descriptions · Natural Falls State Park',PDF),('Fox Den Trail · AllTrails',AT+'oklahoma/fox-den-trail')]},{'all':-0.6,'A':-0.62,'B':-0.3,'C':-0.6},
     'Natural Falls State Park near Colcord, Oklahoma: three trails around a 77-foot waterfall as an interactive 3D map with stops, wildlife and wildflowers.')
    ground('natural-falls')
