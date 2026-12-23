import sys,json,math
_P='/home/user/claude/parks/'
_q=open(_P+'gtb_f18pm.py').read().split("if WH=='kilgore':")[0]
exec(_q)
import os
_G=json.load(open('/mnt/files/gtb/l23ph.json')) if os.path.exists('/mnt/files/gtb/l23ph.json') else {'sph':{},'pm':{}}
for _k,_v in _G['sph'].items(): _J['sph'][_k]=_v
for _k,_v in _G['pm'].items(): _J['pm'][_k]=_v
SPK.update({'chimney':{'Chimney Tops Trailhead':['12','5'],'Footbridges over Road Prong':['4','6'],'Chimney Tops observation point':['13','8','7']},
 'hawksbill':{'Hawksbill summit platform':['9','11','0','30'],'Byrds Nest 2 Shelter':['34']},
 'cascadepass':{'Cascade Pass':['5','7','15'],'Doubtful Lake viewpoint':['2','1'],'Sahale Arm':['0','8'],'Sahale Glacier Camp':['22','20']},
 'ingalls':{'Ingalls Pass':['24','19'],'Headlight Basin':['1'],'Lake Ingalls':['10','9','20']}})
def lake(p,fn,e,n=48):
    g=json.load(open(fn))[0]['geojson']['coordinates'][0]
    k=max(1,len(g)//n); P=[p.xy(c) for c in g[::k]]
    return 'lakeAt(%s,%d);\n'%(json.dumps([[round(a),round(b)] for a,b in P]),e)
def jn(p,r,pt):
    i=min(range(len(r['pts'])),key=lambda i:math.dist(r['pts'][i],pt)); return [round(r['pts'][i][0]),round(r['pts'][i][1])]
DRY=len(sys.argv)>2 and sys.argv[2]=='dry'
def bounds(R,m=1500):
    xs=[q[0] for k in R for q in R[k]['pts']]; ns=[q[1] for k in R for q in R[k]['pts']]
    return (int(round(min(xs)-m,-2)),int(round(max(xs)+m,-2)),int(round(min(ns)-m,-2)),int(round(max(ns)+m,-2)))
NPS_SM='Great Smoky Mountains National Park'
import mk_sheet as _mk
for _k,_n,_c in [('junco','Dark-eyed junco','#5B6068'),('coati','White-nosed coati','#8A6A48'),('roadrunner','Greater roadrunner','#7A6A55')]:
    _mk.WILD_LIB.setdefault(_k,_k+':{name:"%s",color:"'+_c+'",sum:"%s"}'); _mk.WILD_DEFAULT.setdefault(_k,(_n,''))
_fin23=finalize
_TL23={}
def finalize(folder,cfg,*a,**k):
    if WH in _TL23: cfg['treeline_ft']=_TL23[WH]
    return _fin23(folder,cfg,*a,**k)
def atE(r,e):
    i=next(i for i,v in enumerate(r['E']) if v>=e); return [round(r['pts'][i][0]),round(r['pts'][i][1])]
SPK.update({'marcy':{'Adirondak Loj trailhead':['0','2'],'Marcy Dam':['66','67','63'],'Mount Marcy summit':['46','50','49','47']},
 'barr':{'Barr Trail trailhead':['33'],'Barr Camp':['42'],'A-Frame shelter':['44','55'],'Pikes Peak summit':['57','47','50']}})

if WH=='picacho':
    p=Park('picacho',32.64270,-111.40256)
    TH=(0,0); S=p.xy([-111.4005818,32.6351852]); OV=p.xy([-111.3990629,32.6391542]); JN=p.xy([-111.403614,32.6350712]); SV=p.xy([-111.429186,32.647445])
    R={'A':route_xy(p,p.xy([-111.402938,32.644817]),OV,p.xy([-111.402938,32.644817])),'B':route_xy(p,TH,S,TH),'C':route_xy(p,SV,S,SV)}
    for q in R: Park.smooth_E(R[q],9); p.describe(R[q],q)
    print(bounds(R,600))
    if DRY: sys.exit(0)

_mk.WILD_LIB.setdefault('wren','wren:{name:"Cactus wren",color:"#8A6A4A",sum:"%s"}'); _mk.WILD_DEFAULT.setdefault('wren',('Cactus wren',''))
_mk.WILD_LIB.setdefault('chuckwalla','chuckwalla:{name:"Common chuckwalla",color:"#5A4A3E",sum:"%s"}'); _mk.WILD_DEFAULT.setdefault('chuckwalla',('Common chuckwalla',''))
_mk.WILD_LIB.setdefault('rockwren','rockwren:{name:"Rock wren",color:"#9A8B78",sum:"%s"}'); _mk.WILD_DEFAULT.setdefault('rockwren',('Rock wren',''))
SPK.update({'picacho':{'Hunter Trail trailhead':['22','15'],'The cables':['29','30','31'],'Picacho Peak summit':['24','25'],'Calloway Trail overlook':['34','16'],'Sunset Vista trailhead':['37','46'],'Saguaro foothills':['44','40'],'Hunter Trail junction':['28','26']}})
import random as _rnd
if WH=='picacho':
    G=bounds(R,600)
    TRP=[q for k in R for q in R[k]['pts']]
    rng=_rnd.Random(11); sag=[]; tries=0
    while len(sag)<120 and tries<20000:
        tries+=1; x,n=rng.uniform(G[0]+150,G[1]-150),rng.uniform(G[2]+150,G[3]-150); e=p.elev(x,n)
        if e>2700: continue
        g=math.hypot(p.elev(x+40,n)-p.elev(x-40,n),p.elev(x,n+40)-p.elev(x,n-40))/80
        if g>0.8: continue
        if min(math.dist((x,n),q[:2]) for q in TRP[::3])<90: continue
        if any(math.dist((x,n),q[:2])<170 for q in sag): continue
        sag.append([round(x),round(n),round(2.0+rng.random()*1.3,2),rng.randint(0,3)])
    print('saguaros',len(sag))
    CL="""
  // saguaros on the lower slopes and bajada
  function saguaro(x,n,h,i){const q=G(x,n),c="#5E7F4A",g=new THREE.Group();g.position.copy(q);g.rotation.y=i*1.7;world.add(g);
    part(g,cyl,c,0,h/2,0,0.17,h,0.17,1.06);part(g,new THREE.SphereGeometry(0.17,8,6),c,0,h,0,1,1,1,1.06);
    const arms=[[1,0.45],[-1,0.6]].slice(0,i%%3);
    arms.forEach(([sd,f])=>{part(g,cyl,c,0.3*sd,h*f,0,0.12,0.12,0.12,1.06);const a=part(g,cyl,c,0.3*sd,h*f,0,0.3,0.12,0.12,1.06);rot(a,0,0,Math.PI/2);part(g,cyl,c,0.45*sd,h*f+0.45,0,0.12,0.9,0.12,1.06);part(g,new THREE.SphereGeometry(0.12,8,6),c,0.45*sd,h*f+0.9,0,1,1,1,1.06);});}
  %s.forEach(([x,n,h,i])=>saguaro(x,n,h,i));
"""%json.dumps(sag)
    CB=atE(R['B'],2900) if max(R['B']['E'])>2900 else jn(p,R['B'],JN)
    HS=jn(p,R['C'],JN); SVm=R['C']['pts'][int(len(R['C']['pts'])*0.18)]
    run('picacho','picacho-peak','Picacho Peak','Picacho Peak, a lone volcanic peak above the Sonoran Desert between Phoenix and Tucson, Arizona',p,R,
     {'A1':(round(R['A']['pts'][0][0]),round(R['A']['pts'][0][1]),'A'),'A2':(round(OV[0]),round(OV[1]),'A'),
      'B1':(TH[0],TH[1],'B'),'B2':(CB[0],CB[1],'B'),'B3':(round(S[0]),round(S[1]),'B'),
      'C1':(round(SV[0]),round(SV[1]),'C'),'C2':(round(SVm[0]),round(SVm[1]),'C'),'C3':(HS[0],HS[1],'C'),'C4':(round(S[0]),round(S[1]),'C')},
     [('A1','A','Calloway Trail trailhead','The Calloway Trail starts from the same parking area on Barrett Loop as the Hunter Trail, on the north side of the peak.'),
      ('A2','A','Calloway Trail overlook','The short trail ends at an overlook east of the peak. Arizona State Parks lists the Calloway Trail as 0.5 mile one way, a good walk if you want desert views without the cables.'),
      ('B1','B','Hunter Trail trailhead','The Hunter Trail begins at Barrett Loop on the north side of the mountain. Leashed dogs are allowed only as far as the saddle.'),
      ('B2','B','The cables','High on the mountain the trail turns steep and twisting, with steel cables anchored in the bare rock to hold on to. Arizona State Parks strongly recommends gloves.'),
      ('B3','B','Picacho Peak summit','The top of Picacho Peak is 3,374 feet above sea level. You can see far across the desert and farm fields in every direction, with Interstate 10 far below.'),
      ('C1','C','Sunset Vista trailhead','The Sunset Vista Trail starts at the westernmost parking area of the park and goes around the south side of the mountain.'),
      ('C2','C','Saguaro foothills','The first 2 miles are rated moderate: an open walk through saguaros, cholla and palo verde, with wide views to the south and west.'),
      ('C3','C','Hunter Trail junction','After the easy part, the trail gets steep and difficult and joins the Hunter Trail for the last climb. Leashed dogs are allowed only as far as the cables.'),
      ('C4','C','Picacho Peak summit','At 3,374 feet, the summit is the same one the Hunter Trail reaches. Arizona State Parks lists 3.1 miles from the Sunset Vista trailhead to the peak.')],
     [dict(id='A',name='Calloway Trail to the overlook',short='Calloway Trail',official=round(R['A']['mi'],1),unit='round trip',route='Out and back',time='30–45 min',level='Moderate',every=40,desc='A short climb from the Barrett Loop parking area to an overlook on the east side of the peak. Arizona State Parks lists 0.5 mile one way; AllTrails lists 0.8 mi round trip. Back the same way.'),
      dict(id='B',name='Hunter Trail to Picacho Peak',short='Hunter Trail',official=round(R['B']['mi'],1),unit='round trip',route='Out and back',time='3–5 hr',level='Difficult',every=60,desc='The most popular way to the top: a steep, twisting climb up the north side to a saddle, then steel cables over bare rock to the summit. Arizona State Parks rates it difficult and strongly recommends gloves; AllTrails lists 2.9 mi round trip with about 1,700 feet of climbing. Back the same way.'),
      dict(id='C',name='Sunset Vista Trail to Picacho Peak',short='Sunset Vista',official=round(R['C']['mi'],1),unit='round trip',route='Out and back',time='4–6 hr',level='Difficult',every=80,desc='The long way around the south side: 2 moderate miles through the saguaros, then steep and difficult to the junction with the Hunter Trail and up the cables to the top. Arizona State Parks lists 3.1 miles one way; AllTrails lists 5.8 mi round trip. Back the same way.')],
     G,70,1.0,3000,'desert',[],CL,[],
     along(R,'B',150,30)+along(R,'C',150,30)+along(R,'A',120,30),
     [sp('poppy','California poppy','Eschscholzia californica','#F5A623','cup',[2,3,4],'In a wet spring the slopes around Picacho Peak turn orange with these poppies. People record it here more than almost any other flower.',450),
      sp('lupine','Coulter’s lupine','Lupinus sparsiflorus','#5B5FC7','spike',[2,3,4],'Blue-purple flower spikes that grow with the poppies on the lower slopes in spring.',450),
      sp('brittlebush','Brittlebush','Encelia farinosa','#F2C230','dome',[2,3,4],'A round silver-leaved shrub that covers the rocky slopes with yellow daisies in early spring.',400),
      sp('globemallow','Apricot globemallow','Sphaeralcea ambigua','#F08A3C','cup',[2,3,4,5],'Small apricot-orange cups on a gray-green desert shrub.',450),
      sp('ocotillo','Ocotillo','Fouquieria splendens','#E0472B','spike',[3,4,5],'Tall spiny whips that leaf out after rain and carry red flower tips in spring. Hummingbirds visit them.',500)],
     [('squirrel','B',0.12,1,90,'at'),('squirrel','C',0.2,-1,110,'at'),('squirrel','A',0.5,1,80,'at'),('snake','C',0.3,1,120,'path'),('bobcat','C',0.12,-1,320,'path')],
     ['squirrel','snake','bobcat','wren','rockwren','chuckwalla'],
     dict(squirrel=('Harris’s antelope squirrel','The mammal people record most here: a small gray ground squirrel that holds its short white tail over its back.'),snake=('Western diamond-backed rattlesnake','Rattlesnakes live here. Watch where you put your hands on the rocks, and give any snake plenty of room.'),bobcat=('Bobcat','Shy and mostly out at dawn and dusk. Hikers here have photographed them in the park.'),wren=('Cactus wren','Arizona’s state bird. It builds football-shaped nests in cholla and calls with a rough, rattling song.'),rockwren=('Rock wren','The bird people record most at Picacho: small and gray-brown, bobbing on the boulders.'),chuckwalla=('Common chuckwalla','A big, flat lizard that basks on the dark rocks. When scared it squeezes into a crack and puffs up.')),
     dict(h2='A lone peak in the desert',p='Picacho Peak rises about 1,500 feet above the desert floor beside Interstate 10. Two trails reach the summit, both finishing with steel cables over bare rock, and the short Calloway Trail leads to an overlook. Click anything on the trail for a quick note.',numbers='Lettered stops belong to each trail: B3 and C4 are the summit.',wild_h='Wildlife at Picacho Peak',note='The summit trails are steep, with cables and drop-offs, and are hard in the heat. Start early, carry plenty of water and gloves, and turn back if you are not comfortable on the cables. Stay on the trail and give rattlesnakes room. Arizona State Parks charges an entry fee.'+NOTE),
     {'A':[('Picacho Peak trails · Arizona State Parks','https://azstateparks.com/picacho/things-to-do/trails'),('Calloway Trail to Overlook · AllTrails',AT+'arizona/calloway-trail-to-overlook')],'B':[('Picacho Peak trails · Arizona State Parks','https://azstateparks.com/picacho/things-to-do/trails'),('Picacho Peak via Hunter Trail · AllTrails',AT+'arizona/picacho-peak-hunter-trail')],'C':[('Picacho Peak trails · Arizona State Parks','https://azstateparks.com/picacho/things-to-do/trails'),('Sunset Vista Trail · AllTrails',AT+'arizona/sunset-vista-trail')]},
     {'all':0.0,'A':0.0,'B':0.0,'C':0.0},
     'Picacho Peak State Park, Arizona: the Hunter Trail and Sunset Vista Trail with their cables to the summit and the short Calloway Trail, as an interactive 3D map with stops, wildlife and wildflowers.',
     pal={"ground": "#EFE3C8", "groundN": "#E4D6B8", "rock": "#D9B48E", "rockDeep": "#C79E78", "ridge": "#F2E6CF", "oak": "#6F8A55", "shrub": "#A9A878"})
    ground('picacho-peak')

if WH=='whitesands':
    import fauna as _fa
    _fa.TREE_RULES['dunes']='if(mk<0.25){type=null;}\n    else if(g>0.6)type=null;\n    else{type="shrub";p=0.01+cl*.01;}'
    _mk.WILD_LIB.setdefault('lizard','lizard:{name:"Bleached earless lizard",color:"#E8E2D0",sum:"%s"}'); _mk.WILD_DEFAULT.setdefault('lizard',('Bleached earless lizard',''))
    _mk.WILD_LIB.setdefault('lark','lark:{name:"Horned lark",color:"#B59A6A",sum:"%s"}'); _mk.WILD_DEFAULT.setdefault('lark',('Horned lark',''))
    _mk.WILD_LIB.setdefault('roadrunner','roadrunner:{name:"Greater roadrunner",color:"#7A6A55",sum:"%s"}'); _mk.WILD_DEFAULT.setdefault('roadrunner',('Greater roadrunner',''))
    SPK.update({'whitesands':{'Backcountry Camping Trail trailhead':['8','12'],'Dunes toward the San Andres Mountains':['4','20'],'Alkali Flat Trail trailhead':['2','14'],'Heart of the dunes':['5','19','45'],'Edge of the Alkali Flat':['0','1']}})
    p=Park('whitesands',32.8204,-106.2728)
    TH=(0,0); BCS=p.xy([-106.264337, 32.81006]); VP=p.xy([-106.304145,32.833291])
    R={'A':route_xy(p,BCS,p.xy([-106.266655, 32.806692]),p.xy([-106.271116, 32.804733]),p.xy([-106.271055, 32.80927]),BCS),'B':route_xy(p,TH,p.xy([-106.288848, 32.823111]),VP,p.xy([-106.289141, 32.82834]),p.xy([-106.274336, 32.821273]),TH)}
    for q_ in R: Park.smooth_E(R[q_],9); p.describe(R[q_],q_)
    print(bounds(R,500))
    if DRY: sys.exit(0)
    G=bounds(R,500)
    BM=R['B']['pts'][int(len(R['B']['pts'])*0.27)]; AM=R['A']['pts'][int(len(R['A']['pts'])*0.5)]
    _TRP=[q for k in R for q in R[k]['pts']][::2]; _r=_rnd.Random(5); _dn=[]; _t=0
    while len(_dn)<260 and _t<40000:
        _t+=1; x,n=_r.uniform(G[0]+200,G[1]-200),_r.uniform(G[2]+200,G[3]-200)
        if min(math.dist((x,n),q[:2]) for q in _TRP)<110: continue
        if any(math.dist((x,n),d[:2])<260 for d in _dn): continue
        _dn.append([round(x),round(n),_r.randint(160,420),_r.randint(25,60)])
    print('dunes',len(_dn))
    DUNES="""
  // gypsum dunes: crescent ridges up to about 60 ft tall, crests running NW-SE across the prevailing southwest wind
  {const sg=new THREE.SphereGeometry(1,14,8);const cs=["#FDFCF8","#F7F4EC","#FBF9F3"];%s.forEach(([x,n,L,h],i)=>{const q=G(x,n);
    const m=part(world,sg,cs[i%%3],q.x,q.y-h*S*0.5,q.z,L*S,h*S*2.6,L*S*0.32,0);rot(m,0,-0.7+(i%%5-2)*0.08,0);
    const w=part(world,sg,cs[(i+1)%%3],q.x+L*S*0.55*Math.cos(0.7),q.y-h*S*0.6,q.z+L*S*0.55*Math.sin(0.7),L*S*0.45,h*S*1.8,L*S*0.22,0);rot(w,0,-0.2,0);});}
"""%json.dumps(_dn)
    run('whitesands','white-sands-alkali-flat','White Sands: Alkali Flat Trail','White Sands National Park, the world’s largest gypsum dunefield, in the Tularosa Basin of New Mexico',p,R,
     {'A1':(round(BCS[0]),round(BCS[1]),'A'),'A2':(round(AM[0]),round(AM[1]),'A'),'B1':(TH[0],TH[1],'B'),'B2':(round(BM[0]),round(BM[1]),'B'),'B3':(round(VP[0]),round(VP[1]),'B')},
     [('A1','A','Backcountry Camping Trail trailhead','The trail starts at the fork near the end of Dunes Drive. Backpackers use it to reach their campsites in the dunes, and day hikers can walk the whole loop.'),
      ('A2','A','Dunes toward the San Andres Mountains','Out in the dunes, the San Andres Mountains stand to the west. Follow the trail markers from post to post; the wind can cover footprints quickly.'),
      ('B1','B','Alkali Flat Trail trailhead','The trailhead is about 7 miles from the visitor center, at the end of Dunes Drive. There is no shade, no water and no toilet on the trail, so bring plenty of water.'),
      ('B2','B','Heart of the dunes','The trail goes up and over bare dunes about 60 feet tall, with little or no plant life. Follow the red trail markers with a diamond symbol. If you cannot see the next marker, turn around.'),
      ('B3','B','Edge of the Alkali Flat','The Alkali Flat is the dry lakebed of Lake Otero, which filled the bottom of the Tularosa Basin during the last ice age and covered about 1,600 square miles. Its gypsum is the source of the white sand.')],
     [dict(id='A',name='Backcountry Camping Loop Trail',short='Backcountry loop',official=round(R['A']['mi'],1),unit='loop',route='Loop',time='1.5–2 hr',level='Moderate',every=40,desc='A loop into the heart of the dunes from the fork near the end of Dunes Drive, used by backpackers headed to their campsites and by day hikers. The park lists it as a moderate 2-mile loop; AllTrails lists 1.7 mi with about 50 feet of climbing. Leashed pets are allowed.'),
      dict(id='B',name='Alkali Flat Trail',short='Alkali Flat',official=round(R['B']['mi'],1),unit='round trip',route='Round trip',time='3 hr',level='Strenuous',every=50,desc='The park’s most strenuous trail: about 2.5 miles over steep bare dunes to the edge of the Alkali Flat, the dry bed of ice-age Lake Otero, and back, following red diamond markers. The park lists 5 miles round trip; AllTrails lists 4.3 mi with about 180 feet of climbing over the dunes. Not flat at all.')],
     G,40,2.5,99999,'dunes',[],DUNES,[],
     along(R,'A',150,30)+along(R,'B',150,30),
     [sp('verbena','Purple sand verbena','Abronia angustifolia','#E9A3C9','dome',[4,5,6,7,8,9],'The flower people record most in these dunes: round pink-purple clusters on sprawling stems over the sand.',350),
      sp('yucca','Soaptree yucca','Yucca elata','#F6F2DC','spike',[5,6],'It keeps its leaves above the sand by growing a taller stem as the dunes pile up around it, then sends up a tall stalk of white flowers.',450),
      sp('primrose','Pale evening primrose','Oenothera pallida','#FBF7EE','cup',[4,5,6],'White flowers that open in the evening and fade pink by morning.',400),
      sp('centaury','Gypsum centaury','Zeltnera maryanniana','#E58AB7','star',[5,6,7],'A small pink star-shaped flower that grows on gypsum soils like these.',400),
      sp('blazingstar','Upright blazingstar','Mentzelia procera','#F3D33A','star',[5,6,7,8],'Shiny yellow star flowers on a pale, sticky plant of the gypsum dunes.',400)],
     [('snake','B',0.5,1,140,'path'),('snake','A',0.4,-1,120,'path')],
     ['lizard','snake','lark','raven','roadrunner'],
     dict(lizard=('Bleached earless lizard','The animal people record most here by far: a pale, almost white lizard that blends into the gypsum sand. Lizards in these dunes are lighter than their relatives outside the white sands.'),snake=('Coachwhip','A long, fast snake that hunts by day. It is harmless if you leave it alone.'),lark=('Horned lark','The bird people record most here: a ground bird with tiny black feather “horns” that walks over the open sand.'),raven=('Common raven','Big black birds that ride the wind over the dunes and check the picnic areas.'),roadrunner=('Greater roadrunner','It runs more than it flies, hunting lizards and insects at the edge of the dunes.')),
     dict(h2='The world’s largest gypsum dunefield',p='White Sands National Park protects a sea of white gypsum dunes in the Tularosa Basin. The Alkali Flat Trail goes up and over the tallest bare dunes to the edge of a dry ice-age lakebed, and the Backcountry Camping Loop is a shorter walk into the heart of the sands. Click anything on the trail for a quick note.',numbers='Lettered stops belong to each trail: B3 is the edge of the Alkali Flat.',wild_h='Wildlife in the white sands',note='There is no shade and no water on these trails, and the glare is strong. Bring plenty of water and sun protection, follow the trail markers, and turn back if you cannot see the next one. The park advises not starting the Alkali Flat Trail when it is 85°F or hotter. Dunes Drive can close during missile tests at the nearby range.'+NOTE),
     {'A':[('Backcountry Camping Loop Trail · NPS','https://www.nps.gov/places/backcountry-camping-loop-trail.htm'),('White Sands Backcountry Trail · AllTrails',AT+'new-mexico/white-sands-backcountry-trail')],'B':[('Alkali Flat Trail · NPS','https://www.nps.gov/whsa/planyourvisit/alkali-flat-trail.htm'),('Alkali Flat Trail · AllTrails',AT+'new-mexico/alkali-flat-trail')]},
     {'all':0.0,'A':0.0,'B':0.0},
     'White Sands National Park, New Mexico: the Alkali Flat Trail over the tallest gypsum dunes to the dry bed of Lake Otero, and the Backcountry Camping Loop, as an interactive 3D map with stops, wildlife and wildflowers.',
     pal={"ground": "#F6F3EC", "groundN": "#EEEAE0", "rock": "#EDE7DA", "rockDeep": "#E2DACA", "ridge": "#FBFAF6", "riparian": "#F1EEE6", "oak": "#8E9A68", "shrub": "#B5B88A"})
    _f='/home/user/claude/site/out/white-sands-alkali-flat/index.html'; _h=open(_f).read(); _a='\nconst ANIMALS='
    _h=_h.replace('/* ================= animals =================','TRAILS.forEach(T=>{const g={A:50,B:180}[T.id];if(g)T.gain=g;});\n/* ================= animals =================',1); open(_f,'w').write(_h)
    ground('white-sands-alkali-flat')
