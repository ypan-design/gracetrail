
import sys
exec(open('/home/user/claude/parks/gtb_kit.py').read())

VEIL = r"""
  /* veilFall: water fanning down a steep mossy or rocky face from A (lip) to B (foot). o.w0/o.w1 width ft top/bottom, o.st strands [[u0,u1,w0,w1],...] with u in -1..1 */
  function veilFall(A,B,o){const L=Math.hypot(B[0]-A[0],B[1]-A[1]),ux=(B[0]-A[0])/L,un=(B[1]-A[1])/L,px=un,pn=-ux,NR=o.nr||13,r=rng(o.seed||5),rk=o.rock;
   const yA=Wv(A[0],A[1],o.e0).y,yB=Wv(B[0],B[1],o.e1).y,up=o.lift||0.5;
   const at=(t,u)=>{const w=(o.w0+(o.w1-o.w0)*Math.pow(t,0.8))/2,tt=Math.pow(t,o.ease||1),x=A[0]+ux*L*tt+px*u*w,n=A[1]+un*L*tt+pn*u*w,v=Wv(x,n,o.e1);v.y=Math.max(G(x,n).y+0.1,yA+(yB-yA)*t);return v;};
   for(let i=0;i<=NR;i++){const t=i/NR,w=(o.w0+(o.w1-o.w0)*Math.pow(t,0.8))/2,n=Math.max(4,Math.round(w*2*S/0.55));for(let k=0;k<=n;k++){const u=(k/n*2-1)*1.25,v=at(t,u),e=Math.abs(u)>1?0.55:0.75;part(world,ico,rk[Math.floor(r()*rk.length)],v.x+(r()-.5)*0.2,v.y-e*0.62,v.z+(r()-.5)*0.2,e*(0.8+r()*0.5),e*(0.8+r()*0.4),e*(0.8+r()*0.5),k===0||k===n?1.05:0);}}
   o.st.forEach((q,j)=>{const N=26,pos=[],uv=[],idx=[];for(let i=0;i<=N;i++){const t=i/N,uc=q[0]+(q[1]-q[0])*Math.pow(t,0.7)+Math.sin(t*9+j*2)*0.03,hw=(q[2]+(q[3]-q[2])*t)*(0.85+0.15*Math.sin(t*23+j));
      [-1,0,1].forEach(sd=>{const v=at(t,uc+sd*hw);pos.push(v.x+ux*S*6,v.y+up-(sd?0.12:0),v.z-un*S*6);uv.push((sd+1)/2,(1-t)*3);});
      if(i<N){const a=i*3;idx.push(a,a+1,a+3,a+1,a+4,a+3,a+1,a+2,a+4,a+2,a+5,a+4);}}
     const g=new THREE.BufferGeometry();g.setAttribute("position",new THREE.Float32BufferAttribute(pos,3));g.setAttribute("uv",new THREE.Float32BufferAttribute(uv,2));g.setIndex(idx);const m=new THREE.Mesh(g,FOAM);m.renderOrder=2;world.add(m);});
   const f=at(1,0);f.y+=0.2;mistAt(f,6,0.24);if(o.pool){const pd=Wv(B[0]+ux*o.pool*0.6,B[1]+un*o.pool*0.6,o.e1);part(world,new THREE.CylinderGeometry(1,1,0.08,28),"#BFE7EC",pd.x,Math.max(pd.y,G(B[0]+ux*o.pool*0.6,B[1]+un*o.pool*0.6).y)+0.06,pd.z,o.pool*S*1.3,1,o.pool*S*0.8,1.03,false);}}
  /* colWall: tall basalt columns on an arc; o.h0 -> o.h1 top elevation from the fall side to the outer end, side +1/-1 */
  function colWall(c,R,az,a0,a1,nc,h0,h1,eb,rk,moss){const hex=new THREE.CylinderGeometry(1,1,1,6),r=rng(9);for(let ring=0;ring<3;ring++)for(let i=0;i<nc;i++){const f=(i+0.5*(ring%2))/(nc-1),a=az+a0+(a1-a0)*f,RR=R*(1+ring*0.17),x=c[0]+RR*Math.sin(a),n=c[1]+RR*Math.cos(a),e=h0+(h1-h0)*f+(r()-.5)*14+ring*10,v=Wv(x,n,e),b=Wv(x,n,eb).y-0.5,rad=R*S*Math.abs(a1-a0)/(nc-1)*0.6;part(world,hex,rk[(i*3+ring)%rk.length],v.x,(v.y+b)/2,v.z,rad,v.y-b,rad,1.04);if(ring===2&&moss)part(world,hex,moss,v.x,v.y+0.05,v.z,rad*1.04,0.14,rad*1.04,0);}}
"""
KITJS = KITJS + VEIL
WH=sys.argv[1]; AT='https://www.alltrails.com/trail/us/'
_j=json.load(open('/mnt/files/gtb/data/spp_pm.json'))
SEL=json.load(open('/mnt/files/gtb/data/sel_pm.json'))
def photos(slug):
    o={}
    for g in ('animal','flower'):
        o[g]={}
        for k,i in _j['SPX'][slug][g].items():
            q=f'{i}x' if f'{i}x' in SEL else str(i); o[g][k]=[_j['SPP'][q][t] for t in SEL[q] if t<len(_j['SPP'][q])]
    return o
BAD=set(json.load(open('/mnt/files/gtb/data/bad_pm.json'))) if os.path.exists('/mnt/files/gtb/data/bad_pm.json') else set()
PICK=json.load(open('/mnt/files/gtb/data/pick_pm.json'))
MOSS=['#5F7F3C','#6E8F47','#4F6B35']
def run(slug,folder,title,where,p,R,ST,names,TR,GRID,STEP,ve,ridge,trees,creeks,CL,LMF,clear,EX,an,wild,ws,ov,links,az,desc,pal=None,extra_an=''):
    st=snap_stops(p,R,ST); stops=mkst(st,names); stops,order=renumber(p,R,stops); print(order)
    for t in TR: t['anchors']=p.anchors(R[t['id']],t.pop('every',70)); t['color']='--t'+t['id']
    finish_trails(p,R,TR,stops)
    b64,NX,NN=p.dem_b64(*GRID,STEP=STEP); print('grid',NX,NN,p.grid.min(),p.grid.max())
    pd=STEP
    EXTRA=dict(EX); a=animals(p,R,an)
    if extra_an: a=a[:-2]+',\n '+extra_an+'\n]'
    cfg=dict(title=title,aria=where,h1=title,canyons=creeks,trails=TR,stops=stops,order=order,species=list(EXTRA),species_extra=EXTRA,flora={t['id']:list(EXTRA) for t in TR},wild=wild,wild_sum=ws,grid=GRID,step=STEP,dem_b64=b64,tile=(GRID[0]+pd,GRID[1]-pd,GRID[2]+pd,GRID[3]-pd),ve=ve,ridge_ft=ridge,trees=trees,landmarks=falls_landmarks(KITJS+CL),animals_js=a,overview=ov,links=links,viewaz=az,stop_photos=stop_ph(slug,stops))
    if pal: cfg['palette']=pal
    q=photos(slug); cfg['animal_photos']=q['animal']; cfg['flower_photos']=q['flower']
    out=finalize(folder,cfg,LMF,clear,title,desc); stats(slug,R); print('OK',out)
def SF(a,b,o): return 'stairFall(%s,%s,{%s});\n'%(json.dumps(a),json.dumps(b),o)
NOTE=' Terrain from USGS elevation data, stylized; not for navigation.'

if WH=='proxy':
    p=Park('proxy',44.1676,-121.9277)
    R={'A':route_xy(p,(272,91),(737,-1201),(981,-1576),(742,-1230),(400,-1500),(-21,-1547),(-198,-1866),(-21,-1547),(25,142),(272,91))}
    Park.smooth_E(R['A'],7); p.describe(R['A'],'A'); G=(-950,1750,-2750,950)
    CL="""
  // Lower Proxy Falls (photos): narrow at the top, splitting around a hump of green moss and spreading into a wide veil
  veilFall([62,-2150],[-72,-1958],{e0:3385,e1:3117,w0:70,w1:215,nr:15,lift:0.55,pool:60,rock:%s,st:[[-0.15,-0.72,0.2,0.26],[0.1,0.66,0.22,0.3],[0.0,-0.28,0.1,0.13],[0.05,0.16,0.08,0.12]]});
  // Upper Proxy Falls (photo): two strands tumbling down a mossy slope
  veilFall([1090,-1835],[985,-1628],{e0:3375,e1:3226,w0:60,w1:125,nr:12,lift:0.5,pool:40,seed:8,rock:%s,st:[[-0.3,-0.6,0.24,0.28],[0.3,0.55,0.26,0.32]]});
"""%(json.dumps(MOSS),json.dumps(MOSS+['#7A7F6C']))
    run('proxy','proxy-falls','Proxy Falls','Proxy Falls in the Three Sisters Wilderness near McKenzie Bridge, Oregon',p,R,
     {'A1':(272,91,'A'),'A2':(660,-600,'A'),'A3':(981,-1576,'A'),'A4':(-198,-1866,'A'),'A5':(*p.at_mile(R['A'],1.22)[0],'A')},
     [('A1','A','Proxy Falls Trailhead','The trail starts right off the McKenzie Highway (Oregon 242). Follow the loop in the direction the signs point, which keeps the narrow path from getting crowded. A recreation pass is required to park.'),
      ('A2','A','Across the lava','The first stretch crosses an open field of rough black lava. It came from cinder cones near North Sister and filled the floor of a canyon that glaciers had carved.'),
      ('A3','A','Upper Proxy Falls','A short side path climbs to a spring-fed waterfall tumbling down a steep, mossy slope. The pool at the bottom has no stream leaving it. The water just sinks down into the lava.'),
      ('A4','A','Lower Proxy Falls','Proxy Creek spreads into a wide white veil over a wall of bright green moss, about 226 feet high. This side path ends at a view of it through the trees.'),
      ('A5','A','Back through the forest','The way back winds through firs and hemlocks and over older lava covered in moss.')],
     [dict(id='A',name='Proxy Falls Loop',short='Proxy Falls',official=1.6,unit='loop',route='Loop',time='1–1.5 hr',level='Moderate',every=60,desc='Over an old lava flow and through mossy forest, with two short side paths to two very different waterfalls. Easy distance, but the lava is rough underfoot.')],
     G,20,1.0,99999,'conifer',[dict(id='px',**p.creek(['530634031'],G,minor=False,every=60)),dict(id='pu',**p.creek(['530634033'],G,minor=True,every=60)),dict(id='wb',**p.creek(['1160031307'],G,minor=True,every=60))],CL,(),
     [(-20,-2040,200),(1030,-1720,170),(-190,-1880,90)],
     [sp('beargrass','Beargrass','Xerophyllum tenax','#FBF6E3','spike',[6,7],'Tall stalks topped with a big creamy puff of tiny flowers. It is a lily relative, not a grass.'),
      sp('sugarstick','Sugarstick','Allotropa virgata','#E04A5E','spike',[5,6,7,8],'A red and white striped plant that looks like a candy cane. It has no green at all and gets its food from fungi underground. People record it here more than any other plant.',350),
      sp('pipsissewa','Pipsissewa','Chimaphila umbellata','#F2A7BD','cup',[6,7,8],'Small nodding pink flowers over shiny, toothed evergreen leaves on the forest floor.'),
      sp('rhody','Pacific rhododendron','Rhododendron macrophyllum','#E58BB6','dome',[5,6,7],'A tall evergreen shrub with big round clusters of pink flowers.'),
      sp('bunchberry','Western bunchberry','Cornus unalaschkensis','#FDFCF3','cup',[5,6,7],'A tiny dogwood only a few inches tall, with four white petal-like bracts and then bright red berries.',400,[8,9]),
      sp('twinflower','Twinflower','Linnaea borealis','#F4B6C6','tube',[6,7],'Pairs of tiny pink bells on one thin stem, trailing over moss and logs.')],
     [('squirrel','A',0.12,1,90,'at'),('chipmunk','A',0.06,-1,90,'at'),('deer','A',0.75,1,220,'path'),('snake','A',0.9,-1,70,'at'),('squirrel','A',0.62,-1,110,'at')],
     ['squirrel','chipmunk','deer','snake','nutcracker'],
     {'squirrel':('Douglas’s squirrel','A small, loud native tree squirrel that drops cones from the firs and scolds people walking by.'),'chipmunk':('Siskiyou chipmunk','A dark, stripy chipmunk of the Oregon Cascades that runs along the lava and logs.'),'deer':('Black-tailed deer','The mule deer of the western Cascades, often seen at the edge of the forest early and late in the day.'),'snake':('Northwestern garter snake','A small, harmless snake with a bright stripe that hunts slugs in damp places.'),'nutcracker':('Canada jay','A soft gray, curious bird that follows hikers. It is the animal people record most often here. Please don’t feed it.')},
     dict(h2='Two waterfalls and a lava field',p='Proxy Falls is in the Three Sisters Wilderness in Oregon’s Willamette National Forest, off the old McKenzie Highway. Glaciers cut this canyon, then lava filled the bottom of it. Two waterfalls come down the walls, and one of them disappears into the lava at its foot. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A4 is the fourth stop.',wild_h='Wildlife in the forest and lava',note='Proxy Falls is in the Three Sisters Wilderness, Willamette National Forest (USDA Forest Service). The McKenzie Highway (Oregon 242) is closed in winter, so the trailhead can only be reached once it reopens; check tripcheck.com first. A recreation pass is required at the trailhead.'+NOTE),
     {'A':[('Proxy Falls Trail 3532 · USDA Forest Service','https://www.fs.usda.gov/r06/willamette/recreation/trails/proxy-falls-trail-3532'),('Proxy Falls · Wikipedia','https://en.wikipedia.org/wiki/Proxy_Falls'),('Proxy Falls Loop · AllTrails',AT+'oregon/proxy-falls')]},{'all':-2.9,'A':-2.9},
     'Proxy Falls near McKenzie Bridge, Oregon: the loop over old lava to Upper and Lower Proxy Falls as an interactive 3D map with stops, wildlife and wildflowers.')

if WH=='chittenango':
    p=Park('chittenango',42.9785,-75.8415)
    R={'A':route_xy(p,(-288,-193),(-201,-31),(-203,38),(-263,91),(-206,179),(-205,354),(-166,404),(199,361),(199,336),(100,-95),(-19,-227),(-84,-229),(-177,-290),(-288,-193))}
    Park.smooth_E(R['A'],5); p.describe(R['A'],'A'); G=(-1050,1000,-1000,1050)
    RK=['#8B8474','#7A7465','#9A927F','#6C6658']
    CL="\n  veilFall([-16,74],[-76,206],{e0:826,e1:722,w0:88,w1:165,nr:9,lift:0.5,pool:45,seed:4,rock:%s,st:[[-0.55,-0.72,0.16,0.2],[-0.1,-0.22,0.2,0.24],[0.3,0.32,0.18,0.24],[0.68,0.8,0.1,0.14]]});\n"%json.dumps(RK)+"""
  // footbridge at the foot of the falls: a plain wooden span across the creek
  {const a=G(-166,404),b=G(199,361),L=Math.hypot(b.x-a.x,b.z-a.z);const c=Wv(-150,375,722);const q=part(world,box,"#A9825A",c.x,c.y+0.35,c.z,120*S,0.1,14*S,1.04);rot(q,0,0.12,0);[-1,1].forEach(k=>{const r=part(world,box,"#8C6A47",c.x,c.y+0.62,c.z+k*6*S,120*S,0.06,0.05,0);rot(r,0,0.12,0);});}
"""
    LMF=[dict(x0=10,n0=-35,e0=890,x1=-12,n1=62,e1=828,w=46,wx=1.7,R=88,cols=17,arc=110,taper=0.18,out=0.16,moss='#6E8F4E',rock=RK)]
    run('chittenango','chittenango-falls','Chittenango Falls','Chittenango Falls State Park near Cazenovia, New York',p,R,
     {'A1':(-288,-193,'A'),'A2':(-203,38,'A'),'A3':(-206,179,'A'),'A4':(-166,404,'A'),'A5':(199,340,'A'),'A6':(-19,-227,'A')},
     [('A1','A','Falls parking area','The park is open from sunrise to sunset, and there is a vehicle fee in season. Restrooms and picnic tables are up here at the top.'),
      ('A2','A','Upper overlook','The first look down into the gorge. You can hear the falls before you see them.'),
      ('A3','A','Middle overlook','Stone steps zigzag down the side of the gorge to a view straight across at the falls. The rock walls are about 400 million years old.'),
      ('A4','A','Footbridge and the falls','Stand in the middle of the bridge and Chittenango Falls is right in front of you. The creek drops 167 feet, first in one narrow fall and then spread out wide over steps of rock.'),
      ('A5','A','East side of the gorge','A small path climbs back up through the woods on the other side of the creek.'),
      ('A6','A','Top of the falls','The creek runs flat and shallow here, then goes over the edge. Stay well back from the edge.')],
     [dict(id='A',name='Chittenango Falls Gorge Loop',short='Gorge loop',official=0.5,unit='loop',route='Loop',time='30–45 min',level='Moderate',every=35,desc='Down one side of the gorge on steps, over a footbridge in front of the waterfall, and up the other side. Short but steep, and slippery when wet.')],
     G,15,1.15,99999,'east',[dict(id='cc',**p.creek(['620186151'],G,minor=False,every=40))],CL,LMF,
     [(-10,30,170),(-60,200,130),(-150,375,110),(-206,179,40)],
     [sp('spleenwort','Maidenhair spleenwort','Asplenium trichomanes','#5E8E45','fern',[],'A tiny fern with round leaflets on thin black stems, growing out of cracks in the limestone. It is the plant people record most often here.',200),
      sp('leafcup','Leafcup','Polymnia canadensis','#FBF8E8','cup',[6,7,8,9],'A tall plant of rocky, shady slopes with soft lobed leaves and small pale flowers.',250),
      sp('praspberry','Purple-flowered raspberry','Rubus odoratus','#C6458A','cup',[6,7,8],'A shrub with maple-like leaves and big rose-purple flowers along the path.',300,[7,8,9]),
      sp('jewelweed','Pale jewelweed','Impatiens pallida','#F5DC62','tube',[7,8,9],'Dangling yellow flowers in damp ground. The ripe seed pods pop open when you touch them.',250),
      sp('bulbletfern','Bulblet fern','Cystopteris bulbifera','#7FAE5A','fern',[],'A long, tapering fern that hangs from wet rock and drops tiny bulbs that grow into new ferns.',200)],
     [('chipmunk','A',0.06,1,60,'at'),('snake','A',0.62,1,40,'at'),('squirrel','A',0.95,1,70,'at'),('fox','A',0.75,1,220,'at'),('chipmunk','A',0.8,1,60,'at')],
     ['chipmunk','snake','squirrel','fox','turtle'],
     {'chipmunk':('Eastern chipmunk','A small striped squirrel that darts between the rocks along the steps.'),'snake':('Common garter snake','A harmless striped snake that suns itself by the path.'),'squirrel':('American red squirrel','A small rusty squirrel of the hemlocks that chatters at anyone who gets close.'),'fox':('Red fox','A rusty-orange fox with a white tail tip, usually out at dawn and dusk.'),'turtle':('Common snapping turtle','A big, old-looking turtle of slow water. Leave it plenty of room.')},
     dict(h2='One snail, one waterfall',p='Chittenango Falls State Park is between Cazenovia and Chittenango in central New York. A short loop goes down into the gorge, across a footbridge in front of the falls, and back up. The spray zone here is the only place on Earth where the Chittenango ovate amber snail lives in the wild, so please stay on the path. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A4 is the footbridge.',wild_h='Wildlife in the gorge',note='Chittenango Falls State Park, New York State Parks. Open sunrise to sunset. Steps can be icy or closed in winter, so check with the park first. The Chittenango ovate amber snail is a threatened species: never go off the path or climb near the falls.'+NOTE),
     {'A':[('Chittenango Falls State Park · New York State Parks','https://parks.ny.gov/visit/state-parks/chittenango-falls-state-park'),('Chittenango Falls State Park · Wikipedia','https://en.wikipedia.org/wiki/Chittenango_Falls_State_Park'),('Chittenango Falls · AllTrails',AT+'new-york/chittenango-falls--2')]},{'all':-2.85,'A':-2.85},
     'Chittenango Falls State Park near Cazenovia, New York: the short gorge loop and the 167-foot waterfall as an interactive 3D map with stops, wildlife and plants.',extra_an='{k:"turtle",at:[-430,480]}')

if WH=='toketee':
    p=Park('toketee',43.2640,-122.4275)
    R={'A':route_xy(p,(26,14),(-1587,-107),(26,14))}; Park.smooth_E(R['A'],7); p.describe(R['A'],'A'); G=(-2800,950,-1550,1250)
    RK=['#9A8B74','#857866','#75695A','#A89A82']
    LMF=[dict(x0=-1490,n0=-346,e0=2392,x1=-1572,n1=-314,e1=2350,w=30,wx=2.4,R=70,cols=9,arc=60,taper=0.0,out=0.2,moss='#5E8A46',rock=RK),
         dict(x0=-1600,n0=-302,e0=2350,x1=-1775,n1=-232,e1=2232,w=40,wx=3.0,R=150,cols=13,arc=62,taper=0.0,out=0.14,moss='#5E8A46',rock=RK)]
    CT="""
  // the tall basalt columns on both sides of the plunge pool (photos)
  colWall([-1728,-251],172,1.95,0.42,1.75,12,2420,2395,2225,%s,"#5E8A46");colWall([-1728,-251],172,1.95,-0.42,-1.75,12,2425,2385,2225,%s,"#5E8A46");
"""%(json.dumps(RK),json.dumps(RK))
    P_=R['A']['pts']; h=len(P_)//2; f=lambda t:(*P_[int(h*t)],'A')
    run('toketee','toketee-falls','Toketee Falls','Toketee Falls on the North Umpqua River, Oregon',p,R,
     {'A1':(26,14,'A'),'A2':f(0.35),'A3':f(0.62),'A4':(-1587,-107,'A')},
     [('A1','A','Toketee Falls Trailhead','The parking area is off Toketee-Rigdon Road, next to a huge old wooden water pipe that is part of the North Umpqua Hydroelectric Project. It sometimes leaks, so you may get sprayed.'),
      ('A2','A','Along the North Umpqua','The trail follows the river under old Douglas-firs, western redcedars, bigleaf maples and Pacific yews. The water squeezes through a narrow rock gorge just below.'),
      ('A3','A','Stairs and a bench','There are nearly 200 steps on this short trail, going up and then down, with a bench about halfway.'),
      ('A4','A','Viewing platform','A wooden platform in the trees looks across at the falls. The river drops 40 feet, turns in a hidden pool, then falls 80 feet past tall columns of basalt into a green pool. Please don’t climb the fence. People have been badly hurt and killed going down there.')],
     [dict(id='A',name='Toketee Falls Trail',short='Toketee Falls',official=0.8,unit='round trip',route='Out and back',time='40 min–1 hr',level='Moderate',every=60,desc='A short walk with nearly 200 steps through old forest above the North Umpqua River, ending at a platform that looks straight at the falls. Back the same way.')],
     G,22,1.15,99999,'conifer',[dict(id='nu',**p.creek(['122289156'],G,minor=False,every=60))],CT,LMF,
     [(-1640,-290,260),(-1800,-220,230),(-1900,-200,150),(-1620,-120,110)],
     [sp('skunkcabbage','Western skunk cabbage','Lysichiton americanus','#F4DF3F','spike',[3,4,5],'Huge leaves and a bright yellow hood in the wettest spots. People record it here more than any other plant.',350),
      sp('rhody','Pacific rhododendron','Rhododendron macrophyllum','#E58BB6','dome',[5,6],'A tall evergreen shrub with big round clusters of pink flowers under the firs.'),
      sp('fairyslipper','Fairy-slipper','Calypso bulbosa','#D97BC0','cup',[4,5],'A tiny pink-purple orchid with a single leaf, easy to miss in the moss. Please don’t pick it, it won’t grow back.',350),
      sp('stonecrop','Broad-leaved stonecrop','Sedum spathulifolium','#F5D84A','cup',[5,6,7],'Yellow star-shaped flowers over tight, powdery gray rosettes that grow right on the rock.',300),
      sp('dogwood','Pacific dogwood','Cornus nuttallii','#FDFCF3','cup',[4,5],'A small tree that lights up the dark forest with big white blooms in spring.',450,[9,10]),
      sp('twinflower','Twinflower','Linnaea borealis','#F4B6C6','tube',[5,6,7],'Pairs of tiny pink bells on one thin stem, trailing over moss and logs.')],
     [('deer','A',0.16,1,260,'path'),('bear','A',0.3,1,480,'at'),('snake','A',0.06,-1,60,'at'),('deer','A',0.4,1,330,'at')],
     ['deer','bear','snake','steller','kingfisher','eagle','heron'],
     {'deer':('Black-tailed deer','The mule deer of western Oregon, often near the road and river early and late in the day.'),'bear':'Black bears live in these forests and have been recorded close by. Make some noise and keep food packed away.','snake':('Northwestern garter snake','A small, harmless snake with a bright stripe that hunts slugs in damp places.'),'steller':('Steller’s jay','A crested dark-blue jay and the animal people record most often here. Please don’t feed it.'),'kingfisher':('Belted kingfisher','A shaggy-headed blue bird that rattles as it flies up and down the river.'),'eagle':('Bald eagle','Sometimes seen over the river and Toketee Lake, looking for fish.'),'heron':('Great blue heron','A tall gray-blue bird that stands very still in the shallows, waiting for fish.')},
     dict(h2='A waterfall between stone columns',p='Toketee Falls is on the North Umpqua River in Oregon’s Umpqua National Forest, east of Roseburg. The river cut a gorge through an old lava flow, and as that lava cooled it cracked into tall columns. The falls drop between them in two steps. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A4 is the viewing platform.',wild_h='Wildlife along the river',note='Toketee Falls Trail 1495 is in the Umpqua National Forest (USDA Forest Service), off Oregon 138 at milepost 58.6. The trail ends at the platform; there is no safe way to the bottom. Stairs can be icy in winter. Dogs and kids should stay close.'+NOTE),
     {'A':[('Toketee Falls Trail · USDA Forest Service','https://www.fs.usda.gov/r06/umpqua/recreation/trails/toketee-falls-trail'),('Toketee Falls · AllTrails',AT+'oregon/toketee-falls')]},{'all':-1.95,'A':-1.95},
     'Toketee Falls near Idleyld Park, Oregon: the short stair trail above the North Umpqua River to a two-step waterfall between basalt columns, as an interactive 3D map.',extra_an='{k:"heron",at:[-2080,-240]}')

if WH=='ohiopyle':
    p=Park('ohiopyle',39.8690,-79.4950)
    fw=[p.xy(q) for q in p.WID['158604737']['p']]; k=len(fw)//8; ring=[fw[(i*k)%len(fw)] for i in range(8)]+[fw[0]]
    R={'A':route_xy(p,(-31,1161),*ring,(-31,1161)),
       'B':route_xy(p,(-2138,-2156),(-1000,-2100),(-33,-2433),(60,-1800),(300,-700),(560,300),(660,396),(175,783),(41,2021),(425,2674),(-1500,1500),(-2172,-2098),(-2138,-2156)),
       'C':route_xy(p,(-573,-5612),(-531,-4552),(-212,-4860),(1207,-4828),(1900,-6000),(1700,-6850),(1220,-7250),(80,-7000),(-573,-5612))}
    for q in R: Park.smooth_E(R[q],7); p.describe(R[q],q)
    G=(-4100,4000,-9000,4250); RK=['#6B5D4E','#5A4D40','#7C6D5B','#4C4137']
    CL='\n'+SF([-105,-400],[-92,-560],"w:300,ns:3,e0:1222,e1:1174,rocks:2,rim:1.15,sides:0.35,rock:%s"%json.dumps(['#8A7A66','#76685A','#9A8A74']))
    LMF=[dict(x0=-2215,n0=-2172,e0=1345,x1=-2075,n1=-2048,e1=1190,w=34,wx=2.8,R=165,cols=17,arc=105,taper=0.2,out=0.3,moss='#6E8F4E',rock=RK)]
    run('ohiopyle','ohiopyle','Ohiopyle','Ohiopyle State Park on the Youghiogheny River, Pennsylvania',p,R,
     {'A1':(-31,1161,'A'),'A2':(-260,-560,'A'),'A3':(-574,-1570,'A'),'A4':(-1404,-900,'A'),'B1':(-2138,-2156,'B'),'B2':(-33,-2433,'B'),'B3':(560,300,'B'),'B4':(41,2021,'B'),'B5':(-1900,600,'B'),'C1':(-573,-5612,'C'),'C2':(1600,-4900,'C'),'C3':(1220,-7250,'C')},
     [('A1','A','Ferncliff trailhead','The loop starts by the Great Allegheny Passage bridge, across the river from town. Signs here tell the story of the old resort hotel that once stood on the peninsula.'),
      ('A2','A','Ohiopyle Falls','The whole Youghiogheny River goes over a wide rock ledge about 20 feet high. This side of the river has one of the closest views.'),
      ('A3','A','Tip of the peninsula','The river bends almost all the way around Ferncliff. The sheltered gorge lets plants grow here that usually live farther south.'),
      ('A4','A','West side of the loop','Rocks and roots along the edge of the gorge, with rapids below. Look for fossils of ancient plants in the flat rock by the water.'),
      ('B1','B','Cucumber Falls','Cucumber Run drops about 30 feet off an overhanging sandstone ledge in one thin veil. Wooden steps go down to the bottom.'),
      ('B2','B','Meadow Run Natural Waterslides','The creek squeezes through smooth sandstone chutes next to the parking lot. People sit down and ride it in summer. Park staff ask everyone to be careful, because the rock is hard and the water is fast.'),
      ('B3','B','Ohiopyle','The small town in the middle of the park, with the falls overlook, the visitor center, food and restrooms.'),
      ('B4','B','High Bridge','The Great Allegheny Passage crosses high above the Youghiogheny on an old railroad bridge. Watch for bikes.'),
      ('B5','B','Great Gorge Trail','A wide, easy path along the side of the gorge that follows an old tramway once used to carry coal.'),
      ('C1','C','Meadow Run trailhead','Start here off Dinnerbell Road. The trail gets a little rocky once it reaches the creek.'),
      ('C2','C','Flat Rock','A big, smooth sheet of sandstone where Meadow Run slides by. A nice place to sit, but very slippery when it is wet.'),
      ('C3','C','Upper Meadow Run','Hemlocks, rhododendrons and small sandstone cliffs line the creek on the far end of the loop.')],
     [dict(id='A',name='Ferncliff Trail',short='Ferncliff',official=1.7,unit='loop',route='Loop',time='1 hr',level='Easy',desc='Around the edge of the Ferncliff Peninsula, a National Natural Landmark with the river on three sides and a close view of Ohiopyle Falls. Muddy after rain.'),
      dict(id='B',name='Great Gorge and Great Allegheny Passage Loop',short='Great Gorge',official=2.8,unit='loop',route='Loop',time='1.5–2 hr',level='Moderate',every=90,desc='Cucumber Falls, the natural waterslides, the town and the high railroad bridge in one loop, closing on an old coal tramway along the gorge.'),
      dict(id='C',name='Meadow Run Loop',short='Meadow Run',official=2.4,unit='loop',route='Loop',time='1.5 hr',level='Moderate',every=90,desc='A shady loop beside Meadow Run, past Flat Rock and through tunnels of rhododendron. Distance measured on the map; AllTrails lists 3 mi for its version.')],
     G,56,1.5,99999,'east',[dict(id='yo',**p.creek(['149069535'],G,minor=False,every=120)),dict(id='mr',**p.creek(['157963714'],G,minor=False,every=100))],CL,LMF,
     [(-100,-470,330),(-2110,-2080,460)],
     [sp('grhododendron','Great rhododendron','Rhododendron maximum','#F2D6E2','dome',[6,7],'A huge evergreen shrub that makes tunnels over the trail, with clusters of pale pink-white flowers. People record it here more than any other plant.'),
      sp('laurel','Mountain laurel','Kalmia latifolia','#F7C9D4','cup',[5,6],'Pennsylvania’s state flower, with pink-white cups that look like tiny umbrellas turned inside out.'),
      sp('cardinalfl','Cardinal flower','Lobelia cardinalis','#E02B2B','spike',[7,8,9],'A bright red spike by the water that hummingbirds love.',300),
      sp('bugbane','Carolina bugbane','Trautvetteria caroliniensis','#FBF9EE','dome',[6,7],'A rare one. Frilly white flowers with no petals, growing in the rocks by the river. Mostly a plant of the mountains farther south.',300),
      sp('gtrillium','Large white trillium','Trillium grandiflorum','#FBFAF4','cup',[4,5],'Three big white petals that slowly turn pink, covering shady slopes in spring.'),
      sp('bluet','Azure bluet','Houstonia caerulea','#A9C6F2','cup',[4,5,6],'Tiny pale blue flowers with a yellow center that grow in soft patches on the ground.')],
     [('deer','B',0.75,-1,420,'path'),('chipmunk','A',0.3,1,170,'at'),('deer','C',0.5,1,420,'at'),('chipmunk','C',0.15,1,170,'at'),('snake','B',0.22,1,110,'at')],
     ['snake','chipmunk','deer','heron','vulture'],
     {'snake':('Common watersnake','A harmless brown-banded snake that suns on the river rocks. It is the animal people record most often here.'),'chipmunk':('Eastern chipmunk','A small striped squirrel that darts between the rocks along the trails.'),'deer':('White-tailed deer','Look for them at the edge of the woods at dawn and dusk.'),'heron':('Great blue heron','A tall gray-blue bird that fishes in the quiet water below the rapids.'),'vulture':('Turkey vulture','A big dark bird that tips from side to side as it glides over the gorge.')},
     dict(h2='Waterfalls all around a bend in the river',p='Ohiopyle State Park is in the Laurel Highlands of southwestern Pennsylvania. The Youghiogheny River drops over Ohiopyle Falls right in the middle of town, then makes a tight loop around the Ferncliff Peninsula. These three trails follow the river and two of its creeks. Click anything on the trail for a quick note.',numbers='Lettered stops belong to one trail: A2 is Ohiopyle Falls and B1 is Cucumber Falls.',wild_h='Wildlife in the gorge',note='Ohiopyle State Park, Pennsylvania DCNR. Free to visit and open all year. Cucumber Falls and its steps get icy in winter, and low trails can flood when the river is high. Never swim above the falls.'+NOTE),
     {'A':[('Hiking at Ohiopyle · Pennsylvania DCNR','https://www.pa.gov/agencies/dcnr/recreation/where-to-go/state-parks/find-a-park/ohiopyle-state-park/hiking'),('Ferncliff Trail · AllTrails',AT+'pennsylvania/ferncliff-peninsula-natural-area')],'B':[('Hiking at Ohiopyle · Pennsylvania DCNR','https://www.pa.gov/agencies/dcnr/recreation/where-to-go/state-parks/find-a-park/ohiopyle-state-park/hiking'),('Great Gorge, Great Allegheny Passage Loop · AllTrails',AT+'pennsylvania/great-gorge-great-allegheny-passage-loop')],'C':[('Hiking at Ohiopyle · Pennsylvania DCNR','https://www.pa.gov/agencies/dcnr/recreation/where-to-go/state-parks/find-a-park/ohiopyle-state-park/hiking'),('Meadow Run Trail · AllTrails',AT+'pennsylvania/meadow-run-trail')]},{'all':0.75,'A':0.5,'B':1.9,'C':0.75},
     'Ohiopyle State Park, Pennsylvania: Ferncliff, the Great Gorge loop with Cucumber Falls, and Meadow Run as an interactive 3D map with stops, wildlife and wildflowers.',extra_an='{k:"heron",at:[-1830,-1050]}')

if WH=='willowriver':
    p=Park('willowriver',45.0175,-92.69)
    H=[(4000,-30),(3620,80),(3000,300),(3047,680),(3878,820),(3868,953)]
    B=[(-1822,-1374),(-841,-1393),(-368,-867),(-273,-648),(-350,500),(934,138),(3047,680),(3878,820)]
    C=[(77,-2090),(414,-1769),(871,-1716),(1200,-900),(1840,-1008),(2310,-633),(3120,-250),(3000,300),(3047,680),(3878,820)]
    R={'A':route_xy(p,*H,(4071,959),(4189,1040),(4528,1405),(4460,1566),(4300,2560),(3992,2030),(3110,1800),(3706,1053),(3868,953),*H[::-1][1:]),'B':route_xy(p,*B,*B[::-1][1:]),'C':route_xy(p,*C,*C[::-1][1:])}
    for q in R: Park.smooth_E(R[q],7); p.describe(R[q],q)
    G=(-3550,6100,-3550,4150); RK=['#A89B82','#95886F','#B5A98F']
    LAKE=json.load(open('/mnt/files/gtb/data/lake_933426.json'))[::5]
    LAKE=[[max(a[0],-2950),a[1]] for a in LAKE]
    LAKE=[a for k,a in enumerate(LAKE) if k==0 or a!=LAKE[k-1]]
    CL='\n'+"\n  lakeAt(%s,742);\n"%json.dumps(LAKE)+SF([4095,760],[3860,845],"w:270,ns:4,e0:812,e1:742,rim:1.12,sides:0.3,f:t=>0.85+0.25*t,rock:%s,pool:95"%json.dumps(RK))
    rv=p.creek(['59945816','59941420'],G,minor=False,every=110)
    run('willowriver','willow-river','Willow River','Willow River State Park near Hudson, Wisconsin',p,R,
     {'1':(3878,820,'ABC'),'A1':(4000,-30,'A'),'A2':(4071,959,'A'),'A3':(4300,2560,'A'),'B1':(-1822,-1374,'B'),'B2':(-273,-648,'B'),'B3':(1900,480,'B'),'C1':(77,-2090,'C'),'C2':(1840,-1008,'C')},
     [('1','ABC','Willow Falls','The Willow River spreads out over wide steps of limestone, one after another, in a gorge with rock walls up to 200 feet high. A bridge crosses just below. In summer people wade in the pools; in winter parts of it freeze.'),
      ('A1','A','Willow Falls Hill parking','The shortest way to the falls. The hill down is short and very steep, and you have to climb it again at the end.'),
      ('A2','A','Stairs and overlooks','A long set of stairs climbs the north side of the gorge to views over the falls and the valley.'),
      ('A3','A','Burkhardt Trail','Up on top the trail loops through prairie and woods. Deer and rabbits are easy to spot here.'),
      ('B1','B','Beach and nature area lot','Start near the beach on Little Falls Lake and walk the paved Little Falls Trail toward the campground.'),
      ('B2','B','Willow Falls Trail','The official trail starts by the campground and follows the edge of the lake and then the river all the way to the falls.'),
      ('B3','B','River bottoms','Flat, shady walking next to the river. Great blue herons fish along here.'),
      ('C1','C','Pioneer Trail','A trail along the edge of the forest above the valley. It passes the graves of some of the early settlers.'),
      ('C2','C','Valley overlook','The trees open and you can see across the Willow River valley before the trail drops toward the falls.')],
     [dict(id='A',name='Burkhardt Trail and Willow Falls',short='Burkhardt',official=2.1,unit='round trip',route='Lollipop loop',time='1–1.5 hr',level='Moderate',every=90,desc='Down the steep hill to the falls, across the bridge, up the stairs to the overlooks and around the Burkhardt loop. Short, but with two real climbs.'),
      dict(id='B',name='Willow Falls Trail',short='Willow Falls',official=3.3,unit='round trip',route='Out and back',time='1.5–2 hr',level='Easy',every=110,desc='The gentle way to the falls, along the lake and the river from the beach. Back the same way.'),
      dict(id='C',name='Pioneer Trail to Willow Falls',short='Pioneer',official=2.4,unit='round trip',route='Out and back',time='1.5 hr',level='Moderate',every=100,desc='Along the forest edge above the valley, then down the hill to the falls. Distance measured on the map; AllTrails lists 3.1 mi for its version.')],
     G,48,2.2,99999,'east',[dict(id='wr',**dict(rv,pts=[q for q in rv['pts'] if q[0]<3900 or q[0]>4330]))],CL,(),
     [(3985,800,430)]+[(a[0],a[1],130) for a in LAKE[::2]]+[(x,n,330) for x,n in ((-3600,-800),(-3000,-600),(-2400,-500),(-1800,-300),(-1300,300),(-800,900),(-300,1000),(100,900))],
     [sp('wgeranium','Wild geranium','Geranium maculatum','#C98AD0','cup',[5,6],'Soft pink-purple flowers all through the spring woods.'),
      sp('bergamot','Wild bergamot','Monarda fistulosa','#C79BE0','dome',[7,8],'A shaggy lavender prairie flower that smells like oregano. Bees and hummingbird moths love it.'),
      sp('columbine','Red columbine','Aquilegia canadensis','#D8452F','tube',[5,6],'Nodding red and yellow flowers growing out of cracks in the gorge walls.',350),
      sp('milkweed','Common milkweed','Asclepias syriaca','#D9A0B8','dome',[6,7,8],'Round pink flower balls, and the plant monarch caterpillars need to grow up.'),
      sp('jackpulpit','Jack-in-the-pulpit','Arisaema triphyllum','#7FA35B','tube',[4,5,6],'A striped green hood with “Jack” standing inside, in damp shady woods.',350,[8,9]),
      sp('quinine','Wild quinine','Parthenium integrifolium','#FBFAF2','dome',[6,7,8],'Flat clusters of white buttons on the restored prairie. It is rare in Wisconsin.')],
     [('deer','B',0.2,1,380,'path'),('deer','C',0.15,-1,360,'at'),('snake','B',0.36,-1,110,'at'),('turkey','A',0.5,1,300,'at')],
     ['deer','snake','turkey','heron','eagle','woodpecker','bluebird','cardinal'],
     {'deer':('White-tailed deer','One of the animals people record most here. Look in the open fields early and late in the day.'),'snake':('Eastern foxsnake','A big, harmless, blotched snake. It shakes its tail in dry leaves and people mistake it for a rattlesnake.'),'turkey':('Wild turkey','Flocks walk the prairie edges, and males fan their tails in spring.'),'heron':('Great blue heron','A tall gray-blue bird that stands very still in the river, waiting for fish.'),'eagle':('Bald eagle','Often seen over the lake and the river, especially in winter.'),'woodpecker':('Pileated woodpecker','A crow-sized woodpecker with a red crest that knocks big holes in old trees.'),'bluebird':('Eastern bluebird','A bright blue bird with a rusty chest that nests along the prairie.'),'cardinal':('Northern cardinal','The males are red all year, which looks amazing against the snow.')},
     dict(h2='A wide waterfall in a limestone gorge',p='Willow River State Park is near Hudson, Wisconsin, not far from the Twin Cities. The Willow River cuts a gorge through old limestone and spreads over it in wide steps. These are three ways to walk to the falls: the short steep one, the easy one by the lake, and the one along the forest. Click anything on the trail for a quick note.',numbers='Stop 1 is Willow Falls, where all three trails meet. Lettered stops belong to one trail.',wild_h='Wildlife in the valley and prairie',note='Willow River State Park, Wisconsin Department of Natural Resources. A vehicle admission sticker is required. Open all year; the hill and stairs get very icy in winter. The popular Nelson Farm loop is left off this map because part of it is not fully mapped yet.'+NOTE),
     {k:[('Hiking at Willow River · Wisconsin DNR','https://dnr.wisconsin.gov/topic/parks/willowriver/recreation/hiking'),(n+' · AllTrails',AT+'wisconsin/'+u)] for k,n,u in (('A','Willow Falls Trail to Burkhardt Trail','willow-falls-trail-to-burkhardt-trail'),('B','Willow Falls Trail','willow-falls-trail-3'),('C','Pioneer Trail and Willow Falls','pioneer-trail-and-willow-falls'))},{'all':-0.95,'A':-1.3,'B':-0.95,'C':-0.9},
     'Willow River State Park near Hudson, Wisconsin: three trails to Willow Falls as an interactive 3D map with stops, wildlife and prairie flowers.',extra_an='{k:"heron",at:[1300,1000]}')
