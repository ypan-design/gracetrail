exec(open('/home/user/claude/parks/gtb_kit.py').read())
p = Park('cummins', 36.2530, -85.5659)
VC = (36, -138)
OV = [(-172, 10), (-1237, -1248)]
R = {'A': route_xy(p, VC, *OV, (-1200, -1218), VC)}
try: R['A'] = route_xy(p, VC, (-1200, -1218), (-1237, -1248), (-700, -700), (-172, 10), VC)
except Exception as ex: print('A alt', ex)
out_ = [VC, (-172, 10), (-1237, -1248), (-773, 826), (-1345, -1401)]
R['B'] = route_xy(p, *(out_ + out_[-2::-1]))
for k in R: Park.smooth_E(R[k], 5); p.describe(R[k], k)
ST = snap_stops(p, R, {'S1': (VC[0], VC[1], 'AB'), 'S2': (-1215, -1290, 'AB'), 'A1': (-600, -750, 'A'), 'B1': (-773, 826, 'B'), 'B2': (-1345, -1401, 'B')})
stops = mkst(ST, [
 ('S1', 'AB', 'Cummins Falls Visitor Center', 'Both walks start here, at the end of the park road, with parking and restrooms. The overlook walk is free. Going down to the river needs a Gorge Access Permit, sold online ahead of time.'),
 ('S2', 'AB', 'Cummins Falls Overlook', 'A platform on the rim looks down at Cummins Falls, 75 feet tall, spreading over wide rock ledges on the Blackburn Fork State Scenic River.'),
 ('A1', 'A', 'John Cummins Trail', 'The loop uses the John Cummins Trail through the forest for one direction and the Falls Overlook Trail for the other. Watch for roots.'),
 ('B1', 'B', 'Down to the river', 'The Blackburn Fork River Trail drops off the rim and reaches the river here. From this point the route goes upstream in and beside the water, so wear shoes that can get wet. The park suggests not crossing if the water is higher than your knees.'),
 ('B2', 'B', 'Base of Cummins Falls', 'The pool at the foot of the falls, with the water stepping down the ledges above you. Leave right away if the river rises, turns muddy or carries branches: flash floods are a real danger in this gorge.')])
stops, order = renumber(p, R, stops); print(order)
mA = round(R['A']['mi'], 1)
trails = [
 dict(id='A', name='Falls Overlook and John Cummins Loop', short='Overlook loop', official=0.8, unit='loop', route='Loop', time='20–30 min', level='Easy', color='--tA',
  desc='An easy forest loop from the visitor center to the platform above Cummins Falls. No permit needed. Distance measured on the map; AllTrails lists 1 mi for its version.', anchors=p.anchors(R['A'], 60)),
 dict(id='B', name='Cummins Falls Base Route', short='Base of the falls', official=3.0, unit='round trip', route='Out and back', time='2–2.5 hr', level='Moderate', color='--tB',
  desc='Past the overlook, down into the gorge, then upstream along and through the Blackburn Fork to the foot of the falls. Rugged and slippery, with river crossings. A Gorge Access Permit is required for everyone. Distance measured on the map; AllTrails lists 2.5 mi for its version.', anchors=p.anchors(R['B'], 70))]
finish_trails(p, R, trails, stops)
GRID = (-3000, 1700, -3100, 2500)
b64, NX, NN = p.dem_b64(*GRID, STEP=28); print('grid', NX, NN, p.grid.min(), p.grid.max())
creeks = [dict(id='bf', **p.creek(['544561304'], GRID, minor=False, every=60))]
F = (-1181, -1471); rv = [p.xy(q) for q in p.WID['544561304']['p']]; k = min(range(len(rv)), key=lambda i: math.dist(rv[i], F))
print('river', [([round(v) for v in rv[i]], round(p.elev(*rv[i]))) for i in range(max(0, k - 6), min(len(rv), k + 7))])
LM = falls_landmarks(KITJS + """
  // Cummins Falls (photos): a plunge off a wide, layered rock wall, then a broad stair of ledges into the pool
  {const a=Wv(-1062,-1484,%d),b=Wv(-1062,-1484,%d),th=Math.atan2(-90,0)*0+Math.PI/2+0.14;const H=a.y-b.y+0.2;for(let i=0;i<5;i++){const w=part(world,box,i%%2?"#6E6253":"#84775F",b.x+0.1-i*0.03,b.y-0.4+H*(i+0.5)/5,b.z,420*S*(1-0.03*i),H/5,0.5,1.02);rot(w,0,th,0);}for(const u of [-0.4,-0.33,-0.26,0.27,0.36]){const f=new THREE.Mesh(new THREE.PlaneGeometry(0.1,H*0.9),FOAM);f.position.set(b.x-0.22,b.y-0.4+H*0.5,b.z+u*420*S);f.rotation.y=th;world.add(f);}}
  stairFall(%s,%s,{w:190,rocks:5,ns:7,e0:%d,e1:%d,ease:0.5,f:t=>t<0.2?0.5:0.95+0.5*t,rim:1.35,rock:["#6E6253","#5C5246","#7D7060"],sides:0.5,pool:75});""" % (round(p.elev(-1000, -1476)) + 66, round(p.elev(-1300, -1450)), json.dumps([-1075, -1482]), json.dumps([-1285, -1452]), round(p.elev(-1000, -1476)) + 62, round(p.elev(-1356, -1431))))
EXTRA = dict([
 sp('laurel', 'Mountain laurel', 'Kalmia latifolia', '#F6D3DF', 'dome', [5, 6], 'An evergreen shrub of the rocky rim, covered in pink-white cup flowers in late spring. The plant people record most often here.'),
 sp('brownjugs', 'Little brown jugs', 'Asarum arifolium', '#8A5A44', 'cup', [3, 4, 5], 'Arrow-shaped evergreen leaves hide small brown jug-shaped flowers at ground level.'),
 sp('gtrillium', 'Large white trillium', 'Trillium grandiflorum', '#FBFAF4', 'cup', [4, 5], 'Three big white petals that slowly turn pink, on shady slopes in spring.'),
 sp('lobelia', 'Great blue lobelia', 'Lobelia siphilitica', '#5566C8', 'spike', [8, 9], 'Tall spikes of blue flowers on wet ground by the river in late summer.', 300),
 sp('jewelweed', 'Common jewelweed', 'Impatiens capensis', '#EE8A2C', 'tube', [7, 8, 9], 'Orange spotted flowers that hang like little slippers. Ripe seed pods pop when you touch them.', 300)])
an = animals(p, R, [('snake', 'B', 0.36, 1, 60, 'at'), ('deer', 'A', 0.3, 1, 260, 'path'), ('turtle', 'A', 0.7, -1, 140, 'at'), ('raccoon', 'B', 0.3, -1, 110, 'at')])
cfg = dict(title='Cummins Falls', aria='Cummins Falls on the Blackburn Fork near Cookeville, Tennessee', h1='Cummins Falls', canyons=creeks, trails=trails, stops=stops, order=order,
 species=list(EXTRA), species_extra=EXTRA, flora={'A': ['laurel', 'brownjugs', 'gtrillium'], 'B': list(EXTRA)},
 wild=['snake', 'deer', 'turtle', 'raccoon', 'bluebird', 'vulture'],
 wild_sum={'snake': ('Common watersnake', 'A harmless brown-banded snake that hunts fish and frogs in the river. It is the animal people record most often here.'),
  'deer': ('White-tailed deer', 'Browses the woods and field edges around the park, mostly at dawn and dusk.'),
  'turtle': ('Eastern box turtle', 'A small turtle with a high, patterned shell that walks the forest floor.'),
  'raccoon': 'Masked face and ringed tail. Looks for crayfish along the river at night.',
  'bluebird': ('Eastern bluebird', 'A small blue bird with a rusty chest that likes the open edges near the parking area.'),
  'vulture': ('Turkey vulture', 'A large dark bird that soars over the gorge on tilted wings.')}, grid=GRID, step=28, dem_b64=b64, tile=(-2950, 1650, -3050, 2450), ve=1.6, ridge_ft=1050, trees='east', landmarks=LM, animals_js=an,
 overview=dict(h2='A wide, stepped waterfall in a river gorge', p='Cummins Falls State Park is north of Cookeville, Tennessee, on the Blackburn Fork State Scenic River. The 75-foot falls spread over broad rock ledges into a pool. You can see them from a platform on the rim, or get a permit and walk up the river to the bottom. Click anything on the trail for a quick note.',
  numbers='Plain numbers mark spots both trails pass: 1 is the visitor center and 2 is the overlook. Lettered stops belong to one trail.', wild_h='Wildlife in the gorge',
  note='Cummins Falls State Park, Tennessee State Parks. A Gorge Access Permit is required to go down to the river and the base of the falls; buy it online before you come, because the number each day is limited. Children 12 and under need a life vest in the water. Rangers close the gorge when flash floods are possible, so check the park page first. Terrain from USGS elevation data, stylized; not for navigation.'),
 links={'A': [('Cummins Falls State Park · America’s State Parks', 'https://www.americasstateparks.org/state-park/cummins-falls/'), ('Falls Overlook and John Cummins Loop · AllTrails', 'https://www.alltrails.com/trail/us/tennessee/falls-overlook-and-john-cummins-loop')],
        'B': [('Cummins Falls State Park · America’s State Parks', 'https://www.americasstateparks.org/state-park/cummins-falls/'), ('Cummins Falls Base Route · AllTrails', 'https://www.alltrails.com/trail/us/tennessee/cummins-falls-base-route-via-falls-overlook-trail-and-blackburn-fork')]},
 viewaz={'all': -1.95, 'A': -1.95, 'B': -1.95}, stop_photos=stop_ph('cummins', stops))
_sp = json.load(open('gtb_sph_1215.json'))['cummins']; cfg['animal_photos'] = _sp['animal']; cfg['flower_photos'] = _sp['flower']
out = finalize('cummins-falls', cfg, (), [(-1200, -1465, 270), (-1420, -1410, 150)], 'Cummins Falls', 'Cummins Falls State Park near Cookeville, Tennessee: the overlook loop and the gorge route to the base of the falls as an interactive 3D map with stops, wildlife and wildflowers.')
stats('cummins', R); print('OK', out)
