exec(open('/home/user/claude/parks/gtb_common.py').read())
p = Park('snoqualmie', 47.5422, -121.8375)
TH = (-160, 389)
R = {'A': route_xy(p, TH, (-195, 491), (-85, 571), (-500, 700), (-854, 799), (-933, 674), (-905, 355), (-933, 674), (-854, 799), (-500, 700), (-85, 571), (-195, 491), TH)}
Park.smooth_E(R['A'], 5); p.describe(R['A'], 'A')
ST = snap_stops(p, R, {'A1': (TH[0], TH[1], 'A'), 'A2': (-85, 571, 'A'), 'A3': (-830, 900, 'A'), 'A4': (-933, 674, 'A'), 'A5': (-905, 355, 'A')})
def st(i, name, desc): return dict(id=i, trails=['A'], x=ST[i][0], n=ST[i][1], name=name, desc=desc)
stops = [
 st('A1', 'Upper viewpoint', 'The railed viewpoint in Snoqualmie Falls Park, across a sky bridge from the free upper parking lot, with a gift shop and restrooms nearby. From here the Snoqualmie River drops 268 feet over the cliff. The park is owned and operated by Puget Sound Energy, and the falls are a sacred site to the Snoqualmie Tribe.'),
 st('A2', 'Trail kiosk', 'Behind the gift shop and visitor area, the gravel trail starts across the access road and drops about 0.4 mile through the forest toward the river.'),
 st('A3', 'Lower parking area', 'The trail comes out by the lower parking lot ($7) and the hydroelectric works at the bottom of the gorge. Signs here explain the penstocks that carry water to the 1910 powerhouse, which is closed to visitors.'),
 st('A4', 'Boardwalk', 'Stairs lead down to a flat wooden boardwalk that follows the Snoqualmie River upstream toward the falls.'),
 st('A5', 'Lower viewpoint', 'The boardwalk ends at a viewpoint looking up at the falls from the river. Signs here share the Snoqualmie story of Moon the Transformer and explain why the falls are protected as a Traditional Cultural Property. Turn around here.'),
]
stops, order = renumber(p, R, stops)
d0 = R['A']['mi']
trails = [dict(id='A', name='Snoqualmie Falls Trail', short='Lower falls', official=round(d0, 1), unit='round trip', route='Out and back', time='30 min–1 hr', level='Easy', color='--tA',
  desc='From the upper viewpoint, the trail drops through the forest to the lower parking area, then follows a boardwalk along the river to the lower viewpoint, below the falls. About 300 feet back up on the return, with one short steep section. Distance measured on the map; AllTrails lists 1.4 mi for its version.',
  anchors=p.anchors(R['A'], 60))]
finish_trails(p, R, trails, stops)
GRID = (-1350, 550, -750, 1600)
b64, NX, NN = p.dem_b64(*GRID, STEP=10); print('grid', NX, NN, p.grid.min(), p.grid.max())
creeks = [dict(id='snq', **p.creek(['440498296'], GRID, minor=False, every=40))]
creeks = [c for c in creeks if c.get('pts')]
ROCK = ['#4A4640', '#57524A', '#3F3B36', '#625C52']
LMF = [dict(x0=-60, n0=-232, e0=392, x1=-175, n1=-190, e1=126, w=95, wx=2.6, R=150, cols=21, arc=105, taper=0.15, out=0.4, moss='#5E8A46', rock=ROCK)]
LM = falls_landmarks('  bench(%d,%d,1.4);' % (-190, 420))
EXTRA = {
 'salmonberry': 'salmonberry:{name:"Salmonberry",latin:"Rubus spectabilis",color:"#D9467A",shape:"cup",bloom:[3,4,5],fruit:[6,7],sum:"A tall shrub with magenta-pink flowers in early spring and orange to red berries in early summer. The plant people record most often around the falls.",rule:(d,e,g,s)=>d<400}',
 'oregongrape': 'oregongrape:{name:"Oregon grape",latin:"Berberis aquifolium",color:"#F2C230",shape:"dome",bloom:[3,4,5],fruit:[7,8,9],sum:"Holly-like evergreen leaves with sprays of bright yellow flowers in spring and dusty blue berries later.",rule:(d,e,g,s)=>d<500}',
 'swordfern': 'swordfern:{name:"Western sword fern",latin:"Polystichum munitum",color:"#3F7A3A",shape:"fern",bloom:[],sum:"Big evergreen fountains of fronds that cover the forest floor.",rule:(d,e,g,s)=>d<900}',
 'bleeding': 'bleeding:{name:"Pacific bleeding heart",latin:"Dicentra formosa",color:"#E58BB0",shape:"cup",bloom:[3,4,5,6],sum:"Ferny leaves and nodding pink, heart-shaped flowers in moist forest shade in spring.",rule:(d,e,g,s)=>d<500}',
 'fringecups': 'fringecups:{name:"Fringe cups",latin:"Tellima grandiflora",color:"#F2E8E0",shape:"spike",bloom:[4,5,6],sum:"Tall stems lined with small fringed cups that open greenish-white and age to pink.",rule:(d,e,g,s)=>d<400}',
 'devilsclub': 'devilsclub:{name:"Devil\\'s club",latin:"Oplopanax horridus",color:"#C8402E",shape:"spike",bloom:[5,6],fruit:[8,9],sum:"Huge maple-like leaves on stems covered in sharp spines, with a spike of bright red berries in late summer. Look, but do not grab it.",rule:(d,e,g,s)=>d<300}',
}
an = animals(p, R, [('squirrel', 'A', 0.2, -1, 70, 'at'), ('snake', 'A', 0.33, 1, 60, 'at'), ('chipmunk', 'A', 0.27, -1, 80, 'at'), ('elk', 'A', 0.15, -1, 260, 'at')])
cfg = dict(
 title='Snoqualmie Falls', aria='Snoqualmie Falls on the Snoqualmie River in Washington', h1='Snoqualmie Falls',
 canyons=creeks, trails=trails, stops=stops, order=order,
 species=['salmonberry', 'oregongrape', 'swordfern', 'bleeding', 'fringecups', 'devilsclub'], species_extra=EXTRA,
 flora={'A': ['salmonberry', 'oregongrape', 'swordfern', 'bleeding', 'fringecups', 'devilsclub']},
 wild=['steller', 'squirrel', 'snake', 'chipmunk', 'woodpecker', 'peregrine', 'heron', 'elk'],
 wild_sum={'steller': ('Steller’s jay', 'A crested dark-blue jay of the conifer forest, one of the birds people record most often here.'),
           'squirrel': ('Douglas’s squirrel', 'A small, noisy native tree squirrel of the Northwest forests that chatters from the branches.'),
           'snake': ('Northwestern garter snake', 'A small, harmless striped snake often seen sunning at the edge of the trail.'),
           'chipmunk': ('Townsend’s chipmunk', 'A dark, striped chipmunk of wet Northwest forests.'),
           'woodpecker': ('Red-breasted sapsucker', 'A woodpecker with a bright red head that drills neat rows of holes in tree bark for sap.'),
           'peregrine': ('Peregrine falcon', 'Recorded over the gorge. The fastest bird in the world dives after other birds at more than 200 mph.'),
           'heron': ('Great blue heron', 'A tall gray heron that stands still in the shallows of the river, waiting for fish.'),
           'elk': ('Roosevelt elk', 'Elk herds live in the Snoqualmie Valley and are sometimes seen near town. Give them plenty of room.')},
 grid=GRID, step=10, dem_b64=b64, tile=(-1300, 500, -700, 1550), ve=1.6, ridge_ft=470,
 landmarks=LM, animals_js=an,
 overview=dict(h2='A river falling 268 feet into a gorge',
   p='Snoqualmie Falls is where the Snoqualmie River drops 268 feet over a rock cliff into a gorge, on the edge of the city of Snoqualmie, Washington. At high water it spreads into a curtain across the whole cliff. The falls are a sacred site to the Snoqualmie Tribe, and they have made electricity since Plant 1, finished in 1899 in a cavern in the rock, the first completely underground hydroelectric plant in the world. The trail goes from the upper viewpoint down to a boardwalk below the falls. Click anything on it for a quick note.',
   numbers='Lettered stops belong to the one trail on this map: A5 is the fifth stop on the trail.',
   wild_h='Wildlife around the falls',
   note='Snoqualmie Falls Park is owned and operated by Puget Sound Energy, next to the Salish Lodge &amp; Spa on WA-202. The upper parking lot is free (across the sky bridge); the lower lot is $7. Rocks and boardwalks are often slippery and river levels can change suddenly: stay behind the railings and never climb over gates. Terrain from USGS elevation data, stylized; not for navigation.'),
 links={'A': [('Snoqualmie Falls · Washington Trails Association', 'https://www.wta.org/go-hiking/hikes/snoqualmie-falls'), ('Snoqualmie Falls Trail · AllTrails', 'https://www.alltrails.com/trail/us/washington/snoqualmie-falls-trail'), ('Snoqualmie Falls · City of Snoqualmie', 'https://snoqualmiewa.gov/378/Snoqualmie-Falls')]},
 viewaz={'all': 2.4, 'A': 2.4},
 stop_photos={'A1': ph('snoqualmie', ['pl_snoqualmie_falls_4.jpg', 'pl_snoqualmie_falls_0.jpg']), 'A5': ph('snoqualmie', ['pl_snoqualmie_falls_1.jpg', 'pl_snoqualmie_falls_2.jpg'])},
)
out = finalize('snoqualmie-falls', cfg, LMF, [(-110, -210, 170)], 'Snoqualmie Falls', 'Snoqualmie Falls in Snoqualmie, Washington: the trail from the upper viewpoint to the lower viewpoint as an interactive 3D map with stops, wildlife and wildflowers.')
json.dump({'mi': R['A']['mi'], 'gain': R['A']['gain'], 'lo': R['A']['lo'], 'hi': R['A']['hi']}, open('snoqualmie/stats.json', 'w'))
print('OK', out)
