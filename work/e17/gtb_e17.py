import sys
_P='/home/user/claude/parks/'
_q=open(_P+'gtb_d17.py').read().split("if WH=='adams':")[0].replace("'ph17.json'","'ph17pm.json'")
exec(_q)
SPK.update({'moxie':{'Top of the falls':[1],'Lower platform':[0]},
 'thunderbird':{'Birch forest':[1],'Falls viewing deck':[5,4,2,6]},
 'smith':{'Verdigre Bridge':[9,8,10],'Smith Falls':[7,0,14]},
 'devilskettle':{'Brule River bridge':[4],'Devil’s Kettle':[9,3,8,2,0]},
 'amnicon':{'Horton Covered Bridge':[1,0],'Lower Falls':[13,6],'Upper Falls':[15,4,5],'Snake Pit Falls':[2]}})
KIT2=LEDGE+"""
  /* ribbon: water sheet through points [x,n,elev,width ft] */
  function ribbon(P,o){const pos=[],uv=[],idx=[],N=P.length;P.forEach((a,i)=>{const b=P[Math.min(i+1,N-1)],c=P[Math.max(i-1,0)],dx=b[0]-c[0],dn=b[1]-c[1],L=Math.hypot(dx,dn)||1;[-1,1].forEach(s=>{const v=Wv(a[0]-dn/L*s*a[3]/2,a[1]+dx/L*s*a[3]/2,a[2]);pos.push(v.x,v.y,v.z);uv.push((s+1)/2*Math.max(1,a[3]*S),(N-1-i)/(N-1)*2);});if(i<N-1){const k=i*2;idx.push(k,k+1,k+2,k+1,k+3,k+2);}});
   const g=new THREE.BufferGeometry();g.setAttribute("position",new THREE.Float32BufferAttribute(pos,3));g.setAttribute("uv",new THREE.Float32BufferAttribute(uv,2));g.setIndex(idx);const m=new THREE.Mesh(g,(o&&o.flat)?new THREE.MeshBasicMaterial({color:o.flat,side:THREE.DoubleSide}):FOAM);m.renderOrder=3;world.add(m);}
  /* bar between two world points */
  function bar(a,b,t,c,h){const L=a.distanceTo(b),m=part(world,box,c,(a.x+b.x)/2,(a.y+b.y)/2,(a.z+b.z)/2,L,h||t,t,0);m.quaternion.setFromUnitVectors(new THREE.Vector3(1,0,0),b.clone().sub(a).normalize());return m;}
"""
def tune(folder,caps,keep=()):
    f=f'{SITE}/{folder}/index.html'; h=open(f).read(); a='fitFor("all",VIEWAZ.all,0.58).zoom*2.4)'; assert h.count(a)==1
    h=h.replace(a,a[:-4]+'('+json.dumps(caps)+'[v]||2.4))'); g='const x=p.x+(r()-.5)*500,n=p.n+(r()-.5)*500;'; assert h.count(g)==1
    if keep: h=h.replace(g,g+'if('+json.dumps(keep)+'.some(c=>Math.hypot(x-c[0],n-c[1])<c[2]))continue;')
    open(f,'w').write(h)
WHITE=['#8F8676','#A79C8A','#766E61']
if WH=='moxie':
    p=Park('moxie',45.354042,-69.940309); pts=[(0,0),(541,2975),(884,2945),(541,2975),(532,3702),(541,2975),(0,0)]
    R={'A':route_xy(p,*pts)}; Park.smooth_E(R['A'],7); p.describe(R['A'],'A')
    G=(-1260,2100,-700,4500); c=(790,3160); RK=['#6C6A66','#7B7973','#5D5B58','#85817A']
    CL=KIT2+"""
  // Moxie Falls (photo): one heavy white column with amber streaks dropping straight down a slot in dark, upright slate, then foaming away between steep dark walls
"""+LF(c,128,142,80,dict(e0=806,e1=652,nc=19,jit=0.13,taper=0.06,tj=0.9,mf=0.5,L=[[0,1,1.0,RK,44],[0.1,1,0.8,RK,24,13]],st=[[0,58,84,44,0],[-20,14,22,36,3]],pool=0.6,pf=0.2,pc='#7FB9B4',blocks=16,bs=0.8,bc=RK,moss='#5F7F3C',seed=5))+"""
  // wooden viewing platforms and stairs
  {const deck=(x,n,ry)=>{const q=G(x,n),g=new THREE.Group();g.position.copy(q);g.rotation.y=ry;world.add(g);part(g,box,"#B08A5C",0,0.45,0,2.0,0.14,1.4,1.04);[-0.9,-0.3,0.3,0.9].forEach(k=>part(g,box,"#8C6A47",k,0.85,-0.65,0.08,0.75,0.08,0));part(g,box,"#8C6A47",0,1.2,-0.65,1.95,0.08,0.08,0);[-0.9,0.9].forEach(k=>part(g,box,"#7E5F40",k,0.1,0.5,0.1,0.8,0.1,0));};deck(884,2945,0.5);deck(532,3702,-0.7);}
"""
    CVS=[CV(c,136,142,806,652)]+[CV(q,r,142,e+30,e) for q,r,e in (((770,3195),66,654),((738,3250),62,653),((706,3310),60,652),((676,3370),58,651),((655,3435),56,650),((660,3500),56,649),((662,3560),54,648),((640,3620),52,648),((612,3680),50,647),((600,3740),48,647),((606,3800),46,647))]
    T_=R['A']['pts']; mid=p.at_mile(R['A'],0.45)[0]
    run('moxie','moxie-falls','Moxie Falls','Moxie Falls near The Forks and West Forks, Maine',p,R,
     {'A1':(0,0,'A'),'A2':(mid[0],mid[1],'A'),'A3':(884,2945,'A'),'A4':(532,3702,'A')},
     [('A1','A','Moxie Falls parking','A free gravel lot on Lake Moxie Road, about two miles from Route 201. It fills up on summer weekends, so go early or late.'),
      ('A2','A','Halfway in the woods','The first half mile is wide and packed, and a stroller can do it. After that there are more roots, then stairs and boardwalks.'),
      ('A3','A','Top of the falls','A side path and stairs go to the edge of Moxie Stream, where you can watch the water bend over the lip and disappear.'),
      ('A4','A','Lower platform','Wooden stairs lead to the platforms that face the falls. The big drop is about 90 feet, one of the highest in New England, and the pool under it is around 17 feet deep.')],
     [dict(id='A',name='Moxie Falls Trail',short='Moxie Falls',official=2.0,unit='round trip',route='Out and back',time='1–1.5 hr',level='Easy',every=75,desc='A mostly flat walk through spruce and maple woods, then stairs and boardwalks down to platforms in front of the waterfall. Back the same way.')],
     G,32,1.5,99999,'conifer',[dict(id='mx',**p.creek(['1495466825','1252031684'],G,minor=False,every=60))],CL,CVS,
     cone(c,(655,3435),560,240,150)+[(532,3702,110),(600,3650,120),(884,2945,90)]+along(R,'A',80,50),
     [sp('bluebead','Bluebead lily','Clintonia borealis','#E9D75A','tube',[5,6],'Yellow bells in spring, then dark blue berries that look like beads. People record it here more than any other plant. Don’t eat the berries.',600,[8]),
      sp('ptrillium','Painted trillium','Trillium undulatum','#F7DCE6','star',[5],'Three white petals with a pink splash in the middle, like somebody used watercolors.',600),
      sp('rtrillium','Red trillium','Trillium erectum','#8E2A3A','star',[4,5],'Dark red and droopy. It smells a little like something went bad, and that’s on purpose, because flies pollinate it.',600),
      sp('bunchberry','Canadian bunchberry','Cornus canadensis','#FBFAF2','cup',[5,6],'A tiny dogwood that only grows a few inches tall, with bright red berries later.',600,[8,9]),
      sp('hobblebush','Hobblebush','Viburnum lantanoides','#FBFBF6','dome',[5],'Flat white flower bunches on a low bush. The branches root where they touch the ground and trip people.',600),
      sp('ladyslipper','Pink lady’s slipper','Cypripedium acaule','#E58FB0','cup',[5,6],'An orchid with a puffy pink pouch. It takes years to bloom, so please don’t pick it.',600)],
     [('moose','A',0.2,1,420,'at'),('deer','A',0.1,-1,300,'path'),('squirrel','A',0.3,-1,110,'at'),('chipmunk','A',0.16,1,90,'at'),('moose','A',0.26,-1,620,'at')],
     ['moose','deer','squirrel','chipmunk','loon'],
     {'moose':('Moose','The animal people record the most around here. Watch for them on Route 201 too, mostly at dawn and dusk.'),'deer':('White-tailed deer','Quiet, and usually gone before you get your phone out. Look for the white tail.'),'squirrel':('American red squirrel','A small, loud squirrel that scolds you from the spruces.'),'chipmunk':('Eastern chipmunk','Striped, fast, and always carrying something.'),'loon':('Common loon','They live on Moxie Pond, where the stream starts. The call sounds kind of like a ghost laughing.')},
     dict(h2='A 90-foot waterfall in the Maine woods',p='Moxie Falls is near The Forks and West Forks, Maine, where the Dead River meets the Kennebec. Moxie Stream comes out of a long skinny pond, runs through the woods, and then drops all at once into a slate gorge. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A4 looks straight at the falls.',wild_h='Wildlife along Moxie Stream',note='The trail is cared for by the Maine Bureau of Parks and Lands. No fee, and no camping at the falls. The stairs and rocks are slippery when they’re wet, and there can be ice into spring. Stay behind the railings at the top.'+NOTE),
     {'A':[('Moxie Falls · Maine Trail Finder','https://www.mainetrailfinder.com/trails/trail/moxie-falls'),('Moxie Falls Trail · AllTrails',AT+'maine/moxie-falls--3')]},{'all':-2.35,'A':-2.35},
     'Moxie Falls near The Forks, Maine: the two-mile trail to a 90-foot waterfall as an interactive 3D map with stops, wildlife and wildflowers.')
    ground('moxie-falls'); tune('moxie-falls',{},[[790,3160,300],[700,3330,220],[660,3500,200],[640,3640,180],[610,3740,150]])

if WH=='thunderbird':
    p=Park('thunderbird',61.449132,-149.370391); pts=[(0,0),(1487,-2212),(1720,-2439),(1487,-2212),(1833,-2325),(1487,-2212),(0,0)]
    R={'A':route_xy(p,*pts)}; Park.smooth_E(R['A'],7); p.describe(R['A'],'A')
    G=(-1140,3000,-3540,900); c=(1928,-2432); c2=(2040,-2538); RK=['#5E5A52','#6E6A60','#7C766A','#4F4B45']; MO=['#8C8A4E','#A39A52','#6E7A44']
    CL=KIT2+"""
  // Thunder Bird Falls (photos): two bright white steps, one above the other, in a steep green and gold canyon wall
"""+LF(c2,58,96,96,dict(e0=414,e1=322,nc=15,jit=0.16,taper=0.0,tj=0.9,mf=0.7,L=[[0,1,1.0,RK,40],[0.4,1,0.82,RK,22]],st=[[0,20,34,20,4]],pool=0.4,pf=0.15,pc='#A9D3D6',blocks=8,bs=0.6,bc=RK,moss='#A39A52',seed=3))+LF(c,64,136,92,dict(e0=312,e1=206,nc=17,jit=0.16,taper=0.0,tj=0.9,mf=0.6,L=[[0,1,1.0,RK,44],[0.35,1,0.82,RK,24]],st=[[0,22,40,24,-6]],pool=0.5,pf=0.15,pc='#A9D3D6',blocks=12,bs=0.7,bc=RK,moss='#6E7A44',seed=6))+"""
  ribbon([[1990,-2500,315,20],[2010,-2515,320,22],[2035,-2538,324,26]],{flat:"#BFE7EC"});
  // the wooden viewing deck and the gorge lookout
  {const deck=(x,n,ry,w)=>{const q=G(x,n),g=new THREE.Group();g.position.copy(q);g.rotation.y=ry;world.add(g);part(g,box,"#B08A5C",0,0.4,0,w,0.14,1.4,1.04);[-0.45,-0.15,0.15,0.45].forEach(k=>part(g,box,"#8C6A47",k*w,0.8,-0.65,0.08,0.75,0.08,0));part(g,box,"#8C6A47",0,1.15,-0.65,w,0.08,0.08,0);};deck(1720,-2439,-1.2,2.4);deck(796,-1284,-0.9,1.6);}
"""
    CVS=[CV(c2,62,96,414,322),CV(c,68,136,312,206),CV((1890,-2360),46,136,230,202)]
    run('thunderbird','thunder-bird-falls','Thunder Bird Falls','Thunder Bird Falls in Chugach State Park, near Eklutna and Chugiak, Alaska',p,R,
     {'A1':(0,0,'A'),'A2':(330,-560,'A'),'A3':(796,-1284,'A'),'A4':(1720,-2439,'A'),'A5':(1833,-2325,'A')},
     [('A1','A','Thunder Bird Falls trailhead','Right off the Old Glenn Highway, about 25 miles north of Anchorage. You need to pay for a day of parking or have an Alaska State Parks pass.'),
      ('A2','A','Birch forest','A short climb, and then the trail levels out in tall birch trees. The giant leaves beside the path are devil’s club. Don’t grab them.'),
      ('A3','A','Gorge lookout','A spot to look down at the Eklutna River, way at the bottom of its canyon. Keep little kids close here.'),
      ('A4','A','Falls viewing deck','The main trail ends at a wooden deck that looks across the canyon at the waterfall, which drops about 200 feet in steps.'),
      ('A5','A','Down by Thunder Bird Creek','A steeper side trail goes down to the creek, so you can look up at the falls instead. In winter the whole thing can freeze into blue ice.')],
     [dict(id='A',name='Thunder Bird Falls Trail',short='Thunder Bird Falls',official=1.8,unit='round trip',route='Out and back',time='1–1.5 hr',level='Easy',every=70,desc='Through a birch forest along the edge of the Eklutna canyon to a deck facing the falls, plus the side trail down to the creek. Back the same way. Alaska State Parks lists it as 1 mile each way.')],
     G,36,1.1,99999,'conifer',[dict(id='tb',**p.creek(['573122467'],G,minor=False,every=60)),dict(id='ek',**p.creek(['573122469','210395090'],G,minor=False,every=90))],CL,CVS,
     cone(c,(1650,-2330),420,130,170)+[(2040,-2538,130),(1800,-2430,120)]+along(R,'A',80,46),
     [sp('devilsclub','Devil’s club','Oplopanax horridus','#E9F0D8','spike',[6],'Leaves as big as a pizza and tiny spines on everything, even the undersides. People record it here more than any other plant. It gets red berries at the end of summer.',600,[8,9]),
      sp('fireweed','Fireweed','Chamaenerion angustifolium','#D65FA6','spike',[7,8],'Tall pink spikes that open from the bottom up. People in Alaska say when the top flowers open, summer is almost over.',600),
      sp('wildrose','Prickly wild rose','Rosa acicularis','#EE8FB4','cup',[6],'Pink, sweet-smelling, and very prickly. The red hips stay on into winter.',600,[8,9]),
      sp('tbluebell','Tall bluebell','Mertensia paniculata','#7FA0E6','tube',[6,7],'Bunches of hanging blue bells. The buds start out pink.',600),
      sp('wiris','Wild flag iris','Iris setosa','#6B5CC4','cup',[6,7],'A purple iris that likes wet meadows near Eklutna. It’s pretty but poisonous.',600),
      sp('riceroot','Chocolate lily','Fritillaria camschatcensis','#5A2A36','tube',[6],'Dark brown-purple bells. It sounds like it would smell nice. It really doesn’t, because it’s trying to attract flies.',600)],
     [('moose','A',0.14,1,380,'at'),('squirrel','A',0.08,-1,100,'at'),('bear','A',0.22,1,520,'at'),('squirrel','A',0.26,1,120,'at'),('moose','A',0.3,1,640,'at')],
     ['moose','bear','squirrel','eagle','magpie'],
     {'moose':('Moose','People see moose here all the time, sometimes right on the trail. If its ears go back, go the other way.'),'bear':('Black bear','Black bears live in these woods, and there are brown bears in the park too. Make noise, stay together, and carry bear spray.'),'squirrel':('American red squirrel','They chatter at you from the spruces and leave piles of cone scales everywhere.'),'eagle':('Bald eagle','They fish along the Eklutna River and Knik Arm.'),'magpie':('Black-billed magpie','Black and white with a long shiny tail. They are noisy and not very shy.')},
     dict(h2='A canyon waterfall just north of Anchorage',p='Thunder Bird Falls is in Chugach State Park, by the village of Eklutna, Alaska. The trail follows the edge of the Eklutna River canyon through birch trees, so it’s a good first hike for kids. The state writes the name as three words, so I did too. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A4 is the deck and A5 is down by the creek.',wild_h='Wildlife near Eklutna',note='Thunder Bird Falls is in Chugach State Park (Alaska State Parks). Stay on the trail: the canyon edge is steep and crumbly, and some of the land beside the trail is private. The path gets icy in winter, so bring traction. No bikes, and dogs need a leash at the trailhead.'+NOTE),
     {'A':[('Thunder Bird Falls Trail guide · Alaska State Parks (PDF)','https://dnr.alaska.gov/parks/maps/thunderbirdfallsguide.pdf'),('Thunder Bird Falls Trail · AllTrails',AT+'alaska/thunderbird-falls-trail')]},{'all':-2.1,'A':-2.1},
     'Thunder Bird Falls near Eklutna, Alaska: the short Chugach State Park trail to a 200-foot waterfall as an interactive 3D map with stops, wildlife and wildflowers.')
    ground('thunder-bird-falls'); tune('thunder-bird-falls',{},[[1930,-2430,240],[2040,-2540,200]])

if WH=='smith':
    p=Park('smith',42.891011,-100.311669); pts=[(0,0),(-600,-212),(-938,-718),(-1083,-1103),(-938,-718),(-600,-212),(0,0)]
    R={'A':route_xy(p,*pts)}
    Park.smooth_E(R['A'],3); p.describe(R['A'],'A')
    G=(-2000,900,-2000,800); c=(-1112,-1170); SA=['#D9CDB2','#CBBD9E','#E3D8C0','#BFB08F']; BR=['#8A6A50','#7A5C45','#9A7A5E','#6E523E']
    riv=[[round(x),round(n),2277] for x,n in [p.xy(q) for q in p.WID['151626900']['p']] if -2600<x<1600]; import numpy as _n; riv=sorted(riv); _x=[a[0] for a in riv]; riv=[[-1800,round(float(_n.interp(-1800,_x,[a[1] for a in riv]))),2277]]+[a for a in riv if -1790<a[0]<700]+[[710,round(float(_n.interp(710,_x,[a[1] for a in riv]))),2277]]
    CL=KIT2+CUR.replace('const RIV=','const RIV=')+"""
  // the Niobrara River
  wideRiver(%s,205,3);
  // Smith Falls (photos): water comes over a pale sandstone edge in a narrow curtain, then spreads out over a rounded brown bulge, so the whole waterfall is shaped like a bell
"""%json.dumps(riv)+LF(c,78,180,86,dict(e0=2392,e1=2296,nc=19,jit=0.05,taper=0.02,tj=0.5,mf=0.5,L=[[0,0.34,0.94,SA,60],[0.3,0.62,1.0,['#BDAA88','#A99674'],46],[0.58,1,1.02,BR,46]],st=[[0,3,3,4,0]],pool=0.42,pf=0.02,pc='#9CCFC9',blocks=14,bs=0.6,bc=BR,moss='#7FA05A',seed=8))+"""
  {const c=[%d,%d],e0=2393,e1=2297,yT=Wv(c[0],c[1],e0).y,yB=Wv(c[0],c[1],e1).y,H=yT-yB,PR=[[1,13],[0.86,14],[0.6,15],[0.5,20],[0.4,28],[0.25,35],[0.08,39],[0,40]],BR=%s,bc=[c[0],c[1]-62];
   const rad=t=>{for(let i=0;i<PR.length-1;i++){const a=PR[i],b=PR[i+1];if(t<=a[0]&&t>=b[0]){const u=(a[0]-t)/(a[0]-b[0]||1);return a[1]+(b[1]-a[1])*u;}}return 40;};
   const o=Wv(bc[0],bc[1],e1);for(let i=0;i<PR.length-1;i++){const a=PR[i],b=PR[i+1];if(a[0]>0.6)continue;part(world,new THREE.CylinderGeometry(a[1]*S,b[1]*S,(a[0]-b[0])*H+0.02,22),BR[i%%4],o.x,yB+(a[0]+b[0])/2*H,o.z,1,1,1,1.01,false);}
   part(world,new THREE.CylinderGeometry(15*S,15*S,H*0.42,16),BR[1],o.x,yB+H*0.78,o.z,0.92,1,0.92,0,false);
   [[0,0.62],[-34,0.3],[34,0.3],[-62,0.22],[62,0.22],[-86,0.14],[86,0.14]].forEach((q,j)=>{const N=26,pos=[],uv=[],idx=[],a0=q[0]*Math.PI/180;for(let i=0;i<=N;i++){const t=1-i/N,r=rad(t)*S+0.09,ha=q[1]*(0.85+0.2*Math.sin(i*0.9+j));[-1,0,1].forEach(s=>{const a=a0*(0.75+0.25*(1-t))+s*ha;pos.push(o.x+Math.sin(a)*r,yB+t*H+0.04,o.z-Math.cos(a)*r*1);uv.push((s+1)/2*2,t*3);});if(i<N){const k=i*3;idx.push(k,k+1,k+3,k+1,k+4,k+3,k+1,k+2,k+4,k+2,k+5,k+4);}}
     const g=new THREE.BufferGeometry();g.setAttribute("position",new THREE.Float32BufferAttribute(pos,3));g.setAttribute("uv",new THREE.Float32BufferAttribute(uv,2));g.setIndex(idx);const m=new THREE.Mesh(g,FOAM);m.renderOrder=3;world.add(m);});
   mistAt(Wv(c[0],c[1]-18,e1+6),6,0.24);}
"""%(c[0],c[1],json.dumps(BR))+"""
  // boardwalk (rebuilt in 2023) with railings, and the viewing platform
  {const P=[[-938,-718],[-995,-709],[-1116,-765],[-1150,-854],[-1131,-986],[-1088,-1062]];const V=[];P.forEach((a,i)=>{if(i){const b=P[i-1],n=Math.ceil(Math.hypot(a[0]-b[0],a[1]-b[1])/30);for(let k=1;k<=n;k++)V.push([b[0]+(a[0]-b[0])*k/n,b[1]+(a[1]-b[1])*k/n]);}});
   const Q=V.map(a=>{const q=G(a[0],a[1]);q.y+=0.28;return q;});Q.forEach((q,i)=>{if(!i)return;const a=Q[i-1],dx=q.x-a.x,dz=q.z-a.z,L=Math.hypot(dx,dz)||1,ox=-dz/L*0.34,oz=dx/L*0.34;bar(a,q,0.62,"#8FA394",0.1);[-1,1].forEach(s=>{const u=new THREE.Vector3(a.x+ox*s,a.y+0.5,a.z+oz*s),v=new THREE.Vector3(q.x+ox*s,q.y+0.5,q.z+oz*s);bar(u,v,0.05,"#5F7A68");part(world,box,"#5F7A68",v.x,v.y-0.25,v.z,0.05,0.55,0.05,0);});});}
  // Verdigre Bridge (photos): a 160-foot brown iron truss with a curved top, on tall concrete piers
  {const A=G(-600,-212),B=G(-636,-472),y=Math.max(A.y,B.y)+1.15;const a=new THREE.Vector3(A.x,y,A.z),b=new THREE.Vector3(B.x,y,B.z),d=b.clone().sub(a),L=d.length(),u=d.clone().normalize(),w=new THREE.Vector3(-u.z,0,u.x).multiplyScalar(0.62),CB="#7B5646";
   bar(a,b,1.1,"#A48A6A",0.14);const N=8,f0=0.1,f1=0.9,top=i=>1.5+1.35*Math.sin(Math.PI*(i)/(N));
   [-1,1].forEach(s=>{let pt=null,pb=null;for(let i=0;i<=N;i++){const base=a.clone().addScaledVector(d,f0+(f1-f0)*i/N).addScaledVector(w,s),tp=base.clone();tp.y+=(i===0||i===N)?0.1:top(i);if(i>0&&i<N)bar(base,tp,0.08,CB);if(pt){bar(pt,tp,0.13,CB);bar(i<=N/2?pb:pt,i<=N/2?tp:base,0.06,CB);}pt=tp;pb=base;}bar(a.clone().addScaledVector(w,s),b.clone().addScaledVector(w,s),0.1,CB);});
   for(let i=1;i<N;i++){const m=a.clone().addScaledVector(d,f0+(f1-f0)*i/N);m.y+=top(i);bar(m.clone().add(w),m.clone().sub(w),0.07,CB);}
   [0.1,0.9].forEach(f=>{const m=a.clone().addScaledVector(d,f);part(world,box,"#C9C2B4",m.x,m.y-0.7,m.z,0.5,1.3,1.3,1.03);});}
"""
    CVS=[CV(c,82,180,2392,2296),CV((-1145,-1040),44,180,2296,2291)]
    run('smith','smith-falls','Smith Falls','Smith Falls State Park on the Niobrara River, near Valentine and Sparks, Nebraska',p,R,
     {'A1':(0,0,'A'),'A2':(-618,-340,'A'),'A3':(-938,-718,'A'),'A4':(-1088,-1062,'A')},
     [('A1','A','Trailhead by the river','Park on the north side, near the campground. You need a Nebraska State Park entry permit for your car. Lots of people get here by canoe or tube instead.'),
      ('A2','A','Verdigre Bridge','This 160-foot iron truss used to carry cars over Verdigre Creek, about 100 miles away. It was taken apart, and in 1996 it was put back together here as a footbridge over the Niobrara.'),
      ('A3','A','Start of the boardwalk','A 500-foot boardwalk, rebuilt in 2023, goes into the little side canyon. It’s raised up so nobody steps on the rare plants.'),
      ('A4','A','Smith Falls','The tallest waterfall in Nebraska, 63 feet. The water comes over the edge and spreads out around a round bulge of rock, so it’s shaped like a bell. There are steps down if you want to stand in it. It’s cold.')],
     [dict(id='A',name='Smith Falls Trail',short='Smith Falls',official=0.8,unit='round trip',route='Out and back',time='30–45 min',level='Easy',every=45,desc='Over the Niobrara River on an old iron bridge, then along a boardwalk into a cool side canyon with the tallest waterfall in Nebraska. Back the same way.')],
     G,20,1.3,99999,'east',[dict(id='sf',**p.creek(['404318779'],(-1300,-850,-1010,-300),minor=True,every=40))],CL,CVS,
     cone(c,(-1140,-700),430,120,90)+[(-x*0+x,n,130) for x,n,_ in []]+[(x,n,140) for x in range(-1900,900,120) for n in [0] if False]+along(R,'A',45,40)+[(-620,-340,170),(-480,-345,130),(-760,-325,130)],
     [sp('leadplant','Leadplant','Amorpha canescens','#7C5BB5','spike',[6,7],'Purple spikes with little orange dots, over silvery leaves. It’s a prairie plant, and people record it here the most. The roots can go down more than 10 feet.',700),
      sp('lfbeard','Large-flowered beardtongue','Penstemon grandiflorus','#C9A6E0','tube',[5,6],'Big lavender flowers on a tall stalk. Bumblebees climb all the way inside.',700),
      sp('rcolumbine','Red columbine','Aquilegia canadensis','#E0523A','tube',[5,6],'Red and yellow lanterns hanging on thin stems in the shady canyon. Hummingbirds love it.',350),
      sp('pclover','Purple prairie clover','Dalea purpurea','#B04AA8','pompom',[6,7,8],'A little cone with a bright purple ring of flowers that moves up as summer goes on.',700),
      sp('cviolet','Canada violet','Viola canadensis','#F4F0FA','cup',[5,6],'White violets with yellow centers. They need cool shade, so the canyon by the falls is perfect.',300),
      sp('blazing','Scaly blazing star','Liatris squarrosa','#A45BC4','star',[7,8],'Fuzzy purple stars on the dry hills above the river. Butterflies show up for it.',700)],
     [('deer','A',0.12,1,260,'path'),('snake','A',0.06,-1,130,'at'),('deer','A',0.36,1,330,'at'),('snake','A',0.3,-1,200,'at')],
     ['deer','snake','eagle','vulture','woodpecker'],
     {'deer':('White-tailed deer','They come down to the Niobrara to drink, mostly early and late in the day.'),'snake':('Bullsnake','Big, brown and yellow, and harmless. It hisses and shakes its tail to pretend it’s a rattlesnake.'),'eagle':('Bald eagle','They sit in the cottonwoods along the river and watch for fish.'),'vulture':('Turkey vulture','The big dark birds that tip side to side over the canyon, riding the warm air.'),'woodpecker':('Red-headed woodpecker','The whole head is red, like it was dipped in paint. It likes the old trees by the river.')},
     dict(h2='Nebraska’s tallest waterfall',p='Smith Falls State Park is on the Niobrara National Scenic River, 18 miles east of Valentine, Nebraska. The canyon stays so cool that paper birch trees still grow here, left over from after the last ice age. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A2 is the old bridge and A4 is the waterfall.',wild_h='Wildlife along the Niobrara',note='Smith Falls State Park (Nebraska Game and Parks Commission). AllTrails marks the Jim MacAllister Nature Trail next to it as closed, so I left it off. Stay on the boardwalk in the canyon, because some of the plants there are rare.'+NOTE),
     {'A':[('Smith Falls State Park · National Park Service','https://www.nps.gov/places/smith-falls-state-park.htm'),('New boardwalk at Smith Falls · Nebraska Game and Parks','https://outdoornebraska.gov/about/press-events/news/smith-falls-reopens-with-new-boardwalk'),('Smith Falls Trail · AllTrails',AT+'nebraska/smith-falls-trails')]},{'all':-2.75,'A':-2.9},
     'Smith Falls State Park near Valentine, Nebraska: the old Verdigre Bridge and the boardwalk to the state’s tallest waterfall, as an interactive 3D map.')
    ground('smith-falls'); tune('smith-falls',{},[[-1112,-1170,220],[-620,-340,170]])

if WH=='devilskettle':
    p=Park('devilskettle',47.819766,-90.053113); V=(945,3400); pts=[(0,0),(420,0),(1480,2800),V,(1480,2800),(420,0),(0,0)]
    R={'A':route_xy(p,*pts)}; Park.smooth_E(R['A'],7); p.describe(R['A'],'A')
    G=(-1200,3000,-900,4600); c=(922,3352); RK=['#6B4A42','#7A5549','#5B3E38','#84604F']; GR=['#8C877D','#9A958A','#7A756C']; cu=(1172,3000)
    CL=KIT2+"""
  // Devil's Kettle (photos): the Brule River splits around a knob of dark reddish rhyolite. The right half drops to a black pool; the left half pours into a hole in the rock and disappears
"""+LF(c,118,52,50,dict(e0=852,e1=712,nc=13,jit=0.12,taper=0.0,tj=0.9,mf=0.3,L=[[0,1,1.0,RK,46],[0.3,1,0.84,RK,26]],st=[[-30,46,84,42,-4]],pool=0.6,pf=0.1,pc='#4F6F73',blocks=12,bs=0.8,bc=RK,moss='#6E8F4E',seed=9))+"""
  {const K=[846,3440],eK=822,v=Wv(K[0],K[1],eK),RK=%s,rw=52*S;
   // the knob with the kettle in it, lower than the rim so the hole shows
   const hh=v.y-Wv(K[0],K[1],716).y;part(world,new THREE.CylinderGeometry(rw*1.0,rw*1.3,hh,12),RK[0],v.x,v.y-hh/2,v.z,1,1,1,1.03,false);
   const tr=part(world,new THREE.TorusGeometry(rw*0.8,rw*0.22,7,18),RK[1],v.x,v.y+0.02,v.z,1,1,1,1.03);rot(tr,Math.PI/2,0,0);
   part(world,new THREE.CylinderGeometry(1,1,0.05,22),"#0E0B0A",v.x,v.y+0.1,v.z,rw*0.66,1,rw*0.66,0,false);
   ribbon([[850,3560,884,34],[849,3530,882,34],[848,3508,874,33],[847,3488,858,32],[846,3470,838,31],[846,3458,826,30]]);mistAt(Wv(846,3458,830),4,0.2);
   [[790,3500,34],[800,3535,34],[898,3520,30],[905,3550,30]].forEach(([x,n,r],i)=>{const t=Wv(x,n,884-i*3),b=G(x,n).y-0.4,h=Math.max(0.5,t.y-b);part(world,new THREE.CylinderGeometry(r*S,r*S*1.2,h,7),RK[i%%4],t.x,b+h/2,t.z,1,1,1,1.03,false);});
   part(world,box,RK[2],Wv(848,3545,880).x,(Wv(848,3545,878).y+G(848,3545).y)/2,Wv(848,3545,880).z,70*S,Math.max(0.4,Wv(848,3545,878).y-G(848,3545).y),60*S,0);}
  // Upper Falls: a wide, low drop farther down
"""%json.dumps(RK)+LF(cu,78,300,72,dict(e0=758,e1=703,nc=15,jit=0.1,taper=0.0,tj=0.6,mf=0.3,L=[[0,1,1.0,RK,40],[0.45,1,0.8,RK,22]],st=[[0,70,92,22,0]],pool=0.55,pf=0.15,pc='#6E979B',blocks=8,bs=0.6,bc=RK,moss='#6E8F4E',seed=4))+"""
  // the long wooden stairway
  {const P=[[1665,2640],[1600,2700],[1555,2740],[1504,2781]];for(let i=0;i<3;i++)for(let k=0;k<7;k++){const t=k/7,x=P[i][0]+(P[i+1][0]-P[i][0])*t,n=P[i][1]+(P[i+1][1]-P[i][1])*t,q=G(x,n),m=part(world,box,"#B08A5C",q.x,q.y+0.2,q.z,0.75,0.1,0.2,1.03);rot(m,0,0.8,0);}}
  // trail bridge over the Brule
  {const a=G(335,-25),b=G(395,20);a.y=b.y=Math.max(a.y,b.y)+0.35;const d=b.clone().sub(a).normalize();a.addScaledVector(d,-0.7);b.addScaledVector(d,0.7);bar(a,b,0.6,"#A9825A",0.12);const w=new THREE.Vector3(-d.z,0,d.x).multiplyScalar(0.3);[-1,1].forEach(s=>{const u=a.clone().addScaledVector(w,s),v=b.clone().addScaledVector(w,s);u.y+=0.45;v.y+=0.45;bar(u,v,0.07,"#8C6A47");});}
  // deck at the viewpoint
  {const q=G(935,3372);part(world,box,"#B08A5C",q.x,q.y+0.35,q.z,1.6,0.14,1.2,1.04);part(world,box,"#8C6A47",q.x-0.75,q.y+0.95,q.z,0.07,0.08,1.2,0);[-0.5,0,0.5].forEach(k=>part(world,box,"#8C6A47",q.x-0.75,q.y+0.65,q.z+k,0.07,0.6,0.07,0));}
"""
    CVS=[CV(c,126,12,852,712)]+[CV(q,r,14,e+20,e) for q,r,e in (((895,3335),58,715),((908,3270),54,714),((930,3210),52,713),((965,3150),52,712),((1010,3100),50,711))]+[CV(cu,84,300,758,703),CV((1235,2965),46,300,712,703)]
    run('devilskettle','devils-kettle','Devil’s Kettle','Devil’s Kettle in Judge C.R. Magney State Park, near Grand Marais, Minnesota',p,R,
     {'A1':(0,0,'A'),'A2':(390,10,'A'),'A3':(1585,2715,'A'),'A4':(1343,2987,'A'),'A5':(945,3400,'A')},
     [('A1','A','Judge C.R. Magney trailhead','The state park is on Highway 61, about 14 miles past Grand Marais. Cars need a Minnesota State Parks permit, and you can buy one at the pay station here.'),
      ('A2','A','Brule River bridge','The trail crosses the river and follows its edge uphill through birch, spruce and cedar. This part is also the Superior Hiking Trail.'),
      ('A3','A','The long stairs','About 175 wooden steps go down to the river. It’s fine until you remember you have to climb them again on the way back.'),
      ('A4','A','Upper Falls','A wide, low waterfall on the Brule. It’s a nice place to rest before the last climb.'),
      ('A5','A','Devil’s Kettle','The river splits in two. One side drops about 50 feet into a pool. The other side pours into a hole in the rock and just disappears. For years people wondered where it went. In 2016 scientists measured 123 cubic feet per second above the falls and 121 below, so the water comes back to the river underground.')],
     [dict(id='A',name='Devil’s Kettle Trail',short='Devil’s Kettle',official=2.0,unit='round trip',route='Out and back',time='1.5–2 hr',level='Moderate',every=75,desc='Up the Brule River on the Superior Hiking Trail, down a long staircase, past the Upper Falls and on to the waterfall where half the river vanishes. Back the same way, with the stairs going up.')],
     G,40,1.2,99999,'conifer',[dict(id='br',**p.creek(['86215928','86214615','86194170'],G,minor=False,every=70)),dict(id='ga',**p.creek(['86196220'],G,minor=True,every=90))],CL,CVS,
     cone(c,(960,3100),520,230,150)+[(846,3500,190),(800,3440,150),(1172,3000,170),(1260,2940,130)]+along(R,'A',80,46),
     [sp('bunchberry','Canadian bunchberry','Cornus canadensis','#FBFAF2','cup',[6],'A tiny dogwood with four white petals that really aren’t petals. People record it here more than any other plant. Red berries come later.',700,[8,9]),
      sp('bluebead','Bluebead lily','Clintonia borealis','#E9D75A','tube',[6],'Yellow bells, then shiny dark blue berries. Please don’t eat them.',700,[8]),
      sp('marigold','Marsh marigold','Caltha palustris','#F5C518','cup',[5],'Bright yellow, in wet spots and little streams, right after the snow melts.',300),
      sp('thimbleberry','Thimbleberry','Rubus parviflorus','#FBFAF5','cup',[6,7],'White flowers and giant fuzzy leaves. The red berries look like thimbles and taste like tart raspberries.',700,[8]),
      sp('tbluebell','Tall bluebell','Mertensia paniculata','#7FA0E6','tube',[6],'Bunches of blue bells that start out as pink buds. It’s mostly a northern plant.',600),
      sp('twinflower','Twinflower','Linnaea borealis','#F4B6C6','tube',[6,7],'Two tiny pink bells on each stem, over mossy logs. You have to get down low to smell it.',600)],
     [('moose','A',0.2,1,520,'at'),('squirrel','A',0.06,1,120,'at'),('bear','A',0.32,1,560,'at'),('squirrel','A',0.4,1,130,'at'),('moose','A',0.12,1,760,'at')],
     ['moose','bear','squirrel','ptarmigan','eagle'],
     {'moose':('Moose','The North Shore is moose country. Go slow on Highway 61 at dusk.'),'bear':('Black bear','They live in these woods and mostly want to be left alone. Keep food packed up at the campground.'),'squirrel':('American red squirrel','Loud for something so small. The piles of cone scales on the stumps are theirs.'),'ptarmigan':('Ruffed grouse','A speckled brown bird that explodes out of the brush and scares everybody. In spring the males drum on logs with their wings.'),'eagle':('Bald eagle','Often seen along the Lake Superior shore, just below the park.')},
     dict(h2='Where half a river disappears',p='Judge C.R. Magney State Park is on the North Shore of Lake Superior, near Grand Marais, Minnesota. At Devil’s Kettle the Brule River splits around a lump of old volcanic rock, and one half pours into a deep hole. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A5 is Devil’s Kettle.',wild_h='Wildlife on the North Shore',note='Judge C.R. Magney State Park (Minnesota DNR). The trail is rocky and uneven, and the stairs get icy in the cold months. Please don’t climb past the railings to look in the kettle. Dogs need a leash no longer than six feet.'+NOTE),
     {'A':[('Park map and guide · Minnesota DNR (PDF)','https://files.dnr.state.mn.us/maps/state_parks/spk00193.pdf'),('The Devil’s Kettle mystery · Minnesota DNR','https://dnr.state.mn.us/mcvmagazine/issues/2017/mar-apr/devils-kettle-mystery.html'),('Devil’s Kettle · AllTrails',AT+'minnesota/devils-kettle')]},{'all':-0.1,'A':-0.1},
     'Devil’s Kettle near Grand Marais, Minnesota: the Judge C.R. Magney State Park trail to the waterfall where half a river disappears, as an interactive 3D map.')
    ground('devils-kettle'); tune('devils-kettle',{},[[900,3380,330],[1180,2990,220]])

if WH=='amnicon':
    p=Park('amnicon',46.6100,-91.8911); S0=(188,-40)
    R={'A':route_xy(p,S0,(-11,361),(-230,454),(-11,361),(-87,324),(-146,365),(-352,182),(-221,-3),(9,15),(55,-79),(9,15),(-93,174),(-87,324),(-11,361),S0),
       'B':route_xy(p,(-286,-354),(-336,-248),(-694,178),(-1480,571),(-1763,831),(-1480,571),(-1802,273),(-1588,13),(-787,-77),(-336,-248),(-286,-354)),
       'C':route_xy(p,(386,-921),(422,-680),(297,-390),(55,-79),(9,15),(-221,-3),(-352,182),(-146,365),(-87,324),(-93,174),(9,15),(55,-79),(297,-390),(-286,-354),(-336,-248),(-694,178),(-1318,518),(-1802,273),(-2411,1016),(-2162,-40),(-2441,-585),(-1198,-1357),(-760,-1119),(386,-921))}
    for q in R: Park.smooth_E(R[q],5); p.describe(R[q],q)
    G=(-3300,1260,-2250,1890); BA=['#4F4A48','#5D5754','#6B6561','#45403F']; RS=['#9C4F38','#AE5E43','#8A4230','#B96E50']
    cu=(68,66); cl=(-128,400); cs=(-150,-72)
    CL=KIT2+"""
  // Upper Falls (photos): a white curtain sliding off a block of dark basalt into an amber pool
"""+LF(cu,46,158,66,dict(e0=812,e1=762,nc=15,jit=0.16,taper=0.0,tj=0.9,mf=0.2,L=[[0,1,1.0,BA,44],[0.4,1,0.8,BA,22]],st=[[0,34,48,18,0]],pool=0.6,pf=0.12,pc='#B98A4E',blocks=10,bs=0.6,bc=BA,moss='#6E8F4E',seed=4))+"""
  // Lower Falls (photos): under the covered bridge, a fan of white water over flat layers of red sandstone
"""+LF(cl,66,128,84,dict(e0=790,e1=734,nc=19,jit=0.04,taper=0.0,tj=0.3,mf=0.5,L=[[0,0.2,0.98,RS,44],[0.18,0.42,1.04,RS,42],[0.4,0.64,0.98,RS,44],[0.62,1,1.05,RS,44]],st=[[0,34,62,26,0],[-24,12,22,24,-6],[24,12,22,24,6]],pool=0.72,pf=0.1,pc='#A87A46',blocks=8,bs=0.5,bc=RS,moss='#7FA05A',seed=6))+"""
  // Snake Pit Falls
"""+LF(cs,40,80,66,dict(e0=792,e1=750,nc=11,jit=0.12,taper=0.0,tj=0.6,mf=0.2,L=[[0,1,1.0,BA,34],[0.5,1,0.8,RS,20]],st=[[0,24,34,14,0]],pool=0.55,pf=0.1,pc='#B98A4E',blocks=6,bs=0.5,bc=BA,moss='#6E8F4E',seed=2))+"""
  // Horton Covered Bridge (photos): a long brown wooden shed over the river, with a shallow roof and open sides above the railing
  {const a=G(-104,312),b=G(-22,364);a.y=b.y=Math.max(a.y,b.y,Wv(-63,340,790).y)+0.35;const d=b.clone().sub(a),L=d.length()*1.35,g=new THREE.Group();g.position.copy(a.clone().add(b).multiplyScalar(0.5));g.rotation.y=-Math.atan2(d.z,d.x);world.add(g);const W="#8A5A3A",D="#6E452C";
   part(g,box,D,0,0,0,L,0.16,1.15,1.04);[-1,1].forEach(s=>{part(g,box,W,0,0.36,0.54*s,L,0.5,0.07,1.04);for(let i=0;i<=8;i++)part(g,box,D,-L/2+L*i/8,0.75,0.54*s,0.08,1.25,0.09,0);part(g,box,W,0,1.3,0.54*s,L,0.14,0.09,0);
     const r=part(g,box,"#7A5138",0,1.62,0.37*s,L*1.06,0.07,0.95,1.03);rot(r,0.52*s,0,0);});[-1,1].forEach(s=>{const t=new THREE.Shape();t.moveTo(-0.6,0);t.lineTo(0.6,0);t.lineTo(0,0.42);const m=part(g,new THREE.ShapeGeometry(t),W,L/2*s,1.36,0,1,1,1,0);m.material.side=THREE.DoubleSide;rot(m,0,Math.PI/2,0);});}
  // the old brownstone quarry pond
  lakeAt(%s,720);
  {const r=rng(6);[[-1790,900],[-1800,960],[-1840,1000],[-2040,900],[-2060,840],[-1770,860]].forEach(([x,n],i)=>{const v=G(x,n);part(world,box,['#9C4F38','#AE5E43'][i%%2],v.x,v.y+0.25,v.z,0.7+r()*0.5,0.5+r()*0.5,0.5,1.03);});}
"""%json.dumps([[round(t) for t in p.xy(q)] for q in p.WID["34020174"]["p"]][:-1])
    CVS=[CV(cu,50,158,812,762),CV((40,120),44,152,766,761),CV((10,190),42,152,763,758),CV((-5,260),42,152,760,756),CV(cl,72,128,786,736),CV((-215,420),52,128,742,734),CV((-300,360),44,128,738,733),CV(cs,48,80,786,752),CV((-215,-92),36,80,756,751)]
    run('amnicon','amnicon-falls','Amnicon Falls','Amnicon Falls State Park in South Range, near Superior, Wisconsin',p,R,
     {'1':(-63,340,'AC'),'A1':(188,-40,'A'),'A2':(-200,459,'A'),'2':(-291,62,'AC'),'3':(48,-30,'AC'),'B1':(-286,-354,'B'),'B2':(-1763,831,'B'),'C1':(386,-921,'C'),'C2':(-1198,-1357,'C')},
     [('A1','A','Falls parking area','Start here for the short loop. You need a Wisconsin State Park vehicle sticker, and the park is open from 6 in the morning to 11 at night.'),
      ('1','AC','Horton Covered Bridge','Only a few of these bowstring bridges are left. It was a highway bridge first. It was moved here in 1930 so people could reach the island, and the Civilian Conservation Corps put the roof on in 1939.'),
      ('A2','A','Lower Falls','Look back upstream and you get the picture everybody takes: the river fanning out over red sandstone, with the covered bridge right on top.'),
      ('2','AC','Snake Pit Falls','On the far side of the island, part of the river drops through a narrow twisty channel. The basalt rocks here are old lava.'),
      ('3','AC','Upper Falls','The river slides off a block of dark basalt, lava that cooled about a billion years ago. The water looks like root beer because of tannins from the bogs upstream.'),
      ('B1','B','Thimbleberry trailhead','The loop starts by the campground road. The path gets narrow in summer, and there’s poison ivy, so wear long pants.'),
      ('B2','B','Old quarry pond','A short spur goes past a quiet pond. It used to be a brownstone quarry.'),
      ('C1','C','Park Road picnic area','The long loop starts along the calm part of the river, above all the falls.'),
      ('C2','C','Snowshoe Trail','Tall pines and not many people. In winter this really is a snowshoe trail.')],
     [dict(id='A',name='Amnicon Falls and Snake Pit Falls Loop',short='Falls Loop',official=0.6,unit='loop',route='Loop',time='30–45 min',level='Easy',every=45,desc='Through the covered bridge and around the island in the middle of the river, past all the big waterfalls.'),
      dict(id='B',name='Thimbleberry Trail Loop',short='Thimbleberry',official=1.0,unit='loop',route='Loop',time='30 min',level='Easy',every=60,desc='A quiet loop in the woods downstream of the falls, with a side path to an old quarry pond.'),
      dict(id='C',name='Falls and Campground Loop',short='Campground Loop',official=2.7,unit='loop',route='Loop',time='1–1.5 hr',level='Easy',every=80,desc='The falls and the island first, then the Thimbleberry and Snowshoe trails through the woods and back past the campground.')],
     G,38,1.6,99999,'conifer',[dict(id='am',**p.creek(['23592846','685996378'],G,minor=False,every=60)),dict(id='am2',**p.creek(['23592867'],G,minor=False,every=60))],CL,CVS,
     [(74,52,130),(90,-10,90),(20,180,80),(-128,400,150),(-63,340,110),(-230,420,120),(-320,380,110),(-420,330,110),(-150,-72,110),(-220,-90,90),(-300,-50,90),(-1918,853,150)]+along(R,'A',45,42)+along(R,'C',70,40),
     [sp('thimbleberry','Thimbleberry','Rubus parviflorus','#FBFAF5','cup',[6,7],'The trail is named after it. White flowers, huge soft leaves, and red berries in late summer.',700,[7,8]),
      sp('marigold','Marsh marigold','Caltha palustris','#F5C518','cup',[4,5],'Shiny yellow flowers in the wet spots. One of the first things to bloom.',300),
      sp('woodanemone','Wood anemone','Anemonoides quinquefolia','#FBFAF8','star',[5],'One small white flower on a thin stem that shakes in any wind. It closes up at night.',700),
      sp('bluebead','Bluebead lily','Clintonia borealis','#E9D75A','tube',[5,6],'Yellow bells, then dark blue berries that you should not eat.',700,[8]),
      sp('rcolumbine','Red columbine','Aquilegia canadensis','#E0523A','tube',[5,6],'Red and yellow lanterns that grow right out of cracks in the rock.',500),
      sp('bunchberry','Canadian bunchberry','Cornus canadensis','#FBFAF2','cup',[5,6],'A tiny dogwood that covers the ground under the pines. Red berries come later.',700,[8,9])],
     [('deer','B',0.3,1,150,'path'),('squirrel','A',0.1,1,90,'at'),('bear','C',0.75,-1,330,'at'),('squirrel','C',0.6,1,110,'at'),('deer','C',0.85,1,200,'at')],
     ['deer','squirrel','bear','eagle','gull'],
     {'deer':('White-tailed deer','Easy to see around the campground in the evening.'),'squirrel':('American red squirrel','Small and loud, and it thinks the pines are all its own.'),'bear':('Black bear','They do come through the park. Keep your food in the car.'),'eagle':('Bald eagle','They fly between the river and Lake Superior, which is only a few miles north.'),'gull':('Ring-billed gull','People record this one the most around here. It comes inland from Lake Superior and would like your sandwich.')},
     dict(h2='A covered bridge over root-beer water',p='Amnicon Falls State Park is in South Range, just outside Superior, Wisconsin. The falls are here because of the Douglas Fault, a huge crack where old lava got pushed up over younger sandstone. So the upper falls are black rock and the lower falls are red. Click anything on the trail for a quick note.',numbers='Plain numbers mark spots more than one trail reaches. Lettered stops are on one trail only: A2 is the view of the Lower Falls.',wild_h='Wildlife near Lake Superior',note='Amnicon Falls State Park (Wisconsin DNR). The rocks by the river are slippery and the current is strong in spring, so be careful near the edge. Ticks and poison ivy live along the narrow trails.'+NOTE),
     {'A':[('Amnicon Falls State Park · Wisconsin DNR','https://dnr.wisconsin.gov/topic/parks/amnicon'),('Falls and Snake Pit Falls Loop · AllTrails',AT+'wisconsin/amnicon-falls-and-snake-pit-falls-trail-loop')],'B':[('Hiking at Amnicon Falls · Wisconsin DNR','https://dnr.wisconsin.gov/topic/parks/amnicon/recreation/hiking'),('Thimbleberry Trail Loop · AllTrails',AT+'wisconsin/thimbleberry-trail-loop')],'C':[('Falls and Campground Loop · AllTrails',AT+'wisconsin/amnicon-falls-and-campground-loop')]},{'all':-2.3,'A':-2.3,'B':-2.3,'C':-2.3},
     'Amnicon Falls State Park near Superior, Wisconsin: waterfalls, the Horton Covered Bridge and the Thimbleberry loop as an interactive 3D map with stops, wildlife and wildflowers.')
    ground('amnicon-falls'); tune('amnicon-falls',{'A':6.5,'B':2.8,'C':2.4},[[70,60,170],[-128,400,230],[-63,340,170],[-150,-72,150]])
