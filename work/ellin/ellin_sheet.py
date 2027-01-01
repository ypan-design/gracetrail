
import sys,json,math,os
sys.argv=[sys.argv[0],'ellinor']+sys.argv[1:]
exec(open('/home/user/claude/parks/gtb_m23h.py').read())
_E=json.load(open('/home/user/gtb/ellin/ph_ellinor.json'))
def _clean(x): return {k:v for k,v in x.items() if k in ('f','by','lic','src','t')}
_byf={x['f'].split('/')[-1]:x for g in _E['sph'].values() for v in g.values() for x in v}
def _one(fn): return [_clean(_byf[fn])]
_J['sph']['ellinor']={'animal':{'chipmunk':_one('sp_neotamiasamoenuscaurinus_227023336.jpg'),'deer':_one('sp_odocoileushemionuscolumbianus_290985403.jpg'),'squirrel':_one('sp_tamiasciurusdouglasii_157348072.jpg'),'jay':_one('sp_perisoreuscanadensis_227023365.jpg'),'grouse':_one('sp_dendragapusfuliginosus_364106044.jpg'),'woodpecker':_one('sp_dryocopuspileatus_213607851.jpg')},
 'flower':{'beargrass':_one('sp_xerophyllumtenax_223007952.jpg'),'pasque':_one('sp_pulsatillaoccidentalis_223007900.jpg'),'heath':_one('sp_phyllodoceempetriformis_227023301.jpg'),'lily':_one('sp_liliumcolumbianum_230237640.jpg'),'valerian':_one('sp_valerianasitchensis_223007778.jpg'),'harebell':_one('sp_campanulapiperi_179933283.jpg'),'penstemon':_one('sp_penstemondavidsonii_227023303.jpg'),'columbine':_one('sp_aquilegiaformosa_234472131.jpg')}}
_J['pm']['ellinor']={i:_clean(v) for i,v in _E['pm'].items()}
SPK['ellinor']={'Upper trailhead':['16'],'Old-growth forest':['3','1'],'Trail junction':['0'],'Timberline and the winter route':['40','10'],'Stair-step switchbacks':['22','9'],'The chute':['24'],'Mount Ellinor summit':['23','25','15','26']}
print('WILD jay:',_mk.WILD_LIB.get('jay','')[:120]); print('grouse' in _mk.WILD_LIB, 'junco' in _mk.WILD_LIB)
p=Park('ellinor',47.5105,-123.2479)
S=(-3147,4047); UT=(107,-83); LT=(3979,-1238); WS=(-2172,1304)
R={'A':route_xy(p,UT,S,UT,avoid=('winter',)),'B':route_xy(p,LT,S,LT,avoid=('winter',)),'C':route_xy(p,LT,WS,S,WS,LT)}
for q in R: Park.smooth_E(R[q],9); p.describe(R[q],q)
def _at(k,mi): return [round(v) for v in p.at_mile(R[k],mi)[0]]
J1=_at('A',0.30); ST2=_at('A',1.15); OG=_at('B',0.85); CH=[-2113,3011]
print('pts',J1,ST2,OG)
if DRY: sys.exit(0)

_mk.WILD_LIB['jay']='jay:{name:"%s",color:"#7E868C",sum:"%s"}'
_mk.WILD_LIB.setdefault('grouse','grouse:{name:"%s",color:"#5E5448",sum:"%s"}'); _mk.WILD_DEFAULT.setdefault('grouse',('Sooty grouse',''))
import fauna as _fa
_fa.TREE_RULES['ell']='if(e>5450){type=null;}\n    else if(g>1.35)type=null;\n    else if(e>4550){type=tr()<.55?"conifer":null;p=0.16+cl*.1;}\n    else{type="conifer";p=0.62+cl*.2;}'
SX,SN=S
# chute: winter-route points between 4,750 and 5,800 ft
_iw=[i for i,(q,e) in enumerate(zip(R['C']['pts'],R['C']['E'])) if R['C']['cum'][i]<R['C']['cum'][-1]/2 and 4750<e<5800]
_ch=[[round(R['C']['pts'][i][0]),round(R['C']['pts'][i][1])] for i in _iw[::3]]
print('chute pts',len(_ch),_ch[:2],_ch[-2:])
CL="""
  // Mount Ellinor summit block (photos): a dark, broken basalt summit of jagged rock spires above the last meadows; drawn larger than life
  {const r=rng(31),rk=["#4E4B48","#5C5853","#3F3C3A","#6A655E","#57524C"],SX=%d,SN=%d;
   for(let i=0;i<70;i++){const a=r()*6.283,d=Math.sqrt(r())*420,x=SX+Math.sin(a)*d,n=SN+Math.cos(a)*d,q=G(x,n),s=(0.6+r()*1.1)*S*48,h=s*(0.9+r()*1.4)*(1.2-d/560);part(world,ico,rk[i%%5],q.x,q.y+h*0.3,q.z,s*(0.7+r()*.4),Math.max(s*0.55,h),s*(0.7+r()*.4),1);}
   const cn=new THREE.ConeGeometry(1,1,5);[[0,0,4.2],[70,-50,3.0],[-60,40,2.6],[130,30,2.2],[-110,-70,2.0],[200,60,1.7],[40,110,1.9]].forEach(([dx,dn,k],j)=>{const q=G(SX+dx,SN+dn);part(world,cn,rk[j%%5],q.x,q.y+k*S*70,q.z,S*90*(0.8+k*0.12),k*S*140,S*80*(0.8+k*0.12),1);});}
  // The chute (photos): the open gully the winter route climbs straight up, holding snow long after the switchbacks melt out; dark rock walls on both sides
  {const P=%s,W=420,pos=[],idx=[],r=rng(17),rk=["#4E4B48","#5C5853","#3F3C3A"];
   P.forEach((a,i)=>{const b=P[Math.min(i+1,P.length-1)],c=P[Math.max(i-1,0)],dx=b[0]-c[0],dn=b[1]-c[1],L=Math.hypot(dx,dn)||1,w=W*(0.7+0.5*i/(P.length-1));
     [-1,1].forEach(s=>{const x=a[0]-dn/L*s*w/2,n=a[1]+dx/L*s*w/2,v=G(x,n,0.35);pos.push(v.x,v.y,v.z);
       for(let k=0;k<2;k++){const xx=a[0]-dn/L*s*(w/2+40+r()*60),nn=a[1]+dx/L*s*(w/2+40+r()*60),q=G(xx,nn),ss=(0.7+r()*0.8)*S*38;part(world,ico,rk[(i+k)%%3],q.x,q.y+ss*0.5,q.z,ss,ss*(1.2+r()),ss,1);}});
     if(i<P.length-1){const k=i*2;idx.push(k,k+1,k+2,k+1,k+3,k+2);}});
   const g=new THREE.BufferGeometry();g.setAttribute("position",new THREE.Float32BufferAttribute(pos,3));g.setIndex(idx);g.computeVertexNormals();
   const m=new THREE.Mesh(g,new THREE.MeshLambertMaterial({color:"#F3F6F7",side:THREE.DoubleSide}));m.renderOrder=1;world.add(m);}
  // upper trailhead: vault toilet and sign
  {const q=G(%d,%d);part(world,box,"#8A6A4A",q.x,q.y+0.5,q.z,0.9,1.0,0.9,1.05);part(world,box,"#5A4030",q.x,q.y+1.05,q.z,1.1,0.12,1.1,1.05);}
"""%(SX,SN,json.dumps(_ch),UT[0]+60,UT[1]-60)
FS_U='https://www.fs.usda.gov/r06/olympic/recreation/mt-ellinor-upper-trailhead'; FS_L='https://fs.usda.gov/r06/olympic/recreation/mt-ellinor-lower-trailhead'; WTA='https://www.wta.org/go-hiking/hikes/mount-ellinor'
G_=(-5600,6200,-3800,7200)
run('ellinor','mount-ellinor','Mount Ellinor','Mount Ellinor, the 5,944-foot peak above Lake Cushman in the Olympic National Forest near Hoodsport, Washington',p,R,
 {'A1':(UT[0],UT[1],'A'),'B1':(LT[0],LT[1],'BC'),'A2':(J1[0],J1[1],'ABC'),'B2':(OG[0],OG[1],'BC'),'A3':(WS[0],WS[1],'ABC'),'A4':(ST2[0],ST2[1],'AB'),'C1':(CH[0],CH[1],'C'),'A5':(SX,SN,'ABC')},
 [('A1','A','Upper trailhead','At the end of Forest Road 2419-014, at about 3,500 ft. Vault toilet, no drinking water. Parking is $5 a day or $30 a year (Scan & Pay, the fee machine at Big Creek Campground, or a Northwest Forest Pass or Interagency pass); no cash on site. The Forest Service lists its season as early summer through fall.'),
  ('B1','BC','Lower trailhead','On Forest Road 2419 (Big Creek Road), 4.9 miles from FS Road 24, at about 2,600 ft. No fee here, and no restroom or water. Winter climbers start here.'),
  ('A2','ABC','Trail junction','The short upper trail meets the main Mount Ellinor Trail #812 at about 3,900 ft. From here everyone climbs the same way.'),
  ('B2','BC','Old-growth forest','The first mile from the lower trailhead climbs gently through second- and old-growth Douglas fir. After that the trail gets steeper and rougher.'),
  ('A3','ABC','Timberline and the winter route','At timberline the winter climbing route goes right and the summer trail goes left. The Forest Service calls this a good turnaround for less experienced hikers. Rock outcrops near the base of the chute look over Hood Canal, Lake Cushman and the Cascades.'),
  ('A4','AB','Stair-step switchbacks','Above timberline the summer trail climbs steep switchbacks, many with stair-step risers, through subalpine meadows with spring and summer wildflowers. Only experienced climbers should go on to the summit.'),
  ('C1','C','The chute','The winter route climbs straight up this open gully instead of the switchbacks. In winter and spring it is a steep snow climb that needs snow-navigation experience, avalanche knowledge and traction or other special gear. Check the Northwest Avalanche Center forecast before you go.'),
  ('A5','ABC','Mount Ellinor summit','5,944 ft, in the Mount Skokomish Wilderness. A rocky top with a view all the way around: Lake Cushman below, Hood Canal and Puget Sound to the east, and Mount Washington next door. The last pitch is steep rock, so take the way down slowly.')],
 [dict(id='A',name='Mount Ellinor from the upper trailhead',short='Upper trailhead',official=round(R['A']['mi'],1),unit='round trip',route='Out and back',time='2.5–3.5 hr',level='Hard',every=40,desc='The short, steep way up: about 2,300 ft of climbing in a mile and a half, past the junction with the main trail and the winter route at timberline, then up stair-stepped switchbacks and a rocky last pitch to the summit. AllTrails lists 3.4 mi.'),
  dict(id='B',name='Mount Ellinor Trail #812 from the lower trailhead',short='Lower trailhead',official=round(R['B']['mi'],1),unit='round trip',route='Out and back',time='4–5 hr',level='Hard',every=60,desc='The whole trail: a gentle first mile through old-growth Douglas fir, then steeper and rougher to the junction with the upper trail, timberline and the summit. No parking fee at this trailhead. AllTrails lists 6.3 mi.'),
  dict(id='C',name='Mount Ellinor winter route',short='Winter route',official=round(R['C']['mi'],1),unit='round trip',route='Out and back',time='5–7 hr',level='Hard',every=60,desc='The way climbers go in snow: up the main trail from the lower trailhead to timberline, then right, straight up the chute to the summit. In winter and spring it needs snow-navigation experience, avalanche knowledge and traction or special gear. AllTrails lists 6.0 mi.')],
 G_,60,1.0,5300,'ell',[],CL,[],
 [(SX,SN,520)]+[(x,n,110) for x,n in _ch]+along(R,'A',160,40)+along(R,'B',200,40),
 [sp('harebell',"Piper's harebell",'Campanula piperi','#7A6FD8','cup',[7,8],'A small blue-violet bellflower that grows only in the Olympic Mountains, tucked into rock cracks near the top. The Forest Service names it as one of Mount Ellinor’s flowers.',380),
  sp('beargrass','Common beargrass','Xerophyllum tenax','#F3EFD9','dome',[6,7],'The plant people record most here: tall stalks topped with a creamy plume of tiny flowers, rising out of grassy clumps on the open slopes.',440),
  sp('pasque','Western pasqueflower','Pulsatilla occidentalis','#F7F5EE','cup',[5,6,7],'Big white cups right after the snow melts, later turning into shaggy silver seed heads.',400),
  sp('heath','Pink mountain heather','Phyllodoce empetriformis','#D9589A','dome',[6,7,8],'A low evergreen mat with pink bells, along the meadow switchbacks.',400),
  sp('lily','Columbia lily','Lilium columbianum','#EE8A2E','cup',[6,7],'Nodding orange lilies with dark spots, in the forest openings and lower meadows.',420),
  sp('valerian','Sitka valerian','Valeriana sitchensis','#F6EEF2','dome',[6,7,8],'Flat clusters of white to pale pink flowers in the damp meadows.',420),
  sp('penstemon',"Davidson's penstemon",'Penstemon davidsonii','#A565C9','tube',[6,7,8],'Purple trumpets on low mats in the rocks near the summit.',380),
  sp('columbine','Western columbine','Aquilegia formosa','#E24A35','tube',[5,6,7],'Red and yellow hanging flowers with long spurs, at the forest edges.',420)],
 [('chipmunk','A',0.43,1,60,'at'),('squirrel','B',0.12,1,120,'at'),('deer','B',0.2,1,260,'path')],
 ['chipmunk','squirrel','deer','jay','grouse','woodpecker'],
 dict(chipmunk=('Yellow-pine chipmunk','The mammal people record most on Mount Ellinor: a small striped chipmunk that darts among the summit rocks. Please don’t feed it.'),
      squirrel=('Douglas’s squirrel','A small noisy tree squirrel that chatters from the firs and drops cones on the trail.'),
      deer=('Black-tailed deer','The small deer of western Washington, browsing the forest edges and lower meadows at dawn and dusk.'),
      jay=('Canada jay','The bird people record most here: a soft gray jay that may land close by at the summit hoping for a snack. Please don’t feed it.'),
      grouse=('Sooty grouse','A chunky gray-brown grouse of the mountain forest; in spring the males hoot from the treetops.'),
      woodpecker=('Pileated woodpecker','A crow-sized woodpecker with a red crest that chisels big oblong holes in old snags in the lower forest.')),
 dict(h2='A steep peak above Lake Cushman',p='Mount Ellinor rises at the southeast corner of the Olympic Mountains, above Lake Cushman and Hood Canal. A is the short, steep climb from the upper trailhead, B the whole Mount Ellinor Trail #812 from the lower trailhead, and C the winter route straight up the chute. Pick a trail to focus the model; click anything on it for a quick note.',
      numbers='Plain numbers mark spots more than one trail uses, like the lower trailhead, timberline and the summit. Lettered stops belong to one trail: C1 is the first stop on Trail C. All miles start at that trail’s trailhead.',
      wild_h='Wildlife on Mount Ellinor',
      note='Mount Ellinor Trail #812, Mount Skokomish Wilderness, Olympic National Forest (Hood Canal Ranger District, Quilcene office, 360-765-2200). From Hoodsport take SR 119 for 9 miles to FS Road 24, turn right for 1.6 miles to FS Road 2419, then 4.9 miles to the lower trailhead or 1.5 miles more and left on FS Road 2419-014 to the upper trailhead. The upper roads are steep and narrow. Upper trailhead: $5 a day or a Northwest Forest Pass; lower trailhead: no fee. The Forest Service lists the upper trailhead season as early summer through fall. Wilderness rules apply. In snow, check the Northwest Avalanche Center forecast.'+NOTE),
 {'A':[('Mt. Ellinor Upper Trailhead · Olympic National Forest',FS_U),('Mount Ellinor · Washington Trails Association',WTA),('Mount Ellinor via Upper Trailhead · AllTrails',AT+'washington/mount-ellinor-via-upper-trailhead')],
  'B':[('Mt. Ellinor Lower Trailhead · Olympic National Forest',FS_L),('Mount Ellinor Trail · AllTrails',AT+'washington/mount-ellinor-trail')],
  'C':[('Olympics avalanche forecast · Northwest Avalanche Center','https://nwac.us/avalanche-forecast/#/olympics'),('Mount Ellinor Winter Route · AllTrails',AT+'washington/mount-ellinor-winter-route--2')]},
 {'all':0.35,'A':0.35,'B':0.35,'C':0.35},
 'Mount Ellinor, Olympic National Forest, Washington: the upper and lower trails and the winter route to the 5,944-foot summit above Lake Cushman, as an interactive 3D map with stops, wildlife and wildflowers.',
 pal={"ground": "#C4E5C8", "groundN": "#ADD7B4", "oak": "#5E8A3E", "sycamore": "#9DBF4E", "gold": "#C9B24A", "conifer": "#2E5A3C"})
ground('mount-ellinor')
