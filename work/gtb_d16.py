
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
_sp=json.load(open('/mnt/files/gtb_d16/sph16.json'))
KM=dict(palisade=dict(dipper='swift',jay='nutcracker'),ousel=dict(dipper='swift'),sabbaday=dict(grouse='ptarmigan'),kootenai=dict(dipper='swift'))
def photos(slug):
    q=_sp[slug]; return dict(animal={KM.get(slug,{}).get(k,k):v for k,v in q['animal'].items() if k not in('salamander','skink','toad')},flower=q['flower'])
PICK=json.load(open('/mnt/files/gtb_d16/pick16.json'))
MOSS=['#5F7F3C','#6E8F47','#4F6B35']
def run(slug,folder,title,where,p,R,ST,names,TR,GRID,STEP,ve,ridge,trees,creeks,CL,LMF,clear,EX,an,wild,ws,ov,links,az,desc,pal=None,extra_an=''):
    st=snap_stops(p,R,ST); stops=mkst(st,names); stops,order=renumber(p,R,stops); print(order)
    for t in TR: t['anchors']=p.anchors(R[t['id']],t.pop('every',70)); t['color']='--t'+t['id']
    finish_trails(p,R,TR,stops)
    for t in TR:
        A=t['anchors']; B=[A[0]]
        for a in A[1:]:
            if math.dist(a[:2],B[-1][:2])>4: B.append(a)
        print('anchors',len(A),len(B)); t['anchors'][:]=B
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


CUR=open('/home/user/claude/parks/retro.js').read(); CUR='  const RIV=new THREE.MeshBasicMaterial({color:"#8FD0DA",side:THREE.DoubleSide});\n'+CUR[CUR.index('  function poolAt'):CUR.index('  function veilFall')]+CUR[CUR.index('  /* curtainFall'):]+"""
  /* wideRiver: flat water ribbon at surveyed water level; banks and islands that stand higher stay dry */
  function wideRiver(P,w,up){const pos=[],idx=[];P.forEach((a,i)=>{const b=P[Math.min(i+1,P.length-1)],c=P[Math.max(i-1,0)],dx=b[0]-c[0],dn=b[1]-c[1],L=Math.hypot(dx,dn)||1;[-1,1].forEach(s=>{const v=Wv(a[0]-dn/L*s*w/2,a[1]+dx/L*s*w/2,a[2]+(up||3));pos.push(v.x,v.y,v.z);});if(i<P.length-1){const k=i*2;idx.push(k,k+1,k+2,k+1,k+3,k+2);}});
   const g=new THREE.BufferGeometry();g.setAttribute("position",new THREE.Float32BufferAttribute(pos,3));g.setIndex(idx);world.add(new THREE.Mesh(g,RIV));}
"""
AT_=AT
if WH=='palisade':
    p=Park('palisade',45.46867,-110.93881); R={'A':route_xy(p,(116,-58),(1960,225),(116,-58))}; Park.smooth_E(R['A'],9); p.describe(R['A'],'A'); G=(-700,2950,-1050,1300)
    RK=['#C9A765','#B8955A','#D6B878','#A68550','#8E7650']; DK=['#5B5349','#6A6155','#4C463E']
    CL="""
  // Palisade Falls (photo): a thin white veil slides off a wall of tall golden basalt columns, then fans out over darker rock into a boulder slope
  colWall([1957,238],155,0.91,0.10,1.15,13,7372,7322,7195,%s,"#7F9A5A");colWall([1957,238],155,0.91,-0.10,-1.15,13,7376,7318,7195,%s,"#7F9A5A");
  veilFall([2076,331],[1996,269],{e0:7366,e1:7226,w0:26,w1:105,nr:11,lift:0.95,pool:0,seed:6,rock:%s,st:[[-0.05,-0.3,0.5,0.34],[0.2,0.38,0.2,0.22],[-0.3,-0.75,0.12,0.12]]});
  {const r=rng(12);for(let i=0;i<46;i++){const a=0.91+Math.PI+(r()-.5)*2.2,d=20+r()*130,x=1990+Math.sin(a)*d*0.8+(r()-.5)*60,n=262+Math.cos(a)*d*0.8+(r()-.5)*70,q=G(x,n),s=0.14+r()*0.3;const m=part(world,ico,["#8A7F70","#6F665A","#A3957F"][i%%3],q.x,q.y+s*0.3,q.z,s*1.3,s*0.8,s,1.04);rot(m,r(),r()*3,r());}}
"""%(json.dumps(RK),json.dumps(RK),json.dumps(DK))
    P_=R['A']['pts']; h=len(P_)//2; f=lambda t:(*P_[int(h*t)][:2],'A')
    run('palisade','palisade-falls','Palisade Falls','Palisade Falls in Hyalite Canyon near Bozeman, Montana',p,R,
     {'A1':(116,-58,'A'),'A2':f(0.45),'A3':(1851,151,'A'),'A4':(1960,225,'A')},
     [('A1','A','Palisade Falls Trailhead','A picnic area with an accessible restroom, about a mile up a side road from the east shore of Hyalite Reservoir. The last few miles of road are gravel.'),
      ('A2','A','Paved path through the forest','The wide, paved path climbs through spruce and fir. The average grade is about 7 percent, with some steeper bits up to 18 percent.'),
      ('A3','A','Footbridge','A small bridge over the creek that runs down from the falls. The rocks on the slope ahead are a good place to listen for pikas.'),
      ('A4','A','Palisade Falls','The water slides about 80 feet down a wall of tall basalt columns. The columns formed when old lava cooled and cracked. The rocks at the bottom are slippery, especially after rain, so take your time if you go closer.')],
     [dict(id='A',name='Palisade Falls Trail',short='Palisade Falls',official=1.1,unit='round trip',route='Out and back',time='30–45 min',level='Easy',every=60,desc='A short, paved, uphill walk through the forest to an 80-foot waterfall on a wall of stone columns. It has been a National Recreation Trail since 1977. Back the same way.')],
     G,28,1.0,99999,'conifer',[dict(id='pf',**p.creek(['647934154'],G,minor=True,every=60))],CL,(),
     [(2010,280,190),(1960,225,70),(2120,370,130)],
     [sp('glacierlily','Glacier lily','Erythronium grandiflorum','#F4D03A','tube',[5,6],'A nodding yellow lily that comes up right as the snow melts. People record it in this canyon more than any other plant.'),
      sp('fairyslipper','Fairy-slipper','Calypso bulbosa','#D97BC0','cup',[5,6],'A tiny pink-purple orchid with a single leaf, easy to miss in the moss. Please don’t pick it, it won’t grow back.',350),
      sp('rgeranium','Richardson’s geranium','Geranium richardsonii','#F3E6EE','cup',[6,7,8],'A white geranium with thin purple lines that guide bees to the middle.'),
      sp('ycolumbine','Yellow columbine','Aquilegia flavescens','#F3E08A','tube',[6,7,8],'Pale yellow nodding flowers with long spurs, in cool damp spots.',350),
      sp('pipsissewa','Pipsissewa','Chimaphila umbellata','#F2A7BD','cup',[7,8],'Small nodding pink flowers over shiny, toothed evergreen leaves on the forest floor.'),
      sp('baneberry','Red baneberry','Actaea rubra','#FBFAF0','dome',[5,6],'A fluffy white flower cluster that turns into shiny red or white berries. The berries are poisonous, so just look.',400,[7,8])],
     [('pika','A',0.47,1,70,'at'),('squirrel','A',0.12,1,90,'at'),('deer','A',0.25,-1,330,'path'),('goat','A',0.44,-1,560,'at'),('squirrel','A',0.34,1,110,'at')],
     ['pika','squirrel','deer','goat','nutcracker','eagle','swift'],
     {'pika':('American pika','A round-eared, hamster-sized relative of rabbits that lives in rock piles. If you hear a short squeak near the falls, that’s probably one.'),'squirrel':('American red squirrel','A small, loud squirrel that chatters from the spruces and piles up cones for winter.'),'deer':('Mule deer','Big-eared deer, often near the road and reservoir early and late in the day.'),'goat':('Mountain goat','Seen on the high cliffs above the canyon. Bring binoculars, because it will probably just be a white dot.'),'nutcracker':('Canada jay','A soft gray, curious bird that follows hikers. It’s one of the animals people record most often here. Please don’t feed it.'),'eagle':('Bald eagle','Sometimes seen over Hyalite Reservoir, looking for fish.'),'swift':('American dipper','A round gray bird that walks underwater in fast creeks to find insects.')},
     dict(h2='A thin waterfall on a wall of stone columns',p='Palisade Falls is in Hyalite Canyon, in the Custer Gallatin National Forest south of Bozeman, Montana. It’s a short walk on a paved path, so it’s a good one for little kids and grandparents too. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A4 is the waterfall.',wild_h='Wildlife in the canyon',note='Palisade Falls is in the Custer Gallatin National Forest (USDA Forest Service). Hyalite Canyon Road closes to cars every spring, usually April 1 to May 15. Snow and ice can stay on the path into May. This is bear country, so carry bear spray. There is no cell service.'+NOTE),
     {'A':[('Palisade Falls · National Recreation Trails','https://nrtapplication.org/trails/palisade-falls'),('Palisade Falls · AllTrails',AT+'montana/palisade-falls')]},{'all':-0.95,'A':-0.95},
     'Palisade Falls in Hyalite Canyon near Bozeman, Montana: the short paved trail to an 80-foot waterfall on basalt columns, as an interactive 3D map with stops, wildlife and wildflowers.')

if WH=='ousel':
    p=Park('ousel',45.24407,-111.33234); R={'A':route_xy(p,(-16,10),(-1789,-1402),(-16,10))}; Park.smooth_E(R['A'],21); p.describe(R['A'],'A'); G=(-3150,800,-2500,900)
    print('el',[(q,round(p.elev(*q))) for q in ((-2150,-1680),(-2088,-1582),(-2020,-1545),(-1947,-1507),(-1900,-1490),(-1850,-1470),(-1789,-1402))])
    RK=['#6B6457','#5A5348','#7B7364','#5E7A3C','#4B443B']
    CL="""
  // Ousel Falls (photo): a broad white curtain that steps down over dark, flat layers of rock, with mossy walls on both sides
  veilFall([-2030,-1552],[-1925,-1498],{e0:6655,e1:6532,w0:88,w1:165,nr:10,lift:0.5,pool:55,seed:4,rock:%s,st:[[-0.42,-0.5,0.3,0.34],[0.12,0.08,0.3,0.32],[0.58,0.62,0.2,0.26],[-0.8,-0.86,0.07,0.1]]});
  [[-1,[-2005,-1625]],[1,[-2040,-1440]]].forEach(([s,c])=>{const r=rng(5);for(let i=0;i<9;i++){const x=c[0]+i*13,n=c[1]+i*(s<0?7:5),g=G(x,n),v=Wv(x,n,6650-i*9);if(v.y>g.y-0.2)part(world,box,["#6B6457","#5A5348","#7B7364"][i%%3],v.x,(v.y+g.y)/2-0.2,v.z,0.5,Math.max(0.4,v.y-g.y+0.5),0.5,1.03);}});
  // wooden footbridges over the South Fork
  [[-642,-856,0.5],[-1621,-1225,0.45]].forEach(([x,n,a])=>{const q=G(x,n);const b=part(world,box,"#A9825A",q.x,q.y+0.35,q.z,1.5,0.1,0.34,1.04);rot(b,0,a,0);[-1,1].forEach(k=>{const r=part(world,box,"#8C6A47",q.x+Math.sin(a)*k*0.16,q.y+0.6,q.z+Math.cos(a)*k*0.16,1.5,0.06,0.04,0);rot(r,0,a,0);});});
"""%json.dumps(RK)
    run('ousel','ousel-falls','Ousel Falls','Ousel Falls Park in Big Sky, Montana',p,R,
     {'A1':(-16,10,'A'),'A2':(-642,-856,'A'),'A3':(-913,-1205,'A'),'A4':(-1621,-1225,'A'),'A5':(-1789,-1402,'A')},
     [('A1','A','Ousel Falls Trailhead','The parking lot has signs and brochures about the plants, animals and the river. You start high and walk down into the ravine, so save some energy for the climb back.'),
      ('A2','A','First bridge','The trail crosses the South Fork of the West Fork of the Gallatin River, which is a very long name for a pretty small river.'),
      ('A3','A','Along the ravine','The path goes up and down above the water through spruce and fir. Early summer is best for flowers.'),
      ('A4','A','Second bridge','Little plaques on this bridge have the names of people who helped pay to take care of the trail.'),
      ('A5','A','Ousel Falls','A wide, 100-foot waterfall that steps down over flat layers of rock. Side paths go to the bottom of the falls and to an overlook. It’s loudest when the snow melts in early summer.')],
     [dict(id='A',name='Ousel Falls Park Trail',short='Ousel Falls',official=1.6,unit='round trip',route='Out and back',time='45 min–1 hr',level='Easy',every=75,desc='Down into the South Fork ravine, over footbridges and along the river to a 100-foot waterfall. Back the same way, with a climb at the end.')],
     G,30,1.0,99999,'conifer',[dict(id='sf',**p.creek(['39278277'],G,minor=False,every=70))],CL,(),
     [(-1975,-1525,190),(-1870,-1470,150),(-1789,-1402,130),(-1690,-1360,110)],
     [sp('ycolumbine','Yellow columbine','Aquilegia flavescens','#F3E08A','tube',[6,7,8],'Pale yellow nodding flowers with long spurs, in cool damp spots.',350),
      sp('sgeranium','Sticky geranium','Geranium viscosissimum','#D86BA8','cup',[6,7,8],'Bright pink-purple flowers on sticky, hairy stems. Elk and deer like to eat it.'),
      sp('glacierlily','Glacier lily','Erythronium grandiflorum','#F4D03A','tube',[5,6],'A nodding yellow lily that comes up right as the snow melts.'),
      sp('fireweed','Fireweed','Chamaenerion angustifolium','#D14A9A','spike',[7,8],'Tall magenta spikes that bloom from the bottom up. When the top flowers open, summer is almost over.'),
      sp('twinflower','Twinflower','Linnaea borealis','#F4B6C6','tube',[6,7],'Pairs of tiny pink bells on one thin stem, trailing over moss and logs.'),
      sp('lflax','Lewis flax','Linum lewisii','#7FA6E8','cup',[6,7],'Sky-blue flowers that open in the morning and drop their petals by afternoon. Named after Meriwether Lewis.')],
     [('moose','A',0.36,1,330,'at'),('elk','A',0.1,1,430,'path'),('fox','A',0.2,-1,260,'at'),('bear','A',0.3,-1,620,'at')],
     ['swift','elk','moose','bear','fox','magpie'],
     {'swift':('American dipper','The falls are named after this bird. An old name for it is the water ousel. It’s round and gray, bobs up and down on wet rocks, and walks underwater to find insects. People record it here more than any other animal.'),'elk':'Elk graze the open slopes around Big Sky, mostly early and late in the day.','moose':'Moose like the willows along the river. They can be more dangerous than bears, so give them lots of space.','bear':('Black bear','Black bears are seen around here, and grizzlies have been recorded in the area too. Carry bear spray and make some noise.'),'fox':('Red fox','A rusty-orange fox with a white tail tip, usually out at dawn and dusk.'),'magpie':('Black-billed magpie','A black and white bird with a very long tail that shines blue-green in the sun.')},
     dict(h2='A waterfall named after a bird that walks underwater',p='Ousel Falls Park is in Big Sky, Montana. The trail goes down into a ravine, follows the South Fork and ends at a 100-foot waterfall. The name comes from the American dipper, a small gray bird people used to call the water ousel. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A5 is the waterfall.',wild_h='Wildlife in the ravine',note='The trail is taken care of by the Big Sky Community Organization and is open all year. It isn’t groomed in winter and gets icy, so bring traction. Dogs need a leash. Carry bear spray.'+NOTE),
     {'A':[('Ousel Falls Trail · Big Sky Community Organization','https://bsco.org/trails/ousel-falls-trail/'),('Ousel Falls Park Trail · AllTrails',AT+'montana/ousel-falls-park-trail')]},{'all':2.1,'A':2.1},
     'Ousel Falls in Big Sky, Montana: the park trail down the South Fork ravine to a 100-foot waterfall, as an interactive 3D map with stops, wildlife and wildflowers.')

if WH=='sabbaday':
    p=Park('sabbaday',43.99739,-71.39323); R={'A':route_xy(p,(2,-2),(-852,-937),(-731,-1148),(-800,-1279),(-838,-1330),(-852,-937),(2,-2))}; Park.smooth_E(R['A'],9); p.describe(R['A'],'A'); G=(-1900,1000,-2350,750)
    RK=['#B99C78','#A78A69','#C8AE8B','#95795B']
    CL="""
  // Sabbaday Falls (photo): a white spout drops straight from a notch into a round stone bowl, then turns and slides into a second pool, between smooth tan ledges with mossy tops
  {const RK=%s,ux=0.30,un=0.954,px=un,pn=-ux,th=Math.atan2(pn,px),c=[-668,-1262],at=(u,d,e)=>Wv(c[0]+px*u+ux*d,c[1]+pn*u+un*d,e),r=rng(21);
   const led=(u,d,w,dp,e0,e1,k,moss)=>{const a=at(u,d,e0),b=at(u,d,e1),h=b.y-a.y;const m=part(world,box,RK[k%%4],a.x,a.y+h/2,a.z,w*S,h,dp*S,1.03);rot(m,0,th,0);if(moss){const q=part(world,box,"#7FA04E",a.x,b.y+0.06,a.z,w*S*0.96,0.14,dp*S*0.9,1.02);rot(q,0,th,0);}};
   const B=1412;[-1,1].forEach(s=>{led(s*40,-30,52,60,B,1486,s+1,1);led(s*50,14,44,40,B,1462+s*4,s+2,1);led(s*58,50,40,36,B,1442-s*3,s+3,1);led(s*54,84,36,30,B,1428,s+1,0);if(s>0){led(s*92,-24,56,70,B,1456,s+2,1);led(s*96,36,40,50,B,1438,s+1,1);}});
   led(0,-46,34,40,B,1474,2,0);led(0,-12,30,14,B,1440,0,0);
   const spout=(u0,u1,d0,d1,e0,e1,w0,w1)=>{const N=12,pos=[],uv=[],idx=[];for(let i=0;i<=N;i++){const t=i/N,d=d0+(d1-d0)*Math.sqrt(t),u=u0+(u1-u0)*t,w=(w0+(w1-w0)*t)/2;[-1,1].forEach(k=>{const v=at(u+k*w,d,e0+(e1-e0)*t);pos.push(v.x,v.y+0.1,v.z);uv.push((k+1)/2,(1-t)*2);});if(i<N){const a=i*2;idx.push(a,a+1,a+2,a+1,a+3,a+2);}}const g=new THREE.BufferGeometry();g.setAttribute("position",new THREE.Float32BufferAttribute(pos,3));g.setAttribute("uv",new THREE.Float32BufferAttribute(uv,2));g.setIndex(idx);const m=new THREE.Mesh(g,FOAM);m.renderOrder=3;world.add(m);};
   led(0,16,54,44,B,1431,3,0);led(0,62,46,44,B,1419,1,0);
   spout(0,0,-66,-24,1475,1474.5,22,20);spout(0,0,-25,2,1474,1433,18,24);spout(4,14,34,46,1432,1421,20,30);spout(14,20,80,92,1420,1413,26,36);
   [[0,16,24,17,1432],[10,62,20,17,1420],[16,110,34,24,1413]].forEach(([u,d,a,b,e])=>{const v=at(u,d,e),m=part(world,new THREE.CylinderGeometry(1,1,0.1,24),"#8FD0DA",v.x,v.y+0.08,v.z,a*S,1,b*S,1.03,false);rot(m,0,th,0);});mistAt(at(0,6,1434),5,0.2);}
  // wooden railing and steps beside the gorge
  [[-774,-1149],[-749,-1187],[-775,-1232],[-800,-1279]].forEach((a,i,A)=>{const q=G(a[0]-9,a[1]);part(world,box,"#8C6A47",q.x,q.y+0.35,q.z,0.07,0.7,0.07,0);if(i){const b=G(A[i-1][0]-9,A[i-1][1]),L=Math.hypot(q.x-b.x,q.z-b.z),m=part(world,box,"#A9825A",(q.x+b.x)/2,(q.y+b.y)/2+0.62,(q.z+b.z)/2,L,0.06,0.06,0);rot(m,0,-Math.atan2(q.z-b.z,q.x-b.x),0);}});
"""%(json.dumps(RK),)
    LMF=[]
    run('sabbaday','sabbaday-falls','Sabbaday Falls','Sabbaday Falls off the Kancamagus Highway in the White Mountains, New Hampshire',p,R,
     {'A1':(2,-2,'A'),'A2':(-446,-442,'A'),'A3':(-720,-1120,'A'),'A4':(-790,-1262,'A'),'A5':(-838,-1330,'A')},
     [('A1','A','Sabbaday Falls Picnic Area','Right on the Kancamagus Highway, with picnic tables. There’s a $5 day-use fee for each car.'),
      ('A2','A','Along Sabbaday Brook','The first 0.3 mile is a wide gravel path beside the brook, with benches. Some parts are steeper than they look.'),
      ('A3','A','Lower pool','The water here is really clear. Swimming isn’t allowed, so the pool stays that way.'),
      ('A4','A','Sabbaday Falls','The brook drops into a little round bowl, falls 22 feet into a narrow gorge, makes a sharp turn and drops again, about 35 feet in all. Wooden steps and railings go right up beside it. Melting glaciers helped carve the gorge more than 10,000 years ago.'),
      ('A5','A','Top of the steps','The steps end back at the Sabbaday Brook Trail. Follow it back down to the parking area. The other way is a long hike toward Mount Tripyramid.')],
     [dict(id='A',name='Sabbaday Falls Trail',short='Sabbaday Falls',official=0.7,unit='round trip',route='Lollipop loop',time='30–45 min',level='Easy',every=40,desc='A wide gravel path along the brook, then a short loop of steps beside a narrow gorge with a waterfall in three parts.')],
     G,20,1.0,99999,'east',[dict(id='sb',**p.creek(['267054806'],G,minor=False,every=50))],CL,LMF,
     [(-680,-1250,170),(-690,-1110,120),(-640,-980,110),(-800,-1279,60)],
     [sp('hobblebush','Hobblebush','Viburnum lantanoides','#FBFAF2','dome',[5],'A shrub with big heart-shaped leaves and flat white flower clusters. People record it here more than any other plant.'),
      sp('ptrillium','Painted trillium','Trillium undulatum','#FBF3F6','cup',[5,6],'Three white petals, each with a dark pink splash in the middle, like someone used a paintbrush.'),
      sp('ladyslipper','Pink lady’s slipper','Cypripedium acaule','#E58FB0','cup',[5,6],'New Hampshire’s state wildflower, an orchid with a puffy pink pouch. Please don’t pick it or dig it up.',400),
      sp('bluebead','Bluebead lily','Clintonia borealis','#EFE48A','tube',[5,6],'Yellow-green nodding flowers that turn into shiny dark blue berries. The berries aren’t for eating.',450,[7,8]),
      sp('sheeplaurel','Sheep laurel','Kalmia angustifolia','#D6457F','dome',[6,7],'A low shrub with rings of deep pink flowers. It’s poisonous to sheep, which is where the name comes from.'),
      sp('ghostpipe','Ghost pipe','Monotropa uniflora','#F5F3F0','tube',[7,8],'A plant that is completely white because it has no chlorophyll. It gets its food from fungi underground.',350)],
     [('chipmunk','A',0.1,1,70,'at'),('squirrel','A',0.22,-1,90,'at'),('moose','A',0.3,-1,460,'at'),('snake','A',0.36,-1,60,'at')],
     ['squirrel','chipmunk','snake','moose','ptarmigan'],
     {'squirrel':('American red squirrel','A small, loud squirrel that scolds people from the spruces.'),'chipmunk':('Eastern chipmunk','A small striped squirrel that darts between the rocks along the path.'),'snake':('Common garter snake','A harmless striped snake that suns itself by the path.'),'moose':'Moose live along the Kancamagus. Drive slowly at dusk, and never walk up to one.','ptarmigan':('Spruce grouse','A dark, very calm bird of the northern forest. It lives where there is lots of spruce, so it’s a lucky one to see.')},
     dict(h2='A small waterfall that takes a sharp turn',p='Sabbaday Falls is in the White Mountain National Forest, right off the Kancamagus Highway in New Hampshire. The walk is short, and then the steps take you up beside a gorge so narrow the water has to turn a corner. American toads are the animals people record here the most, so watch your feet. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A4 is the waterfall.',wild_h='Wildlife in the forest',note='Sabbaday Falls is in the White Mountain National Forest (USDA Forest Service). Day-use fee $5 per vehicle. No swimming. The steps can be icy from late fall to spring and may be gated, so check first. Dogs need a leash. It gets very crowded in foliage season.'+NOTE),
     {'A':[('Sabbaday Falls · Trail Finder','https://www.trailfinder.info/trails/trail/sabbaday-falls'),('Sabbaday Falls · New England Waterfalls','https://newenglandwaterfalls.com/nh-sabbadayfalls.html'),('Sabbaday Falls · AllTrails',AT+'new-hampshire/sabbaday-falls')]},{'all':2.75,'A':2.75},
     'Sabbaday Falls off the Kancamagus Highway, New Hampshire: the short trail and gorge loop as an interactive 3D map with stops, wildlife and wildflowers.')

if WH=='kootenai':
    p=Park('kootenai',48.4535,-115.77); R={'A':route_xy(p,(212,-293),(440,409),(1173,445),(440,409),(-319,-215),(-412,-30),(-319,-215),(440,409),(212,-293))}; Park.smooth_E(R['A'],9); p.describe(R['A'],'A'); G=(-1900,3000,-1500,2300)
    RK=['#8C7F6E','#7A6E5F','#9C8F7C','#6B6153']
    CL=CUR+"""
  wideRiver([[2930,505,1984],[2564,665,1983],[2335,762,1982],[2000,800,1979],[1700,850,1976]],520,4);
  wideRiver([[1640,860,1962],[1420,880,1957],[1300,880,1952]],560,4);
  wideRiver([[1240,900,1939],[1000,860,1939],[760,880,1938],[520,900,1936],[330,880,1928],[160,780,1925]],620,3);
  wideRiver([[160,800,1925],[98,650,1923],[-131,245,1922]],190,5);
  wideRiver([[-131,245,1922],[-213,80,1922],[-337,-77,1922],[-482,-192,1921]],165,16);
  wideRiver([[-482,-192,1921],[-900,-420,1918],[-1400,-700,1917],[-1830,-900,1916]],200,8);
  // Kootenai Falls (photos): the whole river pours over long, flat ledges of tan rock in a line of low white falls, with rock islands in between
  curtainFall([1700,1010],[1640,1022],{w:270,e0:1994,e1:1960,n:11,bow:10,rim:1.06,rock:%s,st:[[-0.5,-0.5,0,0.46,0.5],[0.5,0.5,0,0.44,0.48]]});
  curtainFall([1690,640],[1630,640],{w:260,e0:1994,e1:1960,n:11,bow:-10,rim:1.06,rock:%s,st:[[-0.5,-0.5,0,0.44,0.48],[0.5,0.5,0,0.46,0.5]]});
  curtainFall([1300,1060],[1235,1072],{w:290,e0:1978,e1:1938,n:13,bow:14,rim:1.06,rock:%s,blocks:6,st:[[-0.38,-0.38,0,0.6,0.64],[0.62,0.62,0,0.34,0.38]]});
  curtainFall([1295,740],[1230,735],{w:270,e0:1978,e1:1938,n:13,bow:-12,rim:1.06,rock:%s,blocks:6,st:[[0,0,0,0.96,1.0]]});
  // the swinging bridge (photos): a long sagging walkway hung on cables between timber towers
  {const a=G(-319,-215),b=G(-412,-30);a.y+=0.55;b.y+=0.55;const N=22,pt=t=>{const v=a.clone().lerp(b,t);v.y-=Math.sin(t*Math.PI)*0.5;return v;},th=-Math.atan2(b.z-a.z,b.x-a.x),L=Math.hypot(b.x-a.x,b.z-a.z);
   for(let i=0;i<=N;i++){const v=pt(i/N),m=part(world,box,i%%2?"#B08A60":"#9A7650",v.x,v.y,v.z,L/N*0.8,0.06,0.42,0);rot(m,0,th,0);}
   [-1,1].forEach(s=>{for(let i=0;i<N;i++){const t=(i+0.5)/N,v=pt(t),y=v.y+0.42+Math.pow(Math.abs(t-0.5)*2,2)*0.7,x=v.x+Math.sin(th)*0.2*s,z=v.z+Math.cos(th)*0.2*s;const m=part(world,box,"#4B5552",x,y,z,L/N*1.05,0.05,0.05,0);rot(m,0,th,(t-0.5)*-0.25);if(i%%2)part(world,box,"#6A7471",x,(y+v.y)/2,z,0.03,y-v.y,0.03,0);}});
   [a,b].forEach((q,k)=>{[-1,1].forEach(s=>{const x=q.x+Math.sin(th)*0.26*s,z=q.z+Math.cos(th)*0.26*s;part(world,box,"#7A5A3C",x,q.y+0.35,z,0.16,2.3,0.16,1.04);});const m=part(world,box,"#8C6A47",q.x,q.y+1.45,q.z,0.2,0.16,0.8,1.04);rot(m,0,th,0);});}
  // railroad line with the footbridge and metal stairs over it
  {const a=G(522,47),b=G(495,195),y=Math.max(a.y,b.y)+0.45,th=-Math.atan2(b.z-a.z,b.x-a.x),L=Math.hypot(b.x-a.x,b.z-a.z);const d=part(world,box,"#8E9A97",(a.x+b.x)/2,y,(a.z+b.z)/2,L,0.1,0.4,1.04);rot(d,0,th,0);[-1,1].forEach(s=>{const m=part(world,box,"#6E7A77",(a.x+b.x)/2+Math.sin(th)*0.2*s,y+0.35,(a.z+b.z)/2+Math.cos(th)*0.2*s,L,0.05,0.05,0);rot(m,0,th,0);});part(world,box,"#6E7A77",a.x,y-0.4,a.z,0.2,0.8,0.4,0);part(world,box,"#6E7A77",b.x,y-0.5,b.z,0.2,1.0,0.4,0);}
"""%((json.dumps(RK),)*4)
    run('kootenai','kootenai-falls','Kootenai Falls','Kootenai Falls and the swinging bridge between Libby and Troy, Montana',p,R,
     {'A1':(212,-293,'A'),'A2':(505,120,'A'),'A3':(1173,445,'A'),'A4':(-27,66,'A'),'A5':(-412,-30,'A')},
     [('A1','A','Kootenai Falls parking area','On the north side of U.S. Highway 2, about 12 miles west of Libby. There is a shady picnic area run by Lincoln County, and the first 500 feet of the path are close to level.'),
      ('A2','A','Railroad overpass and stairs','A footbridge goes over the train tracks, then 64 metal steps go down toward the river. The steps are see-through grating, which is hard on dog paws.'),
      ('A3','A','Kootenai Falls','The whole Kootenai River drops over long steps of rock here. It falls about 90 feet in less than a mile, and the main falls is 30 feet high. The rock is around 1.5 billion years old, and some of it still has ripple marks from an ancient sea.'),
      ('A4','A','Along the river','The path follows the edge of the canyon downstream. The rock gets slippery near the water, so stay back from the edge.'),
      ('A5','A','Swinging bridge','A long footbridge on cables, high above the green water. The first one was built in 1937 and a flood took it in 1948. It really does swing when you walk on it. Near the bridge there are fossils of ancient algae called stromatolites.')],
     [dict(id='A',name='Kootenai Falls and Swinging Bridge Trail',short='Falls and bridge',official=1.3,unit='round trip',route='Out and back',time='1 hr',level='Easy',every=60,desc='Over the railroad tracks and down to the river, then upstream to the falls and downstream to the swinging bridge. Short, but with stairs and some steep bits. Distance measured on the map; AllTrails lists 1.6 mi for its version.')],
     G,34,1.15,99999,'conifer',[],CL,(),
     [(1450,860,420),(900,860,330),(400,880,330),(0,480,200),(-280,0,150),(-370,-120,120),(508,120,110),(2300,760,320),(1950,830,330),(2650,640,270),(1700,850,330),(1173,445,60)],
     [sp('balsamroot','Arrowleaf balsamroot','Balsamorhiza sagittata','#F4C430','dome',[4,5,6],'Big yellow sunflower-like blooms over silvery, arrow-shaped leaves on the sunny slopes.'),
      sp('mockorange','Lewis’ mock orange','Philadelphus lewisii','#FDFCF3','cup',[5,6,7],'White flowers that smell a little like orange blossoms. It’s Idaho’s state flower, and the border is close.'),
      sp('blanketflower','Great blanketflower','Gaillardia aristata','#E9862E','dome',[6,7,8],'Yellow petals around a red-brown center, like a tiny sunset.'),
      sp('onion','Nodding onion','Allium cernuum','#D9A6D6','dome',[6,7,8],'Pale pink flowers that all hang upside down from a bent stem.'),
      sp('ohoneysuckle','Orange honeysuckle','Lonicera ciliosa','#F08A2C','tube',[5,6,7],'A climbing vine with clusters of orange trumpets. Hummingbirds love it.'),
      sp('thimbleberry','Thimbleberry','Rubus parviflorus','#FBFAF4','cup',[5,6,7],'Big soft leaves and white flowers, then red berries shaped like a thimble.',450,[7,8])],
     [('bighorn','A',0.12,-1,520,'at'),('squirrel','A',0.05,1,120,'at'),('snake','A',0.58,-1,60,'at'),('squirrel','A',0.97,-1,150,'at')],
     ['osprey','swift','bighorn','squirrel','snake'],
     {'osprey':('Osprey','A fish-eating hawk with a white head and a dark stripe through its eye. It dives feet first into the river. It’s the animal people record most often here.'),'swift':('American dipper','A round gray bird that bobs on wet rocks and walks underwater to find insects.'),'bighorn':'Bighorn sheep live on the steep slopes near the falls. Sometimes they stand right by the highway.','squirrel':('American red squirrel','A small, loud squirrel that chatters from the trees.'),'snake':('Terrestrial garter snake','A harmless striped snake that suns itself on the rocks by the river.')},
     dict(h2='A whole river going over the edge, and a bridge that swings',p='Kootenai Falls is between Libby and Troy in the northwest corner of Montana. It’s one of the largest free-flowing waterfalls in the Northwest. This place is sacred to the Kootenai Tribe of Idaho and the Confederated Salish and Kootenai Tribes, so please be quiet and respectful here. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A3 is the falls and A5 is the bridge.',wild_h='Wildlife in the canyon',note='Kootenai Falls is next to the Kootenai National Forest (USDA Forest Service) with a county park at the trailhead. Never swim or wade near the falls. Stairs and rock are icy in winter. Floods have closed some forest areas, so check for alerts before you go.'+NOTE),
     {'A':[('Kootenai Falls and Swinging Bridge · USDA Forest Service','https://www.fs.usda.gov/r01/kootenai/recreation/kootenai-falls-and-swinging-bridge'),('Kootenai Falls and Swinging Bridge Trail · AllTrails',AT+'montana/kootenai-falls-and-swinging-bridge-trail')]},{'all':-1.1,'A':-1.1},
     'Kootenai Falls between Libby and Troy, Montana: the trail to the falls and the swinging bridge as an interactive 3D map with stops, wildlife and wildflowers.')

if WH=='cunningham':
    p=Park('cunningham',39.63,-77.46); F=(-2868,620); V=(2700,1350)
    R={'A':route_xy(p,(-1072,-958),(-2819,491),(-2479,-241),(-1835,-648),(-1146,-819),(-1072,-958)),
       'B':route_xy(p,V,(-2241,1068),F,(-2241,1068),V),
       'C':route_xy(p,(1241,-1159),(3471,-3992),(3148,-5041),(3471,-3992),(1241,-1159)),
       'D':route_xy(p,V,(-2241,1068),F,(-2241,1068),(327,4704),(1711,6044),(2373,6996),(5036,6365),(5884,5748),(5775,2176),(4183,3212),(3004,1365),V)}
    for q in R: Park.smooth_E(R[q],11); p.describe(R[q],q)
    G=(-6300,9000,-7700,9600); RK=['#8E8A82','#7C7870','#A19D94','#6C685F']
    lk=[[round(v) for v in p.xy(q)] for q in p.WID['103746969']['p']]; lk=lk[:-1] if lk[0]==lk[-1] else lk; le=round(p.elev(sum(a[0] for a in lk)/len(lk),sum(a[1] for a in lk)/len(lk))); print('lake',len(lk),le,[a for a in lk[::6]])
    while len(lk)>70: lk=lk[::2]
    hr=[(414,4693),(3148,-5041)]
    CL="""
  // Cunningham Falls (photos): white water zigzagging down big, smooth slabs of gray rock
  veilFall([-3330,735],[-2960,630],{e0:1345,e1:1172,w0:150,w1:330,nr:10,lift:0.35,pool:110,seed:7,rock:%s,st:[[-0.2,0.35,0.16,0.2],[0.3,-0.35,0.12,0.2],[0.1,0.6,0.07,0.1]]});
  lakeAt(%s,%d);
  // Hog Rock and Cat Rock: piles of big gray blocks at the viewpoints
  %s.forEach(([x,n],k)=>{const r=rng(31+k);for(let i=0;i<13;i++){const q=G(x+(r()-.5)*190,n+(r()-.5)*190),s=0.35+r()*0.55;const m=part(world,box,["#8E9388","#7B8076","#A3A89B"][i%%3],q.x,q.y+s*0.35,q.z,s*1.7,s*0.9,s*1.1,1.04);rot(m,(r()-.5)*0.5,r()*3,(r()-.5)*0.5);}});
"""%(json.dumps(RK),json.dumps(lk),le,json.dumps(hr))
    NP='https://www.nps.gov/cato/planyourvisit/east-hiking-trails.htm'; MD='https://dnr.maryland.gov/publiclands/Pages/western/CunninghamFalls/Hiking-CunninghamFalls.aspx'
    run('cunningham','cunningham-falls','Cunningham Falls','Cunningham Falls State Park and Catoctin Mountain Park near Thurmont, Maryland',p,R,
     {'1':(-2819,491,'ABD'),'2':(*V,'BD'),'A1':(-1072,-958,'A'),'A2':(-2212,233,'A'),'A3':(-2150,-420,'A'),'B1':(-2361,837,'BD'),'C1':(1241,-1159,'C'),'C2':(3471,-3992,'C'),'C3':(3148,-5041,'C'),'D1':(414,4693,'D'),'D2':(2301,7050,'D'),'D3':(5884,5748,'D')},
     [('1','ABD','Cunningham Falls','Water zigzags 78 feet down big slabs of rock. It’s the largest cascading waterfall in Maryland. The rocks are slippery, so look from the platform or the trail.'),
      ('2','BD','Catoctin Mountain Park Visitor Center','The start for the walk to the falls and the long loop. Rangers have free maps. The building is on Maryland Route 77.'),
      ('A1','A','William Houck Area','The trailhead is by the lake and the day-use beach. It gets full early on summer weekends. Take the Lower Trail (red) up and the Cliff Trail (yellow) back.'),
      ('A2','A','Lower Trail','Half a mile, with benches and signs along the way. This is the shortest way to the falls.'),
      ('A3','A','Cliff Trail','The way back goes past rock outcrops and around big boulders. It’s rough and a lot harder than the way up.'),
      ('B1','BD','Boardwalk','A flat wooden walkway from a small lot on Route 77 takes wheelchairs and strollers almost all the way to the falls.'),
      ('C1','C','Dam overlook parking','The Old Misery Trail starts near Hunting Creek Lake, off Catoctin Hollow Road. The name is fair. It’s steep right away.'),
      ('C2','C','Cat Rock Trail junction','After all the switchbacks the ground levels out on the ridge. Go right for Cat Rock.'),
      ('C3','C','Cat Rock','A jumble of huge rocks at about 1,560 feet. You have to use your hands to get up, and some of the edges are high.'),
      ('D1','D','Hog Rock','At 1,610 feet this is the highest overlook on the park’s trails. The view goes east, over the gap where Hunting Creek runs out of the mountains. Pets can’t go on the rock.'),
      ('D2','D','Blue Ridge Summit Vista','A quieter view, looking out over the hills to the north and west.'),
      ('D3','D','Thurmont Vista','The trees open and you can see the town of Thurmont and the farms past it.')],
     [dict(id='A',name='Lower Trail and Cliff Trail Loop',short='Falls loop',official=1.2,unit='loop',route='Loop',time='1 hr',level='Moderate',every=60,desc='From the lake to the bottom of the falls on the easy Lower Trail, then back on the rocky Cliff Trail.'),
      dict(id='B',name='Cunningham Falls Nature Trail',short='Nature Trail',official=2.6,unit='round trip',route='Out and back',time='1.5 hr',level='Moderate',every=110,desc='From the visitor center through the forest to the falls, with some hills and rocky parts. Back the same way. The National Park Service lists 2.8 mi.'),
      dict(id='C',name='Cat Rock on the Old Misery Trail',short='Cat Rock',official=2.9,unit='round trip',route='Out and back',time='2 hr',level='Strenuous',every=110,desc='Steep switchbacks up from the creek to a ridge, then a scramble onto a big pile of rocks with a view. Back the same way. Distance measured on the map; AllTrails lists 3.1 mi.'),
      dict(id='D',name='Cunningham Falls, Hog Rock and Thurmont Vista Loop',short='Long loop',official=6.0,unit='loop',route='Loop',time='3–4 hr',level='Strenuous',every=170,desc='The waterfall and three overlooks in one big loop from the visitor center. Distance measured on the map; AllTrails lists 6.1 mi.')],
     G,95,1.5,99999,'east',[dict(id='bh',**p.creek(['533285989'],G,minor=False,every=160)),dict(id='fr',**p.creek(['239531249'],G,minor=True,every=120))],CL,(),
     [(-3100,670,430),(-2750,600,200),(414,4693,230),(3148,-5041,230),(5884,5748,150)]+[(a[0],a[1],150) for a in lk[::2]],
     [sp('hepatica','Round-lobed hepatica','Hepatica americana','#B79BE6','cup',[3,4],'One of the first flowers of spring, purple or white, with leaves that stay on all winter.'),
      sp('bloodroot','Bloodroot','Sanguinaria canadensis','#FFFFFF','cup',[3,4],'A bright white flower that only lasts a few days. It’s named for the red-orange juice in its root.'),
      sp('orchis','Showy orchis','Galearis spectabilis','#D9A3D6','spike',[4,5],'A small wild orchid with a purple hood and a white lip. People find a lot of them here. Please leave it where it is.',500),
      sp('cancerroot','American cancer-root','Conopholis americana','#E8D08A','spike',[4,5,6],'It looks like a pinecone growing out of the ground. It has no green at all and lives off oak roots. People record it here more than any other plant.'),
      sp('laurel','Mountain laurel','Kalmia latifolia','#F7C9D4','cup',[5,6],'An evergreen shrub with pink-white cups that look like tiny umbrellas turned inside out.'),
      sp('witchhazel','American witch-hazel','Hamamelis virginiana','#F0D23C','dome',[10,11],'A shrub with stringy yellow flowers that bloom in fall, when everything else is done.')],
     [('deer','B',0.2,1,480,'path'),('chipmunk','A',0.25,1,170,'at'),('snake','C',0.36,1,160,'at'),('deer','D',0.75,-1,500,'at'),('chipmunk','D',0.4,1,220,'at')],
     ['deer','chipmunk','snake','woodpecker','vulture'],
     {'deer':('White-tailed deer','Look for them at the edge of the woods at dawn and dusk.'),'chipmunk':('Eastern chipmunk','A small striped squirrel that darts between the rocks along the trails.'),'snake':('Central ratsnake','A big, shiny black snake that climbs trees. It’s harmless and eats mice. Copperheads live here too, so look before you put your hands on rocks.'),'woodpecker':('Pileated woodpecker','A crow-sized woodpecker with a red crest that knocks big holes in old trees.'),'vulture':('Black vulture','A dark bird with a gray head that circles over the ridges.')},
     dict(h2='Maryland’s biggest cascading waterfall, and the rocks above it',p='Cunningham Falls State Park and Catoctin Mountain Park sit right next to each other near Thurmont, Maryland, and the trails go back and forth between them. The red-backed salamander is the animal people record here the most. It hides under logs and is about as long as your finger. Click anything on the trail for a quick note.',numbers='Numbered stops are shared by more than one trail. Lettered stops belong to one trail.',wild_h='Wildlife in the forest',note='Cunningham Falls State Park (Maryland DNR) and Catoctin Mountain Park (National Park Service). The state park charges a day-use fee and closes the gate when it’s full, which happens a lot on summer weekends. Swimming and climbing at the falls aren’t allowed. The Hog Rock and Thurmont Vista parking lots are closed in winter. Parts of the state park allow hunting, so wear bright colors in season.'+NOTE),
     {'A':[('Hiking at Cunningham Falls · Maryland DNR',MD),('Lower Trail and Cliff Trail Loop · AllTrails',AT+'maryland/cunningham-falls-lower-trail-and-cliff-trail-loop')],'B':[('East Hiking Trails · National Park Service',NP),('Falls Nature Trail · AllTrails',AT+'maryland/falls-nature-trail')],'C':[('Hiking at Cunningham Falls · Maryland DNR',MD),('Cat Rock via Old Misery Trail · AllTrails',AT+'maryland/cat-rock-via-old-misery-trail')],'D':[('East Hiking Trails · National Park Service',NP),('Cunningham Falls to Hog Rock and Thurmont Vista · AllTrails',AT+'maryland/cunningham-falls-to-hog-rock-and-thurmont-vista')]},{'all':0.75,'A':1.2,'B':0.6,'C':0.5,'D':0.75},
     'Cunningham Falls State Park and Catoctin Mountain Park near Thurmont, Maryland: four trails with the falls, Cat Rock and Hog Rock as an interactive 3D map.')
