exec(open('/home/user/claude/parks/gtb_kit.py').read())
p = Park('annaruby', 34.7575, -83.7100)
R = {'A': route_xy(p, (27, 67), (-56, 124), (-546, 946), (-672, 2102), (-674, 2229), (-672, 2102), (-546, 946), (-56, 124), (27, 67))}
Park.smooth_E(R['A'], 5); p.describe(R['A'], 'A')
ST = snap_stops(p, R, {'A1': (27, 67, 'A'), 'A2': (-546, 946, 'A'), 'A3': (-672, 2102, 'A'), 'A4': (-674, 2229, 'A')})
stops = mkst(ST, [
 ('A1', 'A', 'Anna Ruby Falls Visitor Center', 'The paved trail starts by the visitor center at the end of Anna Ruby Falls Road. Open 9 am to 5 pm with no admission after 4 pm, and a small fee for ages 16 and up. The very short Lion’s Eye Trail next to it has signs in braille for visitors who are visually impaired.'),
 ('A2', 'A', 'Along Smith Creek', 'The paved path climbs steadily beside Smith Creek, with signs about the forest along the way.'),
 ('A3', 'A', 'Smith Creek Trail junction', 'The unpaved Smith Creek Trail branches off here and climbs away through the forest to the south. Keep straight for the falls.'),
 ('A4', 'A', 'Anna Ruby Falls', 'Two waterfalls, side by side. Curtis Creek drops 153 feet and York Creek drops 50 feet, and at the bottom they join to make Smith Creek, which flows on to Unicoi Lake. The falls are named after Anna Ruby Nichols, the daughter of an early settler.')])
stops, order = renumber(p, R, stops); print(order)
trails = [dict(id='A', name='Anna Ruby Falls Trail', short='Anna Ruby Falls', official=0.9, unit='round trip', route='Out and back', time='30 min–1 hr', level='Moderate', color='--tA',
  desc='A short, paved, steadily uphill walk beside Smith Creek to a viewing spot in front of twin waterfalls. Back the same way.', anchors=p.anchors(R['A'], 60))]
finish_trails(p, R, trails, stops)
GRID = (-1700, 1100, -950, 3700)
b64, NX, NN = p.dem_b64(*GRID, STEP=25); print('grid', NX, NN, p.grid.min(), p.grid.max())
creeks = [dict(id='smith', **p.creek(['33156956', '33163387', '33152438'], GRID, minor=False, every=50)), dict(id='york', **p.creek(['33236691'], GRID, minor=False, every=50))]
e1 = round(p.elev(-690, 2330)); print('base', e1, 'curtis', [round(p.elev(*q)) for q in [(-744, 2476), (-760, 2560), (-800, 2700)]], 'york', [round(p.elev(*q)) for q in [(-600, 2300), (-540, 2360), (-480, 2430)]])
RK = ['#5A544B', '#6B645A', '#4B463F', '#777064']
LMF = [dict(x0=-752, n0=2520, e0=e1 + 205, x1=-718, n1=2395, e1=e1, w=24, wx=3.0, R=105, cols=17, arc=100, taper=0.3, out=0.22, moss='#5E8A46', rock=RK),
       dict(x0=-545, n0=2395, e0=e1 + 135, x1=-600, n1=2290, e1=e1 - 8, w=22, wx=3.0, R=75, cols=13, arc=95, taper=0.25, out=0.25, moss='#5E8A46', rock=RK)]
LM = falls_landmarks(KITJS)
EXTRA = dict([
 sp('betsy', 'Little sweet Betsy', 'Trillium cuneatum', '#7A2E3A', 'cup', [3, 4], 'A dark red trillium that sits right on three mottled leaves. The plant people record most often around the falls.'),
 sp('rhodo', 'Great rhododendron', 'Rhododendron maximum', '#F2D6E2', 'dome', [6, 7], 'A big evergreen shrub that crowds the creek banks, with clusters of pale pink-white flowers in early summer.'),
 sp('cviolet', 'Canada violet', 'Viola canadensis', '#F6F3F8', 'cup', [3, 4, 5], 'White violets with a yellow center, on tall leafy stems in rich, moist woods.'),
 sp('plume', 'Solomon’s plume', 'Maianthemum racemosum', '#F6F1DE', 'spike', [4, 5, 6], 'Arching stems that end in a feathery white flower cluster, then red berries in late summer.', 450, [8, 9]),
 sp('vasey', 'Vasey’s trillium', 'Trillium vaseyi', '#8E1F33', 'cup', [4, 5, 6], 'A large, deep red trillium whose flower hangs down under the leaves. It only grows in the southern Appalachians.')])
an = animals(p, R, [('bear', 'A', 0.28, -1, 420, 'at'), ('snake', 'A', 0.12, 1, 60, 'at'), ('turtle', 'A', 0.2, -1, 110, 'at'), ('chipmunk', 'A', 0.38, 1, 90, 'at')])
cfg = dict(title='Anna Ruby Falls', aria='Anna Ruby Falls and Smith Creek near Helen, Georgia', h1='Anna Ruby Falls', canyons=creeks, trails=trails, stops=stops, order=order,
 species=list(EXTRA), species_extra=EXTRA, flora={'A': list(EXTRA)},
 wild=['bear', 'snake', 'turtle', 'chipmunk', 'jay', 'woodpecker'],
 wild_sum={'bear': 'Black bears live in these mountains and have been recorded near the falls. Give them plenty of room and keep food packed away.',
  'snake': ('Common watersnake', 'A harmless brown-banded snake that suns on rocks by Smith Creek. It is the animal people record most often here.'),
  'turtle': ('Common box turtle', 'A small turtle with a high, patterned shell that walks the forest floor.'),
  'chipmunk': ('Eastern chipmunk', 'A small striped squirrel that darts between the rocks along the path.'),
  'jay': ('Blue jay', 'A loud blue, white and black bird of the oaks.'),
  'woodpecker': ('Pileated woodpecker', 'A crow-sized woodpecker with a red crest that knocks big holes in old trees.')},
 grid=GRID, step=25, dem_b64=b64, tile=(-1650, 1050, -900, 3650), ve=1.1, ridge_ft=2750, trees='east', landmarks=LM, animals_js=an,
 overview=dict(h2='Two waterfalls, side by side', p='Anna Ruby Falls is in the Chattahoochee-Oconee National Forest near Helen, Georgia, reached through Unicoi State Park. Curtis Creek and York Creek both start on Tray Mountain, fall next to each other, and join to become Smith Creek. A short paved trail follows the creek up to them. Click anything on the trail for a quick note.',
  numbers='Lettered stops belong to the one trail on this map: A4 is the fourth stop.', wild_h='Wildlife in the cove',
  note='Anna Ruby Falls Recreation Area is run by the USDA Forest Service and its partners. Open 9 am to 5 pm, no admission after 4 pm; closed the Wednesday before Thanksgiving, Thanksgiving, Christmas Eve and Christmas Day. Stay on the trail and off the rocks: waterfalls are dangerous up close. Terrain from USGS elevation data, stylized; not for navigation.'),
 links={'A': [('Anna Ruby Falls · USDA Forest Service', 'https://www.fs.usda.gov/r08/chattahoochee-oconee/recreation/anna-ruby-falls-recreation-area'), ('Anna Ruby Falls · Wikipedia', 'https://en.wikipedia.org/wiki/Anna_Ruby_Falls'), ('Anna Ruby Falls Trail · AllTrails', 'https://www.alltrails.com/trail/us/georgia/anna-ruby-falls-trail')]},
 viewaz={'all': 0.35, 'A': 0.35}, stop_photos=stop_ph('annaruby', stops))
_sp = json.load(open('gtb_sph_1215.json'))['annaruby']; cfg['animal_photos'] = _sp['animal']; cfg['flower_photos'] = _sp['flower']
out = finalize('anna-ruby-falls', cfg, LMF, [(-640, 2400, 300), (-520, 2180, 200)], 'Anna Ruby Falls', 'Anna Ruby Falls near Helen, Georgia: the short paved trail along Smith Creek to twin waterfalls, as an interactive 3D map with stops, wildlife and wildflowers.')
stats('annaruby', R); print('OK', out)
