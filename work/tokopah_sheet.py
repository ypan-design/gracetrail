exec(open('/home/user/claude/parks/gtb_kit.py').read())
p = Park('tokopah', 36.6047, -118.7244)
FP = [round(v) for v in p.xy((-118.6940904, 36.6110061))]; WT = [round(v) for v in p.xy((-118.6988069, 36.6075463))]; print('falls', FP, round(p.elev(*FP)), 'watchtower', WT, round(p.elev(*WT)))
tw = [p.xy(q) for q in p.WID['127727998']['p']]
cand = [(w['id'], w['n'], w['k'], [round(v) for v in p.xy(w['p'][0])], [round(v) for v in p.xy(w['p'][-1])]) for w in p.W if w['k'] in ('path', 'footway', 'steps') and (math.dist(p.xy(w['p'][0]), tw[-1]) < 600 or math.dist(p.xy(w['p'][-1]), tw[-1]) < 600)]; print('near end', cand)
TH = (-114, 478); END = (round(tw[-1][0]), round(tw[-1][1]))
for c in cand:
    for e in (c[3], c[4]):
        if e[0] > END[0] + 30 and 'Tokopah' in (c[1] or 'Tokopah'): END = tuple(e)
print('END', END)
O = [TH, (468, 130), (3000, 900), END]
R = {'A': route_xy(p, TH, (468, 130), END, (468, 130), TH)}
Park.smooth_E(R['A'], 7); p.describe(R['A'], 'A')
P_ = R['A']['pts']; half = len(P_) // 2
def at(f): q = P_[int(half * f)]; return (q[0], q[1], 'A')
ST = snap_stops(p, R, {'A1': (TH[0], TH[1], 'A'), 'A2': (468, 130, 'A'), 'A3': at(0.55), 'A4': at(0.72), 'A5': (END[0], END[1], 'A')})
stops = mkst(ST, [
 ('A1', 'A', 'Lodgepole Campground parking', 'Park at Lodgepole and walk through the campground to the trailhead. There are no giant sequoias on this walk; it is all pine, granite and river.'),
 ('A2', 'A', 'Tokopah Falls Trailhead', 'The trail starts just past the Marble Fork bridge and follows the river upstream. Keep back from the water in spring and early summer, when it is fast and very cold.'),
 ('A3', 'A', 'Along the Marble Fork', 'Pines and firs, small meadows and creek crossings, with the river running beside you. Watch for marmots on the rocks.'),
 ('A4', 'A', 'Tokopah Valley', 'The trees open up and the granite walls rise on both sides. A glacier shaped this valley, the same way one shaped Yosemite Valley. The tall gray spire on the south side is the Watchtower.'),
 ('A5', 'A', 'Tokopah Falls', 'The Marble Fork comes down the granite in a long chain of falls, 1,200 feet in all. It is loudest in spring and early summer when the snow melts, and only a trickle by fall.')])
stops, order = renumber(p, R, stops); print(order)
mi = round(R['A']['mi'], 1); print('mi', mi)
trails = [dict(id='A', name='Tokopah Falls Trail', short='Tokopah Falls', official=4.1, unit='round trip', route='Out and back', time='2–2.5 hr', level='Moderate', color='--tA',
  desc='Up a glacier-carved valley beside the Marble Fork of the Kaweah River, mostly gentle and shaded, with a rocky last stretch to the foot of a 1,200-foot waterfall. Back the same way. The distance is from the campground parking; the National Park Service lists 3.4 mi for the trail itself.', anchors=p.anchors(R['A'], 110))]
finish_trails(p, R, trails, stops)
GRID = (-1900, 12000, -3400, 6500)
b64, NX, NN = p.dem_b64(*GRID, STEP=60); print('grid', NX, NN, p.grid.min(), p.grid.max())
mf = p.creek(['79604284', '79603572', '79593176', '79592664', '79590780'], GRID, minor=False, every=90); creeks = [dict(id='mf', **dict(mf, pts=[q for q in mf['pts'] if q[0] < 8900]))]
rv = [q for q in mf['pts'] if 8700 < q[0] < 10400]; print('river', rv)
CL = KITJS + """
  // Tokopah Falls (photos): a thin white chain of falls sliding down pale granite slabs for 1,200 feet
  {const P=%s;for(let i=0;i<P.length-1;i++){const a=P[i],b=P[i+1];if(a[2]-b[2]<25)continue;stairFall([a[0],a[1]],[b[0],b[1]],{w:420,ns:2,e0:a[2]+14,e1:b[2],rim:1.5,rock:["#C9C5BB","#BDB8AD","#D4D0C7"],f:t=>0.8+0.35*Math.sin(i*2.1+t*3)});}}
  // The Watchtower (photos): a sheer gray granite tower standing out from the south wall
  {const q=G(%d,%d);let h=6.2;[[0,0,1.0,1],[-0.75,0.25,0.75,0.72],[0.7,0.2,0.7,0.62],[0.1,0.75,0.8,0.5]].forEach(([dx,dz,r,k],i)=>{const t=part(world,new THREE.CylinderGeometry(0.42,1,1,5),["#BEBAB0","#A9A59B","#CBC7BD","#B4B0A6"][i],q.x+dx,q.y-0.6+h*k/2,q.z-dz,r,h*k+0.8,r*0.85,1.02);rot(t,0,i*0.7,0);});}
""" % (json.dumps(rv), *WT)
LM = falls_landmarks(CL)
EXTRA = dict([
 sp('snowplant', 'Snow plant', 'Sarcodes sanguinea', '#D92B2B', 'spike', [5, 6, 7], 'A bright red plant with no green at all that pushes up through the pine needles just after the snow melts. The plant people record most often here. Please don’t pick it.'),
 sp('mpride', 'Mountain pride', 'Penstemon newberryi', '#D8417E', 'tube', [6, 7, 8], 'Mats of hot-pink tube flowers spilling out of cracks in the granite.', 700),
 sp('wcolumbine', 'Western columbine', 'Aquilegia formosa', '#E0552F', 'tube', [6, 7, 8], 'Nodding red and yellow flowers in wet spots by the river.', 350),
 sp('mbluebells', 'Mountain bluebells', 'Mertensia ciliata', '#7C93E0', 'tube', [6, 7, 8], 'Clusters of hanging blue bells on leafy stems along the creek crossings.', 350),
 sp('klily', 'Kelley’s lily', 'Lilium kelleyanum', '#F0912E', 'cup', [7, 8], 'A tall orange lily with curled-back petals that grows in the wet meadows.', 300)])
an = animals(p, R, [('marmot', 'A', 0.4, 1, 110, 'at'), ('marmot', 'A', 0.46, -1, 150, 'at'), ('bear', 'A', 0.25, 1, 420, 'at'), ('deer', 'A', 0.15, -1, 300, 'path'), ('squirrel', 'A', 0.08, 1, 110, 'at'), ('chipmunk', 'A', 0.33, -1, 110, 'at'), ('pika', 'A', 0.48, 1, 260, 'at')])
cfg = dict(title='Tokopah Falls', aria='Tokopah Falls and Tokopah Valley in Sequoia National Park', h1='Tokopah Falls', canyons=creeks, trails=trails, stops=stops, order=order,
 species=list(EXTRA), species_extra=EXTRA, flora={'A': list(EXTRA)},
 wild=['marmot', 'bear', 'deer', 'squirrel', 'chipmunk', 'pika', 'steller', 'raven'],
 wild_sum={'marmot': ('Yellow-bellied marmot', 'A big, fluffy ground squirrel that suns on the boulders near the falls. It is the animal people record most often here.'),
  'bear': 'Black bears are seen here a lot. Keep your distance, and use the food lockers at Lodgepole.',
  'deer': 'Big-eared deer that browse the meadows along the river, often in the morning and evening.',
  'squirrel': ('Douglas’s squirrel', 'A small, noisy native tree squirrel that chatters from the pines and drops cones.'),
  'chipmunk': ('Lodgepole chipmunk', 'A small striped chipmunk of the Sierra pine forests.'),
  'pika': ('American pika', 'A round-eared, hamster-sized relative of rabbits that squeaks from rock piles in the high country around here.'),
  'steller': ('Steller’s jay', 'A crested dark-blue jay that is always watching for a dropped snack. Please don’t feed it.'),
  'raven': 'A big black bird that rolls and tumbles along the granite walls, often in pairs.'},
 grid=GRID, step=60, dem_b64=b64, tile=(-1850, 11950, -3350, 6450), ve=1.0, ridge_ft=8600, trees='conifer', treeline_ft=9300, palette={'rock': '#CFCBC1', 'rockDeep': '#B5B0A5', 'ridge': '#DDD9D0'}, landmarks=LM, animals_js=an,
 overview=dict(h2='A 1,200-foot waterfall at the end of a glacier valley', p='Tokopah Falls is in Sequoia National Park, up the Marble Fork of the Kaweah River from Lodgepole. The trail follows the river through pines into a valley with tall granite walls, and ends near the bottom of the falls. Click anything on the trail for a quick note.',
  numbers='Lettered stops belong to the one trail on this map: A5 is the fifth stop.', wild_h='Wildlife in the valley',
  note='Tokopah Falls is in Sequoia National Park (National Park Service). Best in spring and early summer. Lodgepole Campground closes in winter, and the falls cannot be reached then. Undercurrents in the river are strong and have swept people away, so stay back from the edge. No pets on the trail. Terrain from USGS elevation data, stylized; not for navigation.'),
 links={'A': [('Tokopah Falls · National Park Service', 'https://www.nps.gov/thingstodo/tokopah-falls.htm'), ('Tokopah Falls · AllTrails', 'https://www.alltrails.com/trail/us/california/tokopah-falls')]},
 viewaz={'all': -1.5, 'A': -1.5}, stop_photos=stop_ph('tokopah', stops))
_sp = json.load(open('gtb_sph_1215.json'))['tokopah']; cfg['animal_photos'] = _sp['animal']; cfg['flower_photos'] = _sp['flower']
out = finalize('tokopah-falls', cfg, (), [(WT[0], WT[1], 420)] + [(q[0], q[1], 420) for q in rv], 'Tokopah Falls', 'Tokopah Falls in Sequoia National Park, California: the trail up Tokopah Valley from Lodgepole as an interactive 3D map with stops, wildlife and wildflowers.')
stats('tokopah', R); print('OK', out)
