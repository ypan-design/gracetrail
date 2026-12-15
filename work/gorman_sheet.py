exec(open('/home/user/claude/parks/gtb_kit.py').read())
p = Park('gorman', 31.0548, -98.4997)
TH = (-475, 1290)
OUT = [TH, (4938, 933), (5409, 1427)]
R = {'A': route_xy(p, *(OUT + OUT[-2::-1]))}
SP_ = [TH, (4938, 933), (5409, 1427), (4938, 933), (5125, 870), (5410, 1055), (5544, 788), (4285, -1024), (5544, 788), (5410, 1055), (5125, 870), (4938, 933), TH]
R['B'] = route_xy(p, *SP_)
for k in R: Park.smooth_E(R[k], 7); p.describe(R[k], k)
ST = snap_stops(p, R, {'S1': (TH[0], TH[1], 'AB'), 'S2': (4938, 933, 'AB'), 'S3': (5200, 1180, 'AB'), 'S4': (5409, 1427, 'AB'), 'B1': (5544, 788, 'B'), 'B2': (4285, -1024, 'B')})
stops = mkst(ST, [
 ('S1', 'AB', 'Gorman Falls Trailhead', 'The trail leaves the park road in open Hill Country scrub of juniper, oak and cactus. There is very little shade, so bring more water than you think you will need.'),
 ('S2', 'AB', 'Trail junction above the canyon', 'The Tinaja Trail and the way to Gorman Spring leave from around here. Keep left for the falls.'),
 ('S3', 'AB', 'Steep rocky descent', 'The last stretch drops off the edge over worn, slippery rock. Take it slowly and wear shoes with good grip.'),
 ('S4', 'AB', 'Gorman Falls', 'A spring-fed waterfall about 70 feet tall, spilling over a wall covered in moss and ferns down by the Colorado River. Stay on the viewing area so the plants on the wall can keep growing.'),
 ('B1', 'B', 'Gorman Spring Trail', 'The half-mile Gorman Spring Trail heads up the shady canyon beside Gorman Creek, with a few creek crossings.'),
 ('B2', 'B', 'Gorman Spring', 'The spring that feeds Gorman Creek and the falls. Turn around here.')])
stops, order = renumber(p, R, stops); print(order)
trails = [
 dict(id='A', name='Gorman Falls Trail', short='Gorman Falls', official=3.0, unit='round trip', route='Out and back', time='1.5–2 hr', level='Difficult', color='--tA',
  desc='The most popular hike in the park: across dry, rocky ground with little shade, then down a steep, slippery slope to a green wall of falling water.', anchors=p.anchors(R['A'], 100)),
 dict(id='B', name='Gorman Falls and Gorman Spring', short='Falls and spring', official=4.2, unit='round trip', route='Out and back', time='2–2.5 hr', level='Difficult', color='--tB',
  desc='Adds the half-mile Gorman Spring Trail, a shadier walk up the canyon with creek crossings, to the source of the water. Both the falls and the spring slow down in dry years.', anchors=p.anchors(R['B'], 100))]
finish_trails(p, R, trails, stops)
GRID = (-1700, 7400, -2100, 2900)
b64, NX, NN = p.dem_b64(*GRID, STEP=38); print('grid', NX, NN, p.grid.min(), p.grid.max())
creeks = [dict(id='gc', **p.creek(['1368094227'], GRID, minor=False, every=60)), dict(id='co', **p.creek(['151556849'], GRID, minor=False, every=120))]
print('elev', [(q, round(p.elev(*q))) for q in [(5400, 1200), (5480, 1260), (5561, 1289), (5620, 1330), (5682, 1462), (5800, 1500), (5540, 1420), (5409, 1427)]])
CL = KITJS + r"""
  // Gorman Falls (photos): not a river over a lip but many thin threads of water over a bulging travertine wall, hung with moss and ferns
  {const A=[5480,1235],B=[5620,1400],L=Math.hypot(B[0]-A[0],B[1]-A[1]),ux=(B[0]-A[0])/L,un=(B[1]-A[1])/L,px=un,pn=-ux,th=Math.atan2(pn,px);
   const b=G(B[0]-ux*40,B[1]-un*40),t=G(A[0],A[1]);const H=Math.max(3.4,t.y-b.y+1.6),W=230*S*1.6,y0=b.y-0.3;const cx=b.x,cz=b.z,dx=Math.cos(th),dz=-Math.sin(th),fx=ux,fz=-un;
   const r=rng(11);const N=15;
   for(let i=0;i<N;i++){const u=(i/(N-1)-.5)*W,bulge=0.5+0.45*Math.sin(i*1.9)+0.3*Math.cos(i*0.8),h=H*(0.82+0.18*Math.cos((i/(N-1)-.5)*3.0));
     const X=cx+dx*u,Z=cz+dz*u;const c=part(world,new THREE.CylinderGeometry(0.85,1.15,1,7),["#A08D6C","#8E7C5E","#B29D7A"][i%3],X-fx*0.6+fx*bulge*0.25,y0+h/2,Z-fz*0.6+fz*bulge*0.25,W/N*0.95,h,0.9,1.02);
     const m=part(world,ico,i%2?"#5F8F3E":"#4F7D36",X-fx*0.35,y0+h+0.05,Z-fz*0.35,W/N*0.95,0.35,0.8,0);
     for(let k=0;k<9;k++){const yy=y0+0.4+r()*(h-0.7);part(world,ico,["#6FA045","#5F8F3E","#7FB052"][k%3],X+fx*(0.28+bulge*0.25)+dx*(r()-.5)*0.4,yy,Z+fz*(0.28+bulge*0.25)+dz*(r()-.5)*0.4,0.22+r()*0.2,0.14+r()*0.22,0.2,0);}
     if(i>0&&i<N-1&&i%5!==4){for(let j=0;j<3;j++){const w=0.05+r()*0.09,hh=h*(0.55+r()*0.42),uu=(j-1)*W/N*0.33+(r()-.5)*0.08;const f=new THREE.Mesh(new THREE.PlaneGeometry(w,hh),FOAM);f.position.set(X+fx*(0.6+bulge*0.3)+dx*uu,y0+hh/2,Z+fz*(0.6+bulge*0.3)+dz*uu);f.rotation.y=th;world.add(f);}}}
   const pd=new THREE.Vector3(cx+fx*1.5,y0+0.35,cz+fz*1.5);part(world,new THREE.CylinderGeometry(1,1,0.08,24),"#BFE7EC",pd.x,Math.max(pd.y,y0+0.35),pd.z,W*0.42,1,0.8,1.03,false).rotation.y=th;mistAt(pd,5,0.16);}
"""
LM = falls_landmarks(CL)
EXTRA = dict([
 sp('lacecactus', 'Lace hedgehog cactus', 'Echinocereus reichenbachii', '#E0579E', 'pad', [4, 5], 'A small barrel of lacy spines with big pink flowers in spring. The plant people record most often here.', 900),
 sp('claretcup', 'Scarlet hedgehog cactus', 'Echinocereus coccineus', '#D93A2B', 'pad', [3, 4, 5], 'Clumps of spiny stems topped with bright red cup flowers that hummingbirds visit.', 900),
 sp('agarita', 'Agarita', 'Berberis trifoliolata', '#F2C230', 'berry', [2, 3], 'A prickly, holly-like shrub with fragrant yellow flowers at the end of winter and red berries in spring.', 900, [5, 6]),
 sp('tmlaurel', 'Texas mountain laurel', 'Dermatophyllum secundiflorum', '#8A5CC0', 'spike', [2, 3], 'Hanging purple flowers that smell like grape soda. The seeds are poisonous, so leave them alone.', 900),
 sp('cliffbrake', 'Ovate-leaf cliffbrake', 'Pellaea ovata', '#6A9A4A', 'fern', [], 'A wiry fern with small oval leaflets that grows from cracks in the limestone.', 900)])
an = animals(p, R, [('armadillo', 'A', 0.2, 1, 200, 'at'), ('deer', 'A', 0.12, -1, 420, 'path'), ('snake', 'A', 0.28, 1, 120, 'at'), ('armadillo', 'B', 0.62, 1, 140, 'at')])
cfg = dict(title='Gorman Falls', aria='Gorman Falls in Colorado Bend State Park, Texas', h1='Gorman Falls', canyons=[c for c in creeks if c.get('pts')], trails=trails, stops=stops, order=order,
 species=list(EXTRA), species_extra=EXTRA, flora={'A': list(EXTRA), 'B': list(EXTRA)},
 wild=['armadillo', 'deer', 'snake', 'cardinal', 'vulture', 'hawk'],
 wild_sum={'armadillo': ('Armadillo', 'An armored, piglet-sized digger that snuffles through the brush for insects. It is the animal people record most often here.'),
  'deer': ('White-tailed deer', 'Small Hill Country deer that browse the scrub, mostly at dawn and dusk.'),
  'snake': ('Western diamond-backed rattlesnake', 'Lives in the rocks and brush. Watch where you step and put your hands, and give it space.'),
  'cardinal': ('Northern cardinal', 'A bright red bird with a pointed crest that sings from the junipers.'),
  'vulture': ('Black vulture', 'A large black bird with a short tail that soars over the river canyon in groups.'),
  'hawk': 'The rusty-tailed hawk that circles over the canyon on rising warm air.'},
 grid=GRID, step=38, dem_b64=b64, tile=(-1650, 7350, -2050, 2850), ve=2.0, ridge_ft=1400, landmarks=LM, animals_js=an,
 overview=dict(h2='A green wall of water in dry country', p='Gorman Falls is in Colorado Bend State Park, west of Lampasas in the Texas Hill Country. The trail crosses dry, rocky scrub, then drops to a spring-fed waterfall about 70 feet tall, where moss and ferns cover the whole wall above the Colorado River. Click anything on the trail for a quick note.',
  numbers='Plain numbers mark spots both hikes pass: 4 is Gorman Falls. Lettered stops belong to one trail. Mileage is counted along the route.', wild_h='Wildlife in the Hill Country',
  note='Colorado Bend State Park, Texas Parks and Wildlife. Open daily 6 am to 10 pm; $5 per adult, free for children 12 and under. The park often fills up, so reserve a day pass first, and check for closures after heavy rain because the entrance road can flood. Terrain from USGS elevation data, stylized; not for navigation.'),
 links={'A': [('Colorado Bend trails · Texas Parks and Wildlife', 'https://tpwd.texas.gov/state-parks/colorado-bend/trails-info'), ('Gorman Falls Trail · AllTrails', 'https://www.alltrails.com/trail/us/texas/gorman-falls-trail')],
        'B': [('Colorado Bend trails · Texas Parks and Wildlife', 'https://tpwd.texas.gov/state-parks/colorado-bend/trails-info'), ('Gorman Falls and Gorman Springs · AllTrails', 'https://www.alltrails.com/trail/us/texas/gorman-falls-and-gorman-springs')]},
 viewaz={'all': 2.5, 'A': 2.5, 'B': 2.5}, stop_photos=stop_ph('gorman', stops))
_sp = json.load(open('gtb_sph_1215.json'))['gorman']; cfg['animal_photos'] = _sp['animal']; cfg['flower_photos'] = _sp['flower']
out = finalize('gorman-falls', cfg, (), [(5545, 1310, 280), (5700, 1500, 300), (5850, 1650, 300), (6000, 1800, 280), (6150, 2050, 300), (5450, 1750, 260), (5650, 1950, 300), (5900, 2250, 300)], 'Gorman Falls', 'Gorman Falls in Colorado Bend State Park, Texas: the trail to the falls and the spring as an interactive 3D map with stops, wildlife and wildflowers.')
stats('gorman', R); print('OK', out)
