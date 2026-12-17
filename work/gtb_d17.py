
import sys
_P='/home/user/claude/parks/'
_h=open(_P+'gtb_d16.py').read().split("AT_=AT")[0]
_h=_h.replace("_sp=json.load(open('/mnt/files/gtb_d16/sph16.json'))","_sp={}").replace("PICK=json.load(open('/mnt/files/gtb_d16/pick16.json'))","PICK={}")
exec(_h)
from gt_ground import patch as _gp
_J=json.load(open(_P+'ph17.json')); KM={}
FALLJS=FALLJS.replace('LMFALLS.forEach(o=>{const r=cliffFall','LMFALLS.forEach(o=>{if(o.nd)return;const r=cliffFall'); assert 'o.nd' in FALLJS
def photos(slug): return _J['sph'][slug]
SPK={'adams':{'East Inlet Trailhead':[41],'Stone steps':[38],'Adams Falls':[20,21,18],'East Inlet':[30]},
 'glenellis':{'Top of the falls':[8,10],'Glen Ellis Falls':[18,6,11]},
 'hedgecreek':{'Hedge Creek Falls':[2]},
 'battlecreek':{'Battle Creek Trailhead':[14],'Battle Creek Falls':[16,13,5]},
 'noccalula':{'Falls overlook and statue':[11,8,1],'Behind the falls':[0,10]},
 'blackwater':{'Blackwater Falls':['f1','f2','f3','amber','autumn'],'Falls parking and trading post':['boardwalk'],'Elakala Falls':['elk','e0','rocks'],'Gentle Trail overlook':['overlook1']}}
def stop_ph(slug,stops):
    out={}
    for nm,ix in SPK[slug].items():
        sid=next(s['id'] for s in stops if s['name']==nm); out[sid]=[_J['pm'][slug][str(i)] for i in ix]
    return out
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
def CV(c,R,az,e0,e1):
    a=math.radians(az); return dict(x0=round(c[0]+R*.9*math.sin(a),1),n0=round(c[1]+R*.9*math.cos(a),1),e0=e0,x1=c[0],n1=c[1],e1=e1,w=10,R=R,nd=1)
LEDGE="""
  /* ledgeFall (2026-12-17): a curved cliff built in layers around a plunge pool. c pool centre, R wall radius ft, az compass bearing from pool to lip.
     o.L layers [top fraction, bottom fraction, radius factor, colours, depth ft]; o.st strands [bearing offset deg, top width, foot width, throw ft, drift deg] */
  function ledgeFall(c,R,az,arc,o){const D=Math.PI/180,yT=Wv(c[0],c[1],o.e0).y,yB=Wv(c[0],c[1],o.e1).y,r=rng(o.seed||7),H=yT-yB,NC=o.nc||15,P=(rr,a)=>Wv(c[0]+rr*Math.sin(a),c[1]+rr*Math.cos(a),o.e1);
   o.L.forEach((l,li)=>{const n=l[5]||NC;for(let i=0;i<n;i++){const f=i/(n-1)*2-1,a=(az+f*arc)*D,ff=Math.abs(f),tp=(o.taper||0)*ff*ff*H,j=(o.jit==null?0.05:o.jit),rr=R*l[2]*(1+(r()-.5)*j)+l[4]/2,p=P(rr,a);
     let y1=yT-l[0]*H-tp*(1-l[0])+(r()-.5)*(li?0.08:(o.tj||0.08)),y0=yT-l[1]*H-tp*(1-l[1]);if(l[1]>=1)y0=yB-0.6;const h=Math.max(0.05,y1-y0),w=2*(R*l[2]+l[4])*Math.sin(arc*D/(n-1)/1)*S*1.02;
     const m=part(world,box,l[3][Math.floor(r()*l[3].length)],p.x,(y1+y0)/2,p.z,Math.max(0.2,w),h,l[4]*S,1.02);rot(m,0,-a,0);
     if(li===0&&o.moss&&r()<(o.mf==null?0.55:o.mf)){const q=part(world,box,o.moss,p.x,y1+0.05,p.z,w,0.12,l[4]*S*1.02,0);rot(q,0,-a,0);}}});
   const rl=R*o.L[0][2];
   o.st.forEach((q,j)=>{const N=18,pos=[],uv=[],idx=[];for(let i=0;i<=N;i++){const t=i/N,a=(az+q[0]+(q[4]||0)*t)*D,rr=rl-1/S*0.06-(q[3]||10)*Math.sqrt(t),hw=(q[1]+(q[2]-q[1])*t)/2*(0.92+0.08*Math.sin(t*19+j)),y=yT+0.1-(H)*t;
      [-1,1].forEach(s=>{const v=Wv(c[0]+rr*Math.sin(a)+s*hw*Math.cos(a),c[1]+rr*Math.cos(a)-s*hw*Math.sin(a),o.e1);pos.push(v.x,y,v.z);uv.push((s+1)/2*Math.max(1,hw*S),(1-t)*2);});if(i<N){const k=i*2;idx.push(k,k+1,k+2,k+1,k+3,k+2);}}
     const g=new THREE.BufferGeometry();g.setAttribute("position",new THREE.Float32BufferAttribute(pos,3));g.setAttribute("uv",new THREE.Float32BufferAttribute(uv,2));g.setIndex(idx);const m=new THREE.Mesh(g,FOAM);m.renderOrder=2;world.add(m);
     const a=(az+q[0]+(q[4]||0))*D,v=P(rl-(q[3]||10)*1.1,a);v.y=yB+0.2;mistAt(v,4,o.mist||0.22);
     const tp=P(rl+o.L[0][4]/2,(az+q[0])*D),w=new THREE.Mesh(new THREE.BoxGeometry(q[1]*S,0.07,(o.L[0][4]+8)*S),TREAD);w.position.set(tp.x,yT+0.12,tp.z);w.rotation.y=-(az+q[0])*D;world.add(w);});
   const a=az*D,pr=o.pool||0.5,pc=P(R*(o.pf==null?0.2:o.pf),a),m=part(world,new THREE.CylinderGeometry(1,1,0.08,30),o.pc||"#8FD0DA",pc.x,yB+0.12,pc.z,R*pr*S,1,R*pr*0.85*S,1.03,false);rot(m,0,-a,0);
   const rr=rng(31);for(let i=0;i<(o.blocks||0);i++){const b=(az+(rr()*2-1)*(arc+25))*D,v=P(R*(pr+0.12+rr()*0.28),b),s=(o.bs||0.4)*(0.6+rr()*0.8),k=part(world,ico,o.bc[i%o.bc.length],v.x,Math.max(yB,G(c[0]+R*(pr+0.2)*Math.sin(b),c[1]+R*(pr+0.2)*Math.cos(b)).y*0+yB)+s*0.35,v.z,s*1.3,s*0.8,s,1.04);rot(k,rr(),rr()*3,rr());}}
"""
def LF(c,R,az,arc,o): return '  ledgeFall(%s,%d,%d,%d,%s);\n'%(json.dumps(c),R,az,arc,json.dumps(o))

if WH=='adams':
    p=Park('adams',40.2394,-105.8); R={'A':route_xy(p,(55,-46),(665,-800),(548,-988),(778,-1098),(919,-857),(665,-800),(55,-46))}; Park.smooth_E(R['A'],9); p.describe(R['A'],'A')
    G=(-480,1600,-1840,480); DK=['#5A534A','#6B6257','#4C463F','#7A7064']
    CL="""
  // Adams Falls (photos): white water squeezed between dark rock walls, dropping in two steep zigzag steps
  veilFall([652,-1078],[566,-1040],{e0:8478,e1:8434,w0:34,w1:56,nr:8,lift:0.8,pool:0,seed:4,rock:%s,st:[[-0.1,0.2,0.7,0.8]]});
  veilFall([560,-1036],[500,-1100],{e0:8432,e1:8396,w0:46,w1:84,nr:8,lift:0.8,pool:50,seed:9,rock:%s,st:[[-0.35,-0.3,0.42,0.42],[0.45,0.5,0.34,0.46]]});
  {const r=rng(5);for(let i=0;i<30;i++){const t=r(),s=r()<0.5?-1:1,x=650-160*t+s*(6+r()*10),n=-1070-20*t+s*(36+r()*34),q=G(x,n),k=0.5+r()*0.8;const m=part(world,ico,["#6B6257","#857A6B","#5A534A","#978C7B"][i%%4],q.x,q.y+k*0.35,q.z,k*1.2,k*1.1,k,1.04);rot(m,r(),r()*3,r());}}
  // railed overlook with stone steps
  {const q=G(540,-982);part(world,box,"#B9AE9B",q.x,q.y+0.08,q.z,1.5,0.18,1.1,1.04);for(let i=0;i<4;i++)part(world,box,"#8C7A62",q.x-0.6+i*0.4,q.y+0.4,q.z+0.5,0.07,0.6,0.07,0);part(world,box,"#8C7A62",q.x,q.y+0.66,q.z+0.5,1.4,0.07,0.07,0);}
"""%(json.dumps(DK),json.dumps(DK))
    NP='https://www.nps.gov/thingstodo/hike-to-adams-falls.htm'
    run('adams','adams-falls','Adams Falls','Adams Falls on the East Inlet Trail in Rocky Mountain National Park, near Grand Lake, Colorado',p,R,
     {'A1':(55,-46,'A'),'A2':(602,-945,'A'),'A3':(548,-988,'A'),'A4':(919,-857,'A')},
     [('A1','A','East Inlet Trailhead','The trail starts at the east end of Grand Lake, on the quiet west side of the park. There’s a big parking area and restrooms.'),
      ('A2','A','Stone steps','The short loop to the falls splits off here and goes down a few stone steps through the pines.'),
      ('A3','A','Adams Falls','East Inlet squeezes between dark rock walls and drops in steps toward Grand Lake. It’s loudest in early summer, when the snow is melting. It was named for Jay E. Adams, who settled in Grand Lake early on.'),
      ('A4','A','East Inlet','The loop follows the creek back up to the East Inlet Trail. Turn left to go home, or keep going right a little way to a big open meadow where moose sometimes eat.')],
     [dict(id='A',name='Adams Falls Trail',short='Adams Falls',official=round(R['A']['mi'],1),unit='round trip',route='Out and back',time='30–45 min',level='Easy',every=55,desc='A short walk on the East Inlet Trail, then a small loop past the falls. Distance measured on the map with the whole loop; the National Park Service lists 0.6 mi and AllTrails 0.8 mi.')],
     G,20,1.0,99999,'conifer',[dict(id='ei',**p.creek(['40329515','40275494'],G,minor=False,every=60))],CL,(),
     cone((640,-1078),(480,-1110),520,70,140)+[(640,-1060,90),(540,-985,60)]+along(R,'A',60,44),
     [sp('bcolumbine','Blue columbine','Aquilegia coerulea','#8FA8EA','tube',[6,7,8],'Colorado’s state flower, with blue and white petals and long spurs. Please leave it for the next person.'),
      sp('monument','Monument plant','Frasera speciosa','#D8E3B4','yucca',[6,7],'A giant green spike that can be taller than you. It can live for decades, blooms one time, and then it dies.'),
      sp('fireweed','Fireweed','Chamaenerion angustifolium','#D65FA6','spike',[7,8],'Tall pink spikes. One of the first plants to come back after a fire, and people record it here more than almost any other plant.'),
      sp('fairyslipper','Fairy-slipper','Calypso bulbosa','#D97BC0','cup',[5,6],'A tiny pink orchid with one leaf, hiding in the shade. If you pick it, it won’t grow back.',350),
      sp('twinflower','Twinflower','Linnaea borealis','#F4B6C6','tube',[6,7],'Pairs of tiny pink bells on one thin stem, trailing over moss and logs.',350),
      sp('pinedrops','Woodland pinedrops','Pterospora andromedea','#B5533C','spike',[7,8],'A rusty red stalk with little hanging bells and no green leaves. It steals its food from fungi under the pines.')],
     [('moose','A',0.42,1,420,'at'),('squirrel','A',0.1,1,70,'at'),('squirrel','A',0.25,-1,90,'at'),('marmot','A',0.36,-1,150,'at'),('moose','A',0.2,-1,480,'at')],
     ['moose','marmot','squirrel','osprey','swift'],
     {'moose':('Moose','The animal people record here the most, by a lot. They like the wet meadow just past the falls. Stay far back, because they are much faster than they look.'),'marmot':('Yellow-bellied marmot','A chubby brown ground squirrel that lies on warm rocks and whistles when it’s worried.'),'squirrel':('Golden-mantled ground squirrel','Looks like a chipmunk, but there are no stripes on its face. It will beg for your snack. Please don’t.'),'osprey':('Osprey','A fish hawk that hunts over Grand Lake, diving in feet first.'),'swift':('American dipper','A round gray bird that bobs on wet rocks and walks underwater to find insects. Check the rocks near the falls.')},
     dict(h2='A loud little waterfall by Grand Lake',p='Adams Falls is on the west side of Rocky Mountain National Park, just outside the town of Grand Lake, Colorado. The East Inlet Trail was first built in 1913, and the falls are only about a third of a mile in. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A3 is the falls.',wild_h='Wildlife by the East Inlet',note='Rocky Mountain National Park (National Park Service). Dogs aren’t allowed on park trails. In some months you need a timed entry reservation for parts of the park, so check the park’s page first. The trail gets very icy in winter, and the rocks by the falls are slippery all year.'+NOTE),
     {'A':[('Hike to Adams Falls · National Park Service',NP),('Adams Falls Trail · AllTrails',AT+'colorado/adams-falls-trail')]},{'all':-1.15,'A':-1.15},
     'Adams Falls near Grand Lake, Colorado: the short Rocky Mountain National Park trail as an interactive 3D map with stops, wildlife and wildflowers.')
    ground('adams-falls')

if WH=='glenellis':
    p=Park('glenellis',44.2457,-71.2535); R={'A':route_xy(p,(-46,-36),(154,-370),(261,-712),(306,-616),(261,-712),(154,-370),(-46,-36))}; Park.smooth_E(R['A'],5); p.describe(R['A'],'A')
    G=(-560,960,-1264,368); c=(300,-580); RK=['#7D7B75','#8C8A83','#6E6C66','#958C7F','#85796A']
    CL=LEDGE+"""
  // Glen Ellis Falls (photos): one tall white ribbon slanting down a smooth chute in a high gray rock wall, getting wider near the bottom, into a round green pool
"""+LF(c,62,-36,66,dict(e0=1896,e1=1834,nc=15,jit=0.16,taper=0.1,tj=0.9,mf=0.35,L=[[0,1,1.0,RK,26],[0.28,1,0.9,RK,14],[0.62,1,0.8,RK,14]],st=[[6,7,26,20,-10]],pool=0.46,pf=0.12,pc='#8CC7B4',blocks=12,bs=0.75,bc=RK,moss='#6E8F4E',seed=4))+"""
  // stone walls and steps down to the pool
  {const P=[[244,-596],[249,-625],[254,-652],[258,-682],[261,-712]];P.forEach(([x,n],i)=>{const q=G(x,n);part(world,box,"#A9A39A",q.x-0.55,q.y+0.3,q.z,0.22,0.6,1.9,1.04);});}
  // the tunnel under Route 16
  {const q=G(-1,-61);const g=new THREE.Group();g.position.copy(q);g.rotation.y=0.45;world.add(g);part(g,box,"#A9A39A",0,0.75,0,1.9,1.5,1.5,1.04);part(g,box,"#3B3A37",0.98,0.6,0,0.05,1.0,0.8,0);}
"""
    run('glenellis','glen-ellis-falls','Glen Ellis Falls','Glen Ellis Falls in Pinkham Notch, White Mountain National Forest, New Hampshire',p,R,
     {'A1':(-46,-36,'A'),'A2':(68,-80,'A'),'A3':(154,-370,'A'),'A4':(244,-596,'A'),'A5':(306,-616,'A')},
     [('A1','A','Glen Ellis Falls parking','The lot is on the west side of Route 16 in Pinkham Notch. There’s a small parking fee. The Glen Boulder Trail starts here too.'),
      ('A2','A','Out of the tunnel','The trail goes through a tunnel under the highway, which is honestly a fun way to start a hike. Turn right when you come out by the river.'),
      ('A3','A','Along the Ellis River','A wide, paved stone path with low walls follows the river. You can hear the falls before you can see them.'),
      ('A4','A','Top of the falls','Look over the wall and you’ll see the water squeeze through a crack and disappear. The stone steps down start here.'),
      ('A5','A','Glen Ellis Falls','The Ellis River drops 64 feet down one smooth chute into a round green pool. The rocks are always wet from the spray, so hold the railing. Then you get to climb all the steps back up.')],
     [dict(id='A',name='Glen Ellis Falls Trail',short='Glen Ellis Falls',official=0.4,unit='round trip',route='Out and back',time='30 min',level='Easy',every=45,desc='Through a tunnel, along the river, and down a lot of stone steps to the bottom of the waterfall. Back the same way, which means back up the steps.')],
     G,16,1.0,99999,'conifer',[dict(id='el',**p.creek(['262485807'],G,minor=False,every=45))],CL,
     [CV(c,64,-36,1896,1832),CV((352,-606),46,-60,1860,1832),CV((392,-660),46,-30,1856,1828),CV((402,-740),44,0,1850,1824)],
     cone(c,(400,-700),420,78,150)+[(260,-520,70),(230,-470,60)]+along(R,'A',50,40),
     [sp('bunchberry','Canadian bunchberry','Cornus canadensis','#FBFAF2','cup',[5,6],'A tiny dogwood that only grows a few inches tall. The flowers shoot out their pollen super fast, and later there are red berries.',450,[8,9]),
      sp('bluebead','Bluebead lily','Clintonia borealis','#E9D75A','tube',[5,6],'Nodding yellow flowers in spring, then shiny dark blue berries. The berries look amazing but don’t eat them.',450,[8]),
      sp('ptrillium','Painted trillium','Trillium undulatum','#F7DCE6','cup',[5],'Three white petals with a pink splash in the middle, like somebody used watercolors.'),
      sp('hobblebush','Hobblebush','Viburnum lantanoides','#FBFBF6','dome',[5],'Flat white flower bunches on a low bush. The branches root where they touch the ground and trip people, so that’s the name.'),
      sp('ladyslipper','Pink lady’s slipper','Cypripedium acaule','#E58FB0','cup',[5,6],'New Hampshire’s state wildflower, an orchid with a puffy pink pouch. It takes years to bloom, so please don’t pick it.',500),
      sp('woodsorrel','Mountain woodsorrel','Oxalis montana','#F6DFEA','cup',[6,7],'Little white flowers with pink stripes over leaves that look like clover. It grows in the mossy shade.')],
     [('squirrel','A',0.12,1,60,'at'),('moose','A',0.3,-1,380,'at'),('bear','A',0.16,-1,330,'at'),('squirrel','A',0.36,1,80,'at')],
     ['moose','squirrel','bear','nutcracker'],
     {'moose':('Moose','They live all through Pinkham Notch. Watch the road at dusk, because they walk right across it.'),'squirrel':('American red squirrel','A small, loud squirrel that scolds you from the spruces and piles up cones.'),'bear':('Black bear','They live in these woods and usually leave when they hear people. Keep your food packed.'),'nutcracker':('Canada jay','A soft gray bird that follows hikers around in the spruces, hoping for crumbs. Please don’t feed it.')},
     dict(h2='Through a tunnel to a 64-foot waterfall',p='Glen Ellis Falls is in Pinkham Notch, in the White Mountain National Forest, between Jackson and Gorham, New Hampshire. American toads and wood frogs are some of the animals people record around here the most, so look down too. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A5 is the bottom of the falls.',wild_h='Wildlife in Pinkham Notch',note='Glen Ellis Falls, White Mountain National Forest (USDA Forest Service). There is a parking fee. Dogs need a leash. The parking lot and tunnel sometimes close for construction, and in winter the steps can be solid ice, so check with the Forest Service first. Please don’t climb on the rocks above the falls.'+NOTE),
     {'A':[('Glen Ellis Falls · Trail Finder','https://trailfinder.info/trails/trail/glen-ellis-falls'),('Glen Ellis Falls · New England Waterfalls','https://newenglandwaterfalls.com/nh-glenellisfalls.html'),('Glen Ellis Falls Trail · AllTrails',AT+'new-hampshire/glen-ellis-falls-trail')]},{'all':0.75,'A':0.75},
     'Glen Ellis Falls in Pinkham Notch, New Hampshire: the short trail to a 64-foot waterfall as an interactive 3D map with stops, wildlife and wildflowers.')
    ground('glen-ellis-falls')

if WH=='hedgecreek':
    p=Park('hedgecreek',41.2363,-122.2697); R={'A':route_xy(p,(18,-5),(-95,131),(283,268),(427,379),(404,419),(73,379),(-125,398),(73,379),(404,419),(427,379),(283,268),(-95,131),(18,-5))}; Park.smooth_E(R['A'],5); p.describe(R['A'],'A')
    G=(-480,864,-448,896); c=(384,382); RK=['#6F706C','#7F807B','#5F605D','#8B8A82']; CAVE=['#5A4A38','#4C3F31','#6A5640']
    CL=LEDGE+"""
  // Hedge Creek Falls (photo): one thin white column dropping from a notch in a gray basalt overhang, with a deep dark cave behind it that the trail walks through
"""+LF(c,74,62,84,dict(e0=2592,e1=2545,nc=17,jit=0.08,taper=0.1,tj=0.8,mf=0.4,L=[[0,0.5,0.62,RK,62],[0.46,1,1.12,CAVE,18]],st=[[0,5,9,5]],pool=0.3,pf=0.26,pc='#9CCFC9',blocks=11,bs=0.6,bc=['#A8A69C','#8F8D84','#BDB9AC'],moss='#6E8F4E',seed=3))+"""
  // wooden viewing platform over the Sacramento River
  {const q=G(-125,400);part(world,box,"#A9825A",q.x,q.y+0.35,q.z,1.9,0.14,1.7,1.04);[[-0.85,-0.75],[0.85,-0.75],[-0.85,0.75],[0.85,0.75],[-0.85,0],[0,-0.75]].forEach(([a,b])=>part(world,box,"#7E5F40",q.x+a,q.y+0.6,q.z+b,0.09,0.75,0.09,0));part(world,box,"#8C6A47",q.x,q.y+0.95,q.z-0.75,1.8,0.08,0.08,0);part(world,box,"#8C6A47",q.x-0.85,q.y+0.95,q.z,0.08,0.08,1.6,0);}
  // the little pavilion at the top of the ravine
  {const q=G(-2,120);part(world,new THREE.ConeGeometry(1,0.7,6),"#8C5A3C",q.x,q.y+1.75,q.z,1.35,1,1.35,1.04);for(let i=0;i<6;i++){const a=i/6*6.283;part(world,cyl,"#8C6A47",q.x+Math.cos(a)*1.0,q.y+0.7,q.z+Math.sin(a)*1.0,0.07,1.4,0.07,0);}}
"""
    run('hedgecreek','hedge-creek-falls','Hedge Creek Falls','Hedge Creek Falls in Dunsmuir, California',p,R,
     {'A1':(18,-5,'A'),'A2':(161,184,'A'),'A3':(425,414,'A'),'A4':(-125,398,'A')},
     [('A1','A','Hedge Creek Falls park','A tiny shady park with picnic tables and drinking water, right off Interstate 5 at the Dunsmuir Avenue and Siskiyou Avenue exit. No fee.'),
      ('A2','A','Into the ravine','The path drops along the side of the ravine through firs and mossy rocks. In about five minutes you hear water instead of the freeway.'),
      ('A3','A','Hedge Creek Falls','A 35-foot waterfall that pours off a ledge of basalt, and the trail goes right behind it. People say the stagecoach robber Black Bart hid in this cave in 1879. I don’t know if it’s true, but it’s a good cave.'),
      ('A4','A','Sacramento River overlook','The trail follows the creek down to a wooden platform over the Sacramento River. On a clear day you can see Mount Shasta from around here.')],
     [dict(id='A',name='Hedge Creek Falls Trail',short='Hedge Creek Falls',official=round(R['A']['mi'],1),unit='round trip',route='Out and back',time='30–45 min',level='Easy',every=45,desc='Down into a shady ravine, behind the waterfall, and on to a platform above the Sacramento River. The way back is uphill. Distance measured on the map; AllTrails lists 0.5 mi for its version.')],
     G,14,1.0,99999,'conifer',[dict(id='hc',**p.creek(['1525338855','90320056','90249765'],G,minor=False,every=45)),dict(id='sr',**p.creek(['90366393'],G,minor=False,every=60))],CL,
     [CV(c,78,62,2592,2545),CV((330,372),40,90,2560,2541)],
     cone(c,(180,360),420,86,120)+[(440,400,90),(-125,400,60),(-2,120,50)]+along(R,'A',45,36),
     [sp('umbrella','Umbrella plant','Darmera peltata','#F3B6CF','dome',[4,5],'Pink flowers come up first, on bare stalks, and then huge round leaves. It grows right in the creek, and people record it here more than any other plant.',160),
      sp('dogwood','Pacific dogwood','Cornus nuttallii','#FCFAF0','cup',[4,5],'A small tree covered in big creamy white flowers in spring. In fall the leaves turn pink and red.'),
      sp('deerbrush','Deerbrush','Ceanothus integerrimus','#C9D2F2','dome',[5,6],'Fluffy white or pale blue flower bunches that smell sweet. Deer really do eat it.'),
      sp('sorchid','Stream orchid','Epipactis gigantea','#D79A4B','tube',[5,6,7],'A wild orchid in green, orange and pink that likes wet banks and seeps.',160),
      sp('leopardlily','Leopard lily','Lilium pardalinum','#F08A2C','tube',[6,7],'Orange petals with dark spots that curl all the way back.',180),
      sp('rlarkspur','Red larkspur','Delphinium nudicaule','#E2452F','tube',[4,5,6],'Bright red flowers with a long spur, made for hummingbirds. Look on the rocky slopes.')],
     [('squirrel','A',0.1,1,50,'at'),('deer','A',0.2,1,230,'at'),('bear','A',0.4,1,260,'at'),('squirrel','A',0.42,-1,60,'at')],
     ['swift','squirrel','deer','bear','steller'],
     {'swift':('American dipper','The bird people record here the most. It’s round and gray, it bobs up and down on wet rocks, and it walks underwater to find insects.'),'squirrel':('Western gray squirrel','Silver-gray with a huge fluffy tail. It buries acorns and pine seeds all over the ravine.'),'deer':('Mule deer','Big-eared deer that come out early and late in the day.'),'bear':('Black bear','They live in the forest around Dunsmuir. Usually brown, and usually gone before you see them.'),'steller':'A dark blue jay with a black pointy crest. Very loud.'},
     dict(h2='The trail goes behind the waterfall',p='Hedge Creek Falls is in Dunsmuir, California, a railroad town on the Sacramento River south of Mount Shasta. It’s one of the easiest waterfalls to visit from Interstate 5. Northern alligator lizards and rough-skinned newts live in the damp parts, so watch where you step. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A3 is the waterfall.',wild_h='Wildlife in the ravine',note='Free. The path is steep in places and slippery near the falls, and there is poison oak next to it. Rocks can fall from the overhang, so don’t stay under it too long. Please don’t walk on the railroad tracks by the river, it’s dangerous and not allowed.'+NOTE),
     {'A':[('Hedge Creek Falls · Mount Shasta Trail Association','https://mountshastatrailassociation.org/trails/hedge-creek-falls/'),('Hedge Creek Falls · Discover Siskiyou','https://discoversiskiyou.com/activities/hedge-creek-falls'),('Hedge Creek Falls · AllTrails',AT+'california/hedge-creek-falls--4')]},{'all':-0.95,'A':-0.95},
     'Hedge Creek Falls in Dunsmuir, California: the short trail behind a 35-foot waterfall as an interactive 3D map with stops, wildlife and wildflowers.')
    ground('hedge-creek-falls')

if WH=='battlecreek':
    p=Park('battlecreek',40.363,-111.7008); R={'A':route_xy(p,(0,5),(234,166),(1280,1242),(1717,1423),(2071,1661),(2133,1611),(2071,1661),(1717,1423),(1280,1242),(234,166),(0,5))}; Park.smooth_E(R['A'],9); p.describe(R['A'],'A')
    G=(-800,3120,-880,2640); c=(2176,1586); TN=['#C9B48E','#B39C76','#D6C4A1','#A58F6B']; T2=['#9C8560','#B09870','#8A7553']
    CL=LEDGE+"""
  // Battle Creek Falls (photos): two thin white strands side by side, falling over stacked tan limestone ledges that stick out like shelves, onto broken rock
"""+LF(c,112,86,78,dict(e0=5738,e1=5640,nc=15,tj=0.5,mf=0.45,jit=0.07,taper=0.1,L=[[0,0.13,0.78,TN,70],[0.11,0.26,0.86,T2,56],[0.24,0.36,0.8,TN,66],[0.34,0.52,0.9,T2,50],[0.5,0.62,0.85,TN,56],[0.6,1,0.95,T2,50]],st=[[-13,13,24,12,-2],[13,10,17,10,3]],pool=0.26,pf=0.3,pc='#B9DDE0',blocks=16,bs=0.42,bc=['#A9997E','#8F8168','#BFB094'],moss='#8FA25C',seed=6))+"""
  // small spillway by the trail
  {const q=G(1278,1283);part(world,box,"#A9A39A",q.x,q.y+0.3,q.z,1.3,0.7,0.35,1.04);part(world,box,"#CFEAEF",q.x,q.y+0.34,q.z+0.22,0.5,0.6,0.06,0);}
"""
    run('battlecreek','battle-creek-falls','Battle Creek Falls','Battle Creek Falls in Battle Creek Canyon above Pleasant Grove, Utah',p,R,
     {'A1':(0,5,'A'),'A2':(1280,1242,'A'),'A3':(1717,1430,'A'),'A4':(2133,1611,'A')},
     [('A1','A','Battle Creek Trailhead','Big gravel lot at the end of 200 South, next to Kiwanis Park. The trail is the wide path to the right of the park’s bridge. No fee.'),
      ('A2','A','Little spillway','A small human-made waterfall next to the trail, where the creek gets slowed down. Kids like to stop here.'),
      ('A3','A','Footbridge','The trail crosses Battle Creek and gets steeper and rockier on the other side.'),
      ('A4','A','Battle Creek Falls','Two thin waterfalls, about 50 feet tall, fall over shelves of limestone. A short, steep side path goes down to the bottom. If you stay on the main trail you end up above the falls, so keep little kids away from the edge.')],
     [dict(id='A',name='Battle Creek Falls Trail',short='Battle Creek Falls',official=round(R['A']['mi'],1),unit='round trip',route='Out and back',time='45 min–1.5 hr',level='Moderate',every=85,desc='Up a wide gravel path into the canyon, over a bridge, then down a short steep side path to the bottom of the falls. Not much shade. Distance measured on the map to the falls and back; AllTrails lists 4.2 mi for its version, which keeps climbing the canyon.')],
     G,40,1.0,99999,'desert',[dict(id='bc',**p.creek(['80453467'],G,minor=False,every=90))],CL,
     [CV(c,116,86,5738,5640),CV((2080,1590),90,90,5660,5606)],
     cone(c,(2050,1590),900,170,260)+[(1278,1260,90)]+along(R,'A',90,62),
     [sp('firecracker','Firecracker penstemon','Penstemon eatonii','#E2412B','tube',[5,6],'Bright red tubes all the way up the stem. Hummingbirds love it, and people record it here more than any other wildflower.'),
      sp('cliffrose','Stansbury’s cliffrose','Purshia stansburyana','#FBF1D2','cup',[5,6],'A scruffy desert shrub with creamy flowers that smell amazing.'),
      sp('segolily','Sego lily','Calochortus nuttallii','#FDFBF2','cup',[5,6],'Utah’s state flower. Three white petals with a yellow and maroon center. People ate the bulbs when food was hard to find.'),
      sp('balsamroot','Arrowleaf balsamroot','Balsamorhiza sagittata','#F4C22B','dome',[4,5],'Big yellow sunflowers with silver, arrow-shaped leaves. They turn the hillsides yellow in spring.'),
      sp('sweetvetch','Boreal sweetvetch','Hedysarum boreale','#D25FA8','spike',[5,6],'Magenta pea flowers on dry, sunny slopes.'),
      sp('milkvetch','Utah milkvetch','Astragalus utahensis','#C75BAE','dome',[4,5],'A low, fuzzy plant with pink-purple flowers, one of the first to bloom. The pods look like little cotton balls, so some people call it lady’s slipper.')],
     [('goat','A',0.45,1,720,'at'),('deer','A',0.2,1,320,'path'),('bighorn','A',0.38,1,560,'at'),('quail','A',0.06,1,90,'at'),('snake','A',0.3,-1,60,'at'),('squirrel','A',0.34,-1,80,'at'),('goat','A',0.42,1,860,'at')],
     ['goat','bighorn','deer','quail','squirrel','snake','jay'],
     {'goat':('Mountain goat','The animal people record around here the most. They live high on Mount Timpanogos, so bring binoculars and look for white dots on the cliffs.'),'bighorn':('Bighorn sheep','Brown sheep with big curled horns that climb the canyon walls like it’s nothing.'),'deer':('Mule deer','Big-eared deer, most active early and late in the day.'),'quail':'A round gray bird with a little black feather bouncing on its head. They run across the trail in groups.','squirrel':('Rock squirrel','A big speckled ground squirrel with a long bushy tail. It lives in the rock piles.'),'snake':('Western rattlesnake','They sun themselves on warm days. Stay on the trail, look before you put your hands down, and give them room.'),'jay':('Woodhouse’s scrub-jay','A blue and gray bird that buries acorns from the Gambel oaks and remembers where they are.')},
     dict(h2='Two thin falls over limestone shelves',p='Battle Creek Falls is in a canyon on the side of Mount Timpanogos, above Pleasant Grove, Utah. The name comes from 1849, when a group of settlers attacked a band of Ute people here. It’s a sad story, and I think it’s worth reading about before you go. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A4 is the falls.',wild_h='Wildlife in the canyon',note='Battle Creek Trail #050, Uinta-Wasatch-Cache National Forest (USDA Forest Service), starting by Kiwanis Park in Pleasant Grove. Free. Dogs need a leash. It’s hot and sunny in summer and icy in winter. Loose rocks fall near the cliff, so don’t stand right under it.'+NOTE),
     {'A':[('Battle Creek Trail #050 · USDA Forest Service','https://fs.usda.gov/r04/uinta-wasatch-cache/recreation/trails/battle-creek-trail-050'),('Battle Creek Falls · American Hiking Society (PDF)','https://americanhiking.org/wp-content/uploads/2014/03/Battle-Creek-Falls-SLC-UT.pdf'),('Battle Creek Falls Trail · AllTrails',AT+'utah/battle-creek-falls')]},{'all':-1.2,'A':-1.25},
     'Battle Creek Falls above Pleasant Grove, Utah: the canyon trail to a pair of 50-foot waterfalls as an interactive 3D map with stops, wildlife and wildflowers.')
    ground('battle-creek-falls')

if WH=='noccalula':
    p=Park('noccalula',34.0419,-86.0212); V=(-27,-422)
    R={'A':route_xy(p,V,(22,-85),(13,46),(-926,-406),(-1561,-510),(-1651,-623),(-281,-264),(-100,-179),(-854,-803),(-2831,-1207),(-2841,-1094),(-2425,-942),(-1651,-623),(-1561,-510),(-926,-406),(13,46),(22,-85),V),
       'B':route_xy(p,(-4242,-4306),(-4009,-1649),(-2513,-730),(-1845,-227),(-1732,-257),(-926,-406),(13,46),(22,-85),V,(22,-85),(13,46),(-926,-406),(-1732,-257),(-1845,-227),(-2513,-730),(-4009,-1649),(-4242,-4306))}
    for q in R: Park.smooth_E(R[q],9); p.describe(R[q],q)
    G=(-5200,1000,-5200,1000); c=(-196,-300); RK=['#A88F6A','#94795A','#B9A27C','#7D6A50']; DK=['#4E4234','#5B4C3B','#43392D']
    CL=LEDGE+"""
  // Noccalula Falls (photos): a thin white curtain dropping 90 feet off a wide sandstone roof, with a huge dark cave behind it and a round green pool below
"""+LF(c,215,56,80,dict(e0=622,e1=520,nc=21,jit=0.04,taper=0.0,tj=0.35,mf=0.6,L=[[0,0.2,0.74,RK,120],[0.18,0.36,0.82,['#94795A','#83694C'],90],[0.34,1,1.02,DK,46]],st=[[-3,40,50,20,0],[13,12,14,14,0]],pool=0.5,pf=0.25,pc='#8CC3A8',blocks=24,bs=0.5,bc=['#8F8676','#A79C8A','#766E61'],moss='#7FA05A',seed=8))+"""
  // bronze statue of Noccalula on her sandstone boulder at the edge of the falls (made 1969, nine feet tall, drawn much bigger)
  {const q=G(-28,-401);const g=new THREE.Group();g.position.copy(q);g.rotation.y=-0.6;g.scale.set(1.7,1.7,1.7);world.add(g);const BZ="#5F8C7A",B2="#4F7868";
   const a=part(g,ico,"#B5793F",0,0.45,0,1.25,0.6,0.95,1.04);rot(a,0,0.5,0.05);part(g,ico,"#C98E52",0.1,0.85,0,0.95,0.3,0.75,1.04);
   const sk=part(g,new THREE.CylinderGeometry(0.16,0.34,1.1,8),BZ,-0.1,1.6,0,1,1,1,1.06);rot(sk,0,0,-0.22);const tr=part(g,new THREE.CylinderGeometry(0.19,0.17,0.75,8),BZ,0.1,2.4,0,1,1,1,1.06);rot(tr,0,0,-0.12);
   part(g,new THREE.SphereGeometry(0.19,10,8),B2,0.22,2.98,0,1,1.1,1,1.06);[-1,1].forEach(s=>{const m=part(g,cyl,B2,0.36,2.5,0.14*s,0.06,0.62,0.06,1.05);rot(m,0.25*s,0,-0.9);});const f=part(g,box,B2,0.06,3.3,0,0.07,0.42,0.03,0);rot(f,0,0,0.5);}
  // suspension bridge
  {const a=G(-2841,-1094),b=G(-2831,-1207),y=Math.max(a.y,b.y)+0.3,L=Math.hypot(b.x-a.x,b.z-a.z)*1.5,th=-Math.atan2(b.z-a.z,b.x-a.x);const d=part(world,box,"#A9825A",(a.x+b.x)/2,y,(a.z+b.z)/2,L,0.1,0.5,1.04);rot(d,0,th,0);[[a,1],[b,-1]].forEach(([v,s])=>[-1,1].forEach(k=>part(world,box,"#6B6A66",v.x+Math.sin(th)*0.28*k,y+0.55,v.z+Math.cos(th)*0.28*k,0.1,1.5,0.1,1.04)));}
"""
    run('noccalula','noccalula-falls','Noccalula Falls','Noccalula Falls and Black Creek Gorge in Gadsden, Alabama',p,R,
     {'1':(-27,-422,'AB'),'A1':(-1561,-510,'A'),'A2':(-100,-179,'A'),'A3':(-2841,-1094,'A'),'B1':(-4242,-4306,'B'),'B2':(-1790,-242,'B')},
     [('1','AB','Falls overlook and statue','You look straight across at the waterfall from here. The nine-foot bronze statue is by Suzanne Silvercruys and was put up in 1969. It shows Noccalula, the Cherokee princess in the old local legend the falls are named after.'),
      ('A1','A','Down into the gorge','A connector leaves the wide Black Creek Trail and drops to the Gorge Trail. From here on it’s rocks and roots, so wear real shoes.'),
      ('A2','A','Behind the falls','The best part. The Gorge Trail goes through the big cave behind the water, and you can look out through the waterfall. It’s always wet and slippery here.'),
      ('A3','A','Suspension bridge','A swinging footbridge crosses Black Creek at the far end of the gorge, and the trail comes back on the other side.'),
      ('B1','B','Black Creek Road trailhead','The bottom end of the Black Creek Trail. It’s wide and smooth, and bikes use it too.'),
      ('B2','B','Cascade Bridge','A long footbridge over the mouth of Cascade Creek. It connects the lower trail to the part near the park.')],
     [dict(id='A',name='Noccalula Falls and Gorge Loop',short='Gorge Loop',official=round(R['A']['mi'],1),unit='loop',route='Loop',time='1–1.5 hr',level='Moderate',every=110,desc='Along the rim on the Black Creek Trail, down into the gorge, behind the waterfall, across a suspension bridge and back. Distance measured on the map; AllTrails lists 2.2 mi for its version.'),
      dict(id='B',name='Black Creek Trail to Noccalula Falls',short='Black Creek Trail',official=round(R['B']['mi'],1),unit='round trip',route='Out and back',time='1.5–2 hr',level='Easy',every=130,desc='The gentle way in. A wide crushed-stone path follows Black Creek uphill through the woods to the falls overlook. Back the same way. Distance measured on the map; AllTrails lists 3.7 mi.')],
     G,62,1.5,99999,'east',[dict(id='bk',**p.creek(['281569994'],G,minor=False,every=120)),dict(id='cc',**p.creek(['1051292447'],G,minor=True,every=130))],CL,
     [CV(c,215,56,622,520)]+[CV(q,r,60,575,e) for q,r,e in (((-420,-470),150,519),((-575,-526),140,518),((-750,-590),130,517),((-921,-658),120,516),((-1070,-700),110,515),((-1253,-775),110,514),((-1479,-827),100,514))],
     cone(c,(-575,-526),1500,300,230)+[(-28,-401,190),(-110,-500,190),(-230,-560,170),(60,-420,150)]+along(R,'A',150,75)+along(R,'B',170,75),
     [sp('oakhydrangea','Oakleaf hydrangea','Hydrangea quercifolia','#FBF6E8','dome',[5,6,7],'Alabama’s state wildflower. Big cones of white flowers that fade to pink, and leaves shaped like an oak’s.'),
      sp('mtlaurel','Mountain laurel','Kalmia latifolia','#F3C3D6','dome',[4,5],'Pink and white cups on shiny bushes. Each flower has little spring-loaded arms that flick pollen at bees.'),
      sp('elforpine','Elf orpine','Sedum smallii','#D9433B','cup',[3,4],'A tiny bright red plant with white stars that only lives on flat bare rock. People record it here more than any other plant.',500),
      sp('jessamine','Yellow jessamine','Gelsemium sempervirens','#F6CF2E','tube',[2,3,4],'A vine with sweet-smelling yellow trumpets, one of the first things to bloom. It’s poisonous, so just smell it.'),
      sp('strawbush','Strawberry bush','Euonymus americanus','#E4466B','berry',[5],'Small green flowers, then bumpy pink seed pods that pop open and show orange seeds. Some people call it hearts-a-bustin’.',600,[9,10]),
      sp('cardflower','Cardinal flower','Lobelia cardinalis','#D6232F','spike',[7,8,9],'The reddest flower in the gorge. Look right next to the water. Hummingbirds can’t resist it.',300)],
     [('turtle','B',0.12,1,130,'at'),('squirrel','A',0.12,1,140,'at'),('squirrel','B',0.25,-1,160,'at'),('turtle','A',0.6,-1,110,'at'),('heron','B',0.2,1,150,'at')],
     ['heron','egret','turtle','squirrel','cardinal'],
     {'heron':('Great blue heron','A tall gray bird that stands totally still in the creek until a fish comes by.'),'egret':('Great egret','A tall white heron with a yellow beak. People see them a lot along the water in Gadsden.'),'turtle':('Pond slider','They line up on logs to get warm, and slide in when they hear you.'),'squirrel':('Eastern gray squirrel','Busy all year in the oaks and hickories.'),'cardinal':('Northern cardinal','The male is bright red all year, and they sing even in winter.')},
     dict(h2='Walk behind a 90-foot waterfall',p='Noccalula Falls is a city park in Gadsden, Alabama, at the south end of Lookout Mountain. Black Creek drops 90 feet into a gorge, and there is a cave behind the water big enough to walk through. Click anything on the trail for a quick note.',numbers='Stop 1 is shared by both trails. Lettered stops belong to one trail: A2 is behind the falls.',wild_h='Wildlife along Black Creek',note='Noccalula Falls Park (City of Gadsden Parks and Recreation). The gardens, train and petting zoo have their own tickets and hours, so check the park’s page. The gorge is rocky and slippery, and the creek can rise fast after rain. In a dry summer the falls can shrink to a trickle.'+NOTE),
     {'A':[('Noccalula Falls Park · Friends of the Falls','https://noccalulafallspark.com/?p=1655'),('Noccalula Falls and Historic Gorge · AllTrails',AT+'alabama/noccalula-falls-and-historic-gorge-via-black-creek-trail')],'B':[('Noccalula Falls Park · Encyclopedia of Alabama','https://encyclopediaofalabama.org/article/noccalula-falls-park/'),('Black Creek Trail to Noccalula Falls · AllTrails',AT+'alabama/black-creek-trail-to-noccalula-falls')]},{'all':-0.85,'A':-0.95,'B':-0.7},
     'Noccalula Falls in Gadsden, Alabama: the gorge loop behind a 90-foot waterfall and the Black Creek Trail as an interactive 3D map.')
    ground('noccalula-falls')

if WH=='blackwater':
    p=Park('blackwater',39.11,-79.492); LD=(-1662,-906); EL=(-2050,-1061); BR=(-2679,-4033)
    R={'A':route_xy(p,(2077,866),(2605,916),(2711,1060),(2554,1174),(2711,1060),(2605,916),(2077,866)),
       'B':route_xy(p,LD,EL,(-3023,-840),EL,LD),
       'C':route_xy(p,LD,EL,(-3023,-840),(-2267,-2924),BR,(-2267,-2924),(-1600,-2775),(-729,-2165),(-1116,-1010),LD),
       'D':route_xy(p,(-1166,1975),(-2456,1952),(-5551,1186),(-7217,1249),(-5551,1186),(-2456,1952),(-1166,1975)),
       'E':route_xy(p,LD,EL,(-3023,-840),(-2395,-2505),(-1600,-2775),(-729,-2165),(1792,-1983),(2084,-1323),(3749,334),(3510,1286),(3070,1197),(3510,1286),(3749,334),(2084,-1323),(667,-1151),(-1044,-845),LD)}
    for q in R: Park.smooth_E(R[q],9); p.describe(R[q],q)
    print({q:round(R[q]['mi'],2) for q in R})
    G=(-8600,4400,-5600,3200); W=p.WID
    lk=[[round(v) for v in p.xy(q)] for q in W['398451339']['p']]; lk=lk[:-1] if lk[0]==lk[-1] else lk; lk=[a for a in lk if a[1]<2750]; le=round(sum(p.elev(*a) for a in lk)/len(lk))
    FC=(2850,1200); EC=(-2110,-925)
    TN=['#8A6F52','#A08462','#75604A','#6A5846']; DK=['#4A4139','#5A4E43','#3F3832','#655749']
    CL=LEDGE+"""
  // Blackwater Falls (photos): amber water pouring over a blocky brown sandstone ledge in two heavy falls and a thin lacy one, into a tea-brown pool; a taller gray cliff stands to the right
"""+LF(FC,335,298,44,dict(e0=3040,e1=2800,nc=17,jit=0.05,taper=0.12,tj=0.12,mf=0.25,L=[[0,0.2,0.92,TN,150],[0.18,0.62,0.98,DK,120],[0.58,1,0.92,['#5D4D3E','#6E5A46','#4C4036'],110]],st=[[17,125,190,90,3],[-9,62,88,60,0],[-27,18,30,36,-2],[-35,12,20,34,-2]],pool=0.62,pf=0.1,pc='#8C6B3C',blocks=26,bs=0.6,bc=['#8A7A66','#A39179','#6B5E4F'],moss='#6E8F47',seed=5,mist=0.3))+"""
  // Elakala Falls (photo): a narrow white strand dropping past mossy boulders under a white footbridge
"""+LF(EC,185,160,62,dict(e0=3098,e1=2950,nc=11,jit=0.08,taper=0.1,tj=0.2,mf=0.8,L=[[0,0.3,0.95,DK,80],[0.28,0.65,0.9,['#4E5546','#5A5F4D','#434A3D'],70],[0.6,1,0.8,DK,60]],st=[[0,30,46,36,4],[10,11,18,28,2]],pool=0.6,pf=0.1,pc='#7E6238',blocks=16,bs=0.4,bc=['#6B7358','#7C8567','#5B5F4C'],moss='#6E9A3F',seed=9))+"""
  {const a=G(-2110,-1105),b=G(-1975,-1085),y=Wv(-2042,-1095,3112).y,L=Math.hypot(b.x-a.x,b.z-a.z)*1.35,th=-Math.atan2(b.z-a.z,b.x-a.x),x=(a.x+b.x)/2,z=(a.z+b.z)/2;const d=part(world,box,"#CFC6B4",x,y,z,L,0.09,0.42,1.04);rot(d,0,th,0);[-1,1].forEach(s=>{const m=part(world,box,"#EFEADD",x+Math.sin(th)*0.19*s,y+0.34,z+Math.cos(th)*0.19*s,L,0.06,0.05,0);rot(m,0,th,0);for(let i=0;i<6;i++){const t=(i/5-0.5)*L;part(world,box,"#EFEADD",x+Math.cos(th)*t+Math.sin(th)*0.19*s,y+0.18,z-Math.sin(th)*t+Math.cos(th)*0.19*s,0.05,0.34,0.05,0);}});}
  // Balanced Rock: one big sandstone block sitting on top of a smaller one
  {const q=G(-2690,-4060);const a=part(world,box,"#8E8574",q.x,q.y+0.55,q.z,1.15,1.2,1.0,1.04);rot(a,0.05,0.4,0.03);const b=part(world,box,"#A59B87",q.x+0.1,q.y+1.75,q.z,2.3,1.25,1.7,1.04);rot(b,0.06,0.25,-0.07);const c=part(world,box,"#6E8F47",q.x+0.1,q.y+2.42,q.z,2.1,0.1,1.5,0);rot(c,0.06,0.25,-0.07);}
  // Pase Point: bare rock ledges at the canyon rim
  {const q=G(-7250,1215);[[0,0,1.6,0.5],[0.9,0.5,1.2,0.35],[-1.0,0.4,1.3,0.4]].forEach(([x,z,w,h],i)=>{const m=part(world,box,["#A59B87","#938975","#B3A994"][i],q.x+x,q.y+h*0.4,q.z+z,w,h,w*0.8,1.04);rot(m,0,i*0.5,0);});}
  // park lodge, long and low with a green roof
  {const q=G(-1560,-735);part(world,box,"#B79B78",q.x,q.y+0.4,q.z,2.6,0.8,0.8,1.04);part(world,box,"#4F6B4A",q.x,q.y+0.87,q.z,2.8,0.14,1.0,1.04);part(world,box,"#8C8377",q.x,q.y+0.6,q.z,0.6,1.25,0.95,1.04);}
  lakeAt(%s,%d);
"""%(json.dumps(lk),le)
    run('blackwater','blackwater-falls','Blackwater Falls','Blackwater Falls State Park near Davis, West Virginia',p,R,
     {'A1':(2077,866,'A'),'A2':(2554,1174,'A'),'1':(-1662,-906,'BCE'),'2':(-2050,-1061,'BCE'),'3':(-2814,-2173,'CE'),'C1':(-2679,-4033,'C'),'D1':(-1166,1975,'D'),'D2':(-2420,1960,'D'),'D3':(-7217,1249,'D'),'E1':(2084,-1323,'E'),'E2':(3070,1197,'E')},
     [('A1','A','Falls parking and trading post','Park here for the boardwalk. It’s about 200 steps down, and then the same 200 back up.'),
      ('A2','A','Blackwater Falls','The river drops 57 feet right in front of the platform. The water is the color of tea because of tannins from hemlock and red spruce needles.'),
      ('1','BCE','Blackwater Lodge','The Elakala Trail starts by the lodge parking lot. Before you go, look over the canyon from the back of the lodge.'),
      ('2','BCE','Elakala Falls','A footbridge crosses Shays Run right at the top of the first waterfall, about 35 feet high. There are three more below it, but there’s no real trail down to them.'),
      ('3','CE','Balanced Rock Trail','Across the park road the trail goes through spruce and rhododendron. It stays muddy for a long time after rain.'),
      ('C1','C','Balanced Rock','A big sandstone block sitting on top of another one. It’s in the middle of the woods.'),
      ('D1','D','Nature center','Start at the Harold S. Walters Nature Center and head for the lake.'),
      ('D2','D','Pendleton Lake','The trail goes past the dam and crosses Pendleton Creek on a footbridge.'),
      ('D3','D','Pase Point','Flat rocks at the edge of the canyon, with a long view down the Blackwater. Stay back from the edge.'),
      ('E1','E','Yellow Birch junction','The Yellow Birch Trail goes two ways from here: north to the falls overlook, or west back to the lodge.'),
      ('E2','E','Gentle Trail overlook','You see the falls from across the canyon. The Gentle Trail is also a short paved path from its own parking lot, the easiest way to see the falls.')],
     [dict(id='A',name='Blackwater Falls Boardwalk',short='Boardwalk',official=round(R['A']['mi'],1),unit='round trip',route='Out and back',time='30 min',level='Moderate',every=40,desc='The classic one. Boardwalk and about 200 wooden steps down to the platform in front of the falls, then back up. Distance measured on the map; AllTrails lists 0.4 mi.'),
      dict(id='B',name='Elakala Trail',short='Elakala',official=round(R['B']['mi'],1),unit='round trip',route='Out and back',time='30 min',level='Easy',every=70,desc='From the lodge through mossy woods and over the bridge at the top of Elakala Falls, out to the park road and back. Distance measured on the map; AllTrails lists 0.9 mi.'),
      dict(id='C',name='Balanced Rock Loop',short='Balanced Rock',official=round(R['C']['mi'],1),unit='loop',route='Loop',time='1–1.5 hr',level='Moderate',every=110,desc='Elakala Trail, then the Balanced Rock Trail to the rock, and back to the lodge on the Red Spruce and Water Tank trails. Distance measured on the map; AllTrails lists 2.4 mi.'),
      dict(id='D',name='Pase Point via Dobbin House Trail',short='Pase Point',official=round(R['D']['mi'],1),unit='round trip',route='Out and back',time='1.5 hr',level='Easy',every=120,desc='Mostly flat forest from the nature center, past Pendleton Lake, to rock ledges over Blackwater Canyon. Back the same way. Distance measured on the map; AllTrails lists 2.9 mi.'),
      dict(id='E',name='Elakala to Yellow Birch Loop',short='Yellow Birch Loop',official=round(R['E']['mi'],1),unit='loop',route='Loop',time='2–2.5 hr',level='Moderate',every=130,desc='The big loop on the lodge side: Elakala Falls, Red Spruce Trail, a side trip on the Yellow Birch Trail to see the falls from across the canyon, and back. Distance measured on the map; AllTrails lists 4.8 mi.')],
     G,60,1.5,99999,'east',[dict(id='bw',**p.creek(['223619915'],G,minor=False,every=120)),dict(id='sr',**p.creek(['1347714068'],G,minor=True,every=90))],CL,
     [CV(FC,335,298,3040,2800)]+[CV(q,r,298,2960,e) for q,r,e in (((2915,900),190,2797),((2790,650),180,2794),((2580,500),170,2790),((2300,450),150,2787),((1950,350),150,2783),((1690,60),140,2780),((1450,-60),130,2776))]+[CV(EC,175,160,3085,2950),CV((-2175,-730),100,160,2960,2915)],
     cone(FC,(4000,600),1500,420,380)+[(2554,1174,150),(2711,1060,120),(2605,916,110)]+cone(EC,(-2350,-300),1100,230,230)+[(-2690,-4060,230),(-7250,1215,260),(-1560,-735,190)]+along(R,'A',120,70)+along(R,'C',170,70)+along(R,'D',170,75)+along(R,'E',170,70),
     [sp('rhodo','Great rhododendron','Rhododendron maximum','#F7EDEE','dome',[6,7],'West Virginia’s state flower. Big white and pale pink bunches over leathery leaves. Near the canyon it grows so thick you can’t walk through it.'),
      sp('mtlaurel','Mountain laurel','Kalmia latifolia','#F3C3D6','dome',[6],'Pink and white cups on shiny bushes. Each flower has little spring-loaded arms that flick pollen at bees.'),
      sp('hobblebush','Hobblebush','Viburnum lantanoides','#FBF9F0','flat',[5],'Flat white flowers with a ring of bigger ones around the edge. The branches bend down and root, so they trip people. That’s the name.',600),
      sp('ladyslipper','Pink lady’s slipper','Cypripedium acaule','#E58FB0','cup',[5,6],'A wild orchid with one pink pouch. Please don’t pick it. It takes years to grow and almost never survives being moved.',400),
      sp('ptrillium','Painted trillium','Trillium undulatum','#F6E3EA','star',[5],'Three white petals with a pink splash in the middle, like someone used a paintbrush.',500),
      sp('cottongrass','Tawny cottongrass','Eriophorum virginicum','#E9D3B0','pompom',[8,9],'Not really a grass. It’s a sedge with fluffy tan heads that grows in the wet, boggy spots.',700)],
     [('deer','C',0.35,1,150,'path'),('turkey','D',0.3,1,160,'flock'),('chipmunk','B',0.35,-1,80,'at'),('squirrel','E',0.3,1,130,'at'),('snake','D',0.7,-1,110,'at'),('deer','E',0.75,-1,170,'at'),('squirrel','C',0.8,1,120,'at')],
     ['deer','turkey','chipmunk','squirrel','snake'],
     {'deer':('White-tailed deer','The animal people record the most here. Look around the lodge and the meadows in the evening.'),'turkey':('Wild turkey','Little groups walk through the woods, flipping leaves for acorns and bugs.'),'chipmunk':('Eastern chipmunk','They sit on the rocks, and then they’re gone.'),'squirrel':('Red squirrel','Small, loud, and very sure the spruce trees belong to it.'),'snake':('Common garter snake','Thin with yellow stripes, and harmless. They warm up on the rocks and the trail.')},
     dict(h2='Amber water in a spruce canyon',p='Blackwater Falls is a state park near Davis, West Virginia, up in the Allegheny Mountains. The river drops 57 feet and then keeps falling through a deep canyon with trails on both rims. Click anything on the trail for a quick note.',numbers='Plain numbers mark spots more than one trail reaches. Lettered stops are on one trail only: A2 is right in front of the falls.',wild_h='Wildlife around Blackwater Canyon',note='Blackwater Falls State Park (West Virginia State Parks). The boardwalk stairs can be icy in winter, and the forest trails stay muddy after rain. Only go as far as the Elakala bridge: the way down to the lower falls is steep and unmarked.'+NOTE),
     {'A':[('Blackwater Falls State Park · WV State Parks','https://wvstateparks.com/parks/blackwater-falls-state-park/'),('Blackwater Falls State Park trails · AllTrails','https://www.alltrails.com/parks/us/west-virginia/blackwater-falls-state-park')],
      'B':[('Elakala Trail · AllTrails',AT+'west-virginia/elakala-trail')],'C':[('Balanced Rock Trail · AllTrails',AT+'west-virginia/balanced-rock-trail')],'D':[('Pase Point via Dobbin House Trail · AllTrails',AT+'west-virginia/pase-point-via-dobbin-house-trail')],'E':[('Elakala to Yellow Birch Trail · AllTrails',AT+'west-virginia/elakala-to-yellow-birch-trail-loop')]},{'all':1.0,'A':1.15,'B':-2.75,'C':0.5,'D':0.5,'E':0.9},
     'Blackwater Falls near Davis, West Virginia: the falls boardwalk, Elakala Falls, Balanced Rock, Pase Point and the Yellow Birch loop as an interactive 3D map.')
    f_=f'{SITE}/blackwater-falls/index.html'; h_=open(f_).read(); a_='fitFor("all",VIEWAZ.all,0.58).zoom*2.4)'; assert h_.count(a_)==1; g_='const x=p.x+(r()-.5)*500,n=p.n+(r()-.5)*500;'; assert h_.count(g_)==1; h_=h_.replace(g_,'const w=T.id==="A"||T.id==="B"?1200:500,x=p.x+(r()-.5)*w,n=p.n+(r()-.5)*w;if([[2850,1200,560],[3300,950,450],[-2110,-925,330],[-2230,-600,300],[-2350,-300,300]].some(c=>Math.hypot(x-c[0],n-c[1])<c[2]))continue;'); open(f_,'w').write(h_.replace(a_,a_[:-4]+'({A:5.5,B:4.5}[v]||2.4))'))
    ground('blackwater-falls')
