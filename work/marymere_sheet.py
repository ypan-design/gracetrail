exec(open('/home/user/claude/parks/gtb_common.py').read())
p = Park('marymere', 48.0515, -123.7880)
TH = (-118, 2351)
OUT = [TH, (387, 2286), (-519, 783), (-18, 250), (47, 11), (-8, -81), (-71, -76), (-166, -53), (-204, -359), (-199, -381)]
R = {'A': route_xy(p, *(OUT + OUT[-2::-1]))}
Park.smooth_E(R['A'], 5); p.describe(R['A'], 'A')
cw = [w for w in p.W if w['id'] == '37128156'][0]; pts = [p.xy(q) for q in cw['p']]
FA = (-83, -436); k = min(range(len(pts)), key=lambda i: math.dist(pts[i], FA))
el = [p.elev(*q) for q in pts]
print('creek near falls', [(i, [round(v) for v in pts[i]], round(el[i])) for i in range(max(0, k-4), min(len(pts), k+5))])
up = k - 1 if el[k-1] > el[min(k+1, len(pts)-1)] else k + 1; dn = k + 1 if up == k - 1 else k - 1
LIP = pts[up]; BASE = pts[dn]; eB = p.elev(*BASE); print('lip', LIP, round(p.elev(*LIP)), 'base', BASE, round(eB))
ST = snap_stops(p, R, {'A1': (TH[0], TH[1], 'A'), 'A2': (-519, 783, 'A'), 'A3': (-18, 250, 'A'), 'A4': (-166, -53, 'A'), 'A5': (-199, -381, 'A')})
def st(i, name, desc): return dict(id=i, trails=['A'], x=ST[i][0], n=ST[i][1], name=name, desc=desc)
stops = [
 st('A1', 'Storm King Ranger Station', 'The trail starts at the historic Storm King Ranger Station on the shore of Lake Crescent, by the parking area and restrooms. The trail can also be reached from Lake Crescent Lodge.'),
 st('A2', 'Mount Storm King junction', 'After a pedestrian tunnel under Highway 101, the trail heads into old-growth forest of Douglas-fir, western redcedar, bigleaf maple and hemlock. The steep Mount Storm King Trail climbs off to the left here; keep right for the falls.'),
 st('A3', 'Barnes Creek Trail junction', 'The Barnes Creek Trail continues up the valley. The falls trail crosses Barnes Creek and then Falls Creek on wooden footbridges.'),
 st('A4', 'Lower platform', 'Stairs lead to the start of a short loop with two viewpoints. The lower platform faces the base of the falls.'),
 st('A5', 'Marymere Falls', 'From the hillside viewpoint at the top of the loop, you look across at Falls Creek dropping 90 feet down a mossy cliff into a pool. Turn around here.'),
]
stops, order = renumber(p, R, stops)
d0 = R['A']['mi']
trails = [dict(id='A', name='Marymere Falls Trail', short='Marymere Falls', official=1.8, unit='round trip', route='Out and back', time='30 min–1 hr', level='Easy', color='--tA',
  desc='From the Storm King Ranger Station through a tunnel under Highway 101 and into old-growth forest, over Barnes Creek and Falls Creek on wooden footbridges, then up stairs to a short loop with two viewpoints of the 90-foot falls. About 200 feet of climbing into the ravine at the end.',
  anchors=p.anchors(R['A'], 60))]
finish_trails(p, R, trails, stops)
print('mi', d0)
GRID = (-1100, 1000, -900, 2650)
b64, NX, NN = p.dem_b64(*GRID, STEP=12); print('grid', NX, NN, p.grid.min(), p.grid.max())
creeks = [dict(id='fc', **p.creek(['37128156'], GRID, minor=False, every=40)), dict(id='bc', **p.creek(['1122528404', '302944374'], GRID, minor=False, every=50))]
creeks = [c for c in creeks if c.get('pts')]
ROCK = ['#45493F', '#525747', '#3C4038', '#5C6150']
LMF = [dict(x0=round(LIP[0]), n0=round(LIP[1]), e0=round(eB + 90), x1=round(BASE[0]), n1=round(BASE[1]), e1=round(eB), w=18, wx=2.4, R=70, cols=15, arc=100, taper=0.2, out=0.3, moss='#5E8A46', rock=ROCK)]
LM = falls_landmarks('')
EXTRA = {
 'devilsclub': 'devilsclub:{name:"Devil’s club",latin:"Oplopanax horridus",color:"#C8402E",shape:"spike",bloom:[5,6],fruit:[8,9],sum:"Huge maple-like leaves on spiny stems, with spikes of bright red berries in late summer. The plant people record most often on this trail. Look, but do not grab it.",rule:(d,e,g,s)=>d<300}',
 'swordfern': 'swordfern:{name:"Western sword fern",latin:"Polystichum munitum",color:"#3F7A3A",shape:"fern",bloom:[],sum:"Big evergreen fountains of fronds that cover the forest floor.",rule:(d,e,g,s)=>d<900}',
 'trillium': 'trillium:{name:"Pacific trillium",latin:"Trillium ovatum",color:"#F4F0E6",shape:"cup",bloom:[3,4,5],sum:"Three leaves and three white petals that fade to pink, one of the first flowers of spring in the old-growth forest.",rule:(d,e,g,s)=>d<500}',
 'calypso': 'calypso:{name:"Fairy slipper",latin:"Calypso bulbosa",color:"#D98AC0",shape:"cup",bloom:[4,5,6],sum:"A tiny pink orchid with a slipper-shaped lip that blooms on the mossy forest floor in spring. Please don’t pick it.",rule:(d,e,g,s)=>d<400}',
 'foamflower': 'foamflower:{name:"Threeleaf foamflower",latin:"Tiarella trifoliata",color:"#F6F3EC",shape:"spike",bloom:[5,6,7,8],sum:"Airy sprays of tiny white flowers above three-part leaves in damp shade.",rule:(d,e,g,s)=>d<400}',
 'twinflower': 'twinflower:{name:"Twinflower",latin:"Linnaea borealis",color:"#F2B8C8",shape:"cup",bloom:[6,7,8],sum:"Pairs of small pink bells nodding from a single thin stem, over a mat of tiny evergreen leaves.",rule:(d,e,g,s)=>d<500}',
}
an = animals(p, R, [('deer', 'A', 0.12, 1, 120, 'at'), ('squirrel', 'A', 0.25, -1, 80, 'at'), ('chipmunk', 'A', 0.36, 1, 70, 'at'), ('snake', 'A', 0.2, -1, 60, 'at')])
cfg = dict(
 title='Marymere Falls', aria='Marymere Falls near Lake Crescent in Olympic National Park', h1='Marymere Falls',
 canyons=creeks, trails=trails, stops=stops, order=order,
 species=['devilsclub', 'swordfern', 'trillium', 'calypso', 'foamflower', 'twinflower'], species_extra=EXTRA,
 flora={'A': ['devilsclub', 'swordfern', 'trillium', 'calypso', 'foamflower', 'twinflower']},
 wild=['deer', 'squirrel', 'chipmunk', 'snake', 'jay', 'steller', 'woodpecker', 'raven'],
 wild_sum={'deer': ('Black-tailed deer', 'A deer of the coastal Northwest forests, one of the animals people record most often around the lake and trailhead.'),
           'squirrel': ('Douglas’s squirrel', 'A small, noisy native tree squirrel that chatters from the conifers.'),
           'chipmunk': ('Townsend’s chipmunk', 'A dark, striped chipmunk of wet Northwest forests.'),
           'snake': ('Common garter snake', 'A harmless striped snake of damp ground and creek edges.'),
           'jay': ('Canada jay', 'A fluffy gray jay that people record here more than any other animal. Please don’t feed it.'),
           'steller': ('Steller’s jay', 'A crested dark-blue jay of the conifer forest.'),
           'woodpecker': ('Hairy woodpecker', 'A black-and-white woodpecker that drums on the old trees.'),
           'raven': 'A big black bird that rolls and tumbles over the forest, often in pairs.'},
 grid=GRID, step=12, dem_b64=b64, tile=(-1050, 950, -850, 2600), ve=1.3, ridge_ft=1150,
 landmarks=LM, animals_js=an,
 overview=dict(h2='A short walk through old growth to a 90-foot falls',
   p='Marymere Falls is in Olympic National Park, just south of Lake Crescent on the Olympic Peninsula, about 20 miles west of Port Angeles. Falls Creek drops 90 feet down a mossy cliff and then flows into Barnes Creek. The trail starts at the Storm King Ranger Station, passes under Highway 101 and through old-growth forest, and ends in a little loop with two viewpoints. Click anything on the trail for a quick note.',
   numbers='Lettered stops belong to the one trail on this map: A5 is the fifth stop on the trail.',
   wild_h='Wildlife in the forest',
   note='Storm King Ranger Station is off Highway 101 at milepost 228, on the south shore of Lake Crescent in Olympic National Park; a park entrance pass is required. The first part of the trail is accessible; there are stairs up to the waterfall viewpoints. Footbridges and stairs can be slick when wet. Terrain from USGS elevation data, stylized; not for navigation.'),
 links={'A': [('Marymere Falls Trailhead · National Park Service', 'https://www.nps.gov/places/000/marymere-falls-trailhead.htm'), ('Marymere Falls · Washington Trails Association', 'https://www.wta.org/go-hiking/hikes/marymere-falls'), ('Marymere Falls Trail · AllTrails', 'https://www.alltrails.com/trail/us/washington/marymere-falls-trail')]},
 viewaz={'all': 3.6, 'A': 3.6},
 stop_photos={'A1': ph('marymere', ['pl_marymere_ranger_1.jpg', 'pl_marymere_ranger_0.jpg']), 'A5': ph('marymere', ['pl_marymere_falls_2.jpg', 'pl_marymere_falls_0.jpg', 'pl_marymere_falls_1.jpg'])},
)
out = finalize('marymere-falls', cfg, LMF, [(-83, -436, 120)], 'Marymere Falls', 'Marymere Falls near Lake Crescent in Olympic National Park, Washington: the trail from Storm King Ranger Station as an interactive 3D map with stops, wildlife and wildflowers.')
json.dump({'mi': R['A']['mi'], 'gain': R['A']['gain'], 'lo': R['A']['lo'], 'hi': R['A']['hi']}, open('marymere/stats.json', 'w'))
print('OK', out)
