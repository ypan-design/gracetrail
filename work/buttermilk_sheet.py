exec(open('/home/user/claude/parks/gtb_kit.py').read())
p = Park('buttermilk', 42.4170, -76.5211)
TH = (45, 46)
GO = [TH, (-192, -39), (-236, -111), (1121, -1968), (1480, -2122), (1821, -2511)]
RIM = [(1987, -2402), (830, -918), TH]
R = {'A': route_xy(p, *GO, *RIM)}
R['B'] = route_xy(p, *GO, (2101, -5791), (2203, -5938), (2208, -6046), (3153, -8104), (3377, -7933), (3250, -7062), (2391, -5926), (2233, -5934), (2101, -5791), (1821, -2511), *RIM)
for k in R: Park.smooth_E(R[k], 7); p.describe(R[k], k)
ST = snap_stops(p, R, {'S1': (TH[0], TH[1], 'AB'), 'S2': (60, -330, 'AB'), 'S3': (1520, -2200, 'AB'), 'S4': (1821, -2511, 'AB'), 'S5': (900, -1000, 'AB'), 'B1': (2101, -5791, 'B'), 'B2': (3250, -7062, 'B')})
stops = mkst(ST, [
 ('S1', 'AB', 'Lower park entrance', 'The walk starts by the parking area at the foot of the falls, just off Route 13 south of Ithaca. There is a natural swimming pool here that opens on some summer days.'),
 ('S2', 'AB', 'Buttermilk Falls', 'Buttermilk Creek slides down a wall of layered rock in a wide sheet of white foam, which is how it got its name. The main falls are about 165 feet high, and the Gorge Trail climbs stone steps right beside them.'),
 ('S3', 'AB', 'Pinnacle Rock', 'A tall, thin tower of rock left standing in the creek bed, about 40 feet high. The creek wore away everything around it.'),
 ('S4', 'AB', 'Top of the gorge at West King Road', 'The Gorge Trail ends here, after about ten waterfalls and 600 feet of climbing. Cross the road for the Bear Trail, or cross the creek to go back on the Rim Trail.'),
 ('S5', 'AB', 'Rim Trail', 'A wide path through the forest along the top of the gorge. It is the easier way back down.'),
 ('B1', 'B', 'Bear Trail to Lake Treman', 'The Bear Trail follows Buttermilk Creek through the quieter upper park and meets the Lake Treman Trail near the dam.'),
 ('B2', 'B', 'Lake Treman', 'A small lake in the woods of the upper park. The path circles it and crosses where Buttermilk Creek flows in.')])
stops, order = renumber(p, R, stops); print(order)
trails = [
 dict(id='A', name='Gorge and Rim Trail Loop', short='Gorge and Rim', official=1.6, unit='loop', route='Loop', time='1–1.5 hr', level='Moderate', color='--tA',
  desc='Up hundreds of stone steps beside Buttermilk Falls and through the narrow gorge past Pinnacle Rock, then back down through the woods on the Rim Trail. The Gorge Trail is closed in winter.', anchors=p.anchors(R['A'], 80)),
 dict(id='B', name='Lake Treman Loop via Gorge, Bear and Rim Trails', short='Lake Treman', official=4.7, unit='loop', route='Loop', time='2.5–3 hr', level='Moderate', color='--tB',
  desc='The whole creek in one walk: through the gorge, along the Bear Trail, around Lake Treman and back on the Rim Trail. The gorge and the dam crossing are closed in winter.', anchors=p.anchors(R['B'], 110))]
finish_trails(p, R, trails, stops)
GRID = (-2300, 5300, -10200, 2100)
b64, NX, NN = p.dem_b64(*GRID, STEP=48); print('grid', NX, NN, p.grid.min(), p.grid.max())
bc = p.creek(['107872189'], GRID, minor=False, every=60); creeks = [dict(id='bc', **bc)]
print('creek', bc['pts'][-24:])
LK = [[round(v) for v in p.xy(q)] for q in p.WID['221239537']['p']][::4]; le = round(p.elev(*[sum(a[i] for a in LK) / len(LK) for i in (0, 1)])); print('lake', len(LK), le)
A_, B_ = (441, -575), (36, -235); print('fallsE', round(p.elev(*A_)), round(p.elev(*B_)), [(q, round(p.elev(*q))) for q in [(156, -341), (250, -450), (350, -560), (90, -260)]])
CL = KITJS + """
  // Buttermilk Falls (photos): a broad, foamy slide over many thin shale ledges, two big steps
  stairFall([%d,%d],[%d,%d],{w:260,rocks:3,ns:12,e0:%d,e1:%d,f:t=>0.6+0.75*t+0.15*Math.sin(t*9),rim:1.3,rock:["#6C6A60","#7E7B6F","#59584F"],sides:0.45,pool:85});
  lakeAt(%s,%d);
  // Pinnacle Rock: one thin, layered stone tower beside the creek
  {const q=G(1575,-2330);let y=q.y-0.2;for(let i=0;i<11;i++){const w=0.95-0.045*i+((i*5)%%3)*0.07;part(world,box,i%%2?"#7B776A":"#969080",q.x+((i*3)%%4-1.5)*0.035,y+0.2,q.z,w,0.4,w*0.8,1.03);y+=0.39;}part(world,ico,"#5F8F3E",q.x,y+0.12,q.z,0.42,0.28,0.38,1.04);}
""" % (*A_, *B_, round(p.elev(*A_)) + 30, round(p.elev(*B_)), json.dumps(LK), le)
LM = falls_landmarks(CL)
EXTRA = dict([
 sp('hepatica', 'Sharp-lobed hepatica', 'Hepatica acutiloba', '#B9A6E6', 'cup', [3, 4], 'One of the first flowers of spring, with small lavender or white blooms on fuzzy stems.'),
 sp('gtrillium', 'Large white trillium', 'Trillium grandiflorum', '#FBFAF4', 'cup', [4, 5], 'Three big white petals that slowly turn pink, covering shady slopes in May.'),
 sp('praspberry', 'Purple-flowered raspberry', 'Rubus odoratus', '#C6458A', 'cup', [6, 7, 8], 'A shrub with maple-like leaves and big rose-purple flowers along the gorge edges.', 500, [7, 8, 9]),
 sp('columbine', 'Red columbine', 'Aquilegia canadensis', '#D8452F', 'tube', [4, 5, 6], 'Nodding red and yellow flowers growing out of cracks in the gorge walls. Hummingbirds love them.', 350),
 sp('spleenwort', 'Maidenhair spleenwort', 'Asplenium trichomanes', '#5E8E45', 'fern', [], 'A tiny fern with round leaflets on thin black stems, tucked into the wet rock. The plant people record most often here.', 300)])
an = animals(p, R, [('deer', 'B', 0.3, 1, 320, 'path'), ('fox', 'B', 0.42, -1, 300, 'at'), ('chipmunk', 'A', 0.7, 1, 120, 'at'), ('snake', 'A', 0.12, -1, 70, 'at'), ('squirrel', 'A', 0.82, -1, 160, 'at'), ('deer', 'B', 0.62, -1, 420, 'path')])
cfg = dict(title='Buttermilk Falls', aria='Buttermilk Falls State Park in Ithaca, New York', h1='Buttermilk Falls', canyons=creeks, trails=trails, stops=stops, order=order,
 species=list(EXTRA), species_extra=EXTRA, flora={'A': list(EXTRA), 'B': list(EXTRA)},
 wild=['deer', 'fox', 'chipmunk', 'squirrel', 'snake', 'jay', 'woodpecker', 'kingfisher'],
 wild_sum={'deer': ('White-tailed deer', 'The animal people record most often in the park. Look for them in the upper woods at dawn and dusk.'),
  'fox': ('Red fox', 'A rusty-orange fox with a white tail tip that hunts mice along field edges.'),
  'chipmunk': ('Eastern chipmunk', 'A small striped squirrel that darts between the rocks along the Rim Trail.'),
  'squirrel': ('Eastern gray squirrel', 'A bushy-tailed gray squirrel of the oak and hickory woods.'),
  'snake': ('Common garter snake', 'A harmless striped snake that suns itself beside the path.'),
  'jay': ('Blue jay', 'A loud blue, white and black bird that plants acorns all over the forest.'),
  'woodpecker': ('Pileated woodpecker', 'A crow-sized woodpecker with a red crest that knocks big holes in old trees.'),
  'kingfisher': ('Belted kingfisher', 'A shaggy-headed blue bird that rattles as it flies along the creek and the lake.')},
 grid=GRID, step=48, dem_b64=b64, tile=(-2250, 5250, -10150, 2050), ve=1.7, ridge_ft=1250, trees='east', landmarks=LM, animals_js=an,
 overview=dict(h2='Ten waterfalls up a stone staircase', p='Buttermilk Falls State Park is on the south edge of Ithaca, New York. Buttermilk Creek drops about 600 feet toward Cayuga Lake through a narrow gorge with about ten waterfalls. One trail climbs the gorge and comes back along the rim, and a longer one keeps going to Lake Treman. Click anything on the trail for a quick note.',
  numbers='Plain numbers mark spots both loops pass: 2 is Buttermilk Falls and 3 is Pinnacle Rock. Lettered stops belong to one trail.', wild_h='Wildlife in the gorge and woods',
  note='Buttermilk Falls State Park, New York State Parks. The park is open all year, but the Gorge Trail and the Lake Treman dam crossing are closed for the season now and reopen in spring, so check the park page first. Vehicle fee April through November. The gorge steps are often wet and slippery. Terrain from USGS elevation data, stylized; not for navigation.'),
 links={'A': [('Buttermilk Falls State Park · New York State Parks', 'https://parks.ny.gov/visit/state-parks/buttermilk-falls-state-park'), ('Gorge and Rim Trail Loop · AllTrails', 'https://www.alltrails.com/trail/us/new-york/buttermilk-falls-gorge-and-rim-trail-loop')],
        'B': [('Buttermilk Falls State Park · New York State Parks', 'https://parks.ny.gov/visit/state-parks/buttermilk-falls-state-park'), ('Lake Treman Loop · AllTrails', 'https://www.alltrails.com/trail/us/new-york/lake-treman-loop-via-gorge-bear-and-rim-trail')]},
 viewaz={'all': -2.3, 'A': -2.3, 'B': -2.3}, stop_photos=stop_ph('buttermilk', stops))
_sp = json.load(open('gtb_sph_1215.json'))['buttermilk']; cfg['animal_photos'] = _sp['animal']; cfg['flower_photos'] = _sp['flower']
out = finalize('buttermilk-falls-ny', cfg, (), [(240, -400, 330), (20, -200, 260), (1575, -2330, 170)] + [(a[0], a[1], 110) for a in LK[::3]], 'Buttermilk Falls', 'Buttermilk Falls State Park in Ithaca, New York: the Gorge and Rim loop and the Lake Treman loop as an interactive 3D map with stops, wildlife and wildflowers.')
stats('buttermilk', R); print('OK', out)
