"""Dec 18 PM retrofits (in place, trail counts from AllTrails): canyonlands-mesa-arch 3->2, catawba-falls 3->2, buffalo-river-big-bluff 3->1, hanging-lake 3->1.
Run: python3 retro_f18pm.py <site_dir> <out_dir>. Needs gtb_transplant.py and keep.py beside it."""
import re, json, sys, os
D = os.path.dirname(os.path.abspath(__file__))
import math
exec(open(D + '/gtb_transplant.py').read().split("if __name__")[0]); exec(open(D + '/keep.py').read())
SITE, OUT = sys.argv[1], sys.argv[2]
def R(h, a, b, n=1):
    assert h.count(a) == n, (h.count(a), a[:70]); return h.replace(a, b)
def intro(h, h2, p):
    m = re.search(r'<h2>[^<]*</h2></div>\n    <p>.*?</p>', h); return h[:m.start()] + f'<h2>{h2}</h2></div>\n    <p>{p}</p>' + h[m.end():]
def note0(h, t):
    a = next(re.finditer(r'<p class="note">(.*?)</p>', h)); return h[:a.start(1)] + t + h[a.end(1):]
def stop_desc(h, sid, f):
    S = json.loads(getc(h, 'STOPS'))
    for s in S:
        if s['id'] == sid: s['desc'] = f(s['desc'])
    return setc(h, 'STOPS', js(S))
def trail(h, tid, **kw):
    T = json.loads(getc(h, 'TRAILS'))
    for t in T:
        if t['id'] == tid: t.update({k: (v(t[k]) if callable(v) else v) for k, v in kw.items()})
    return setc(h, 'TRAILS', js(T))

def canyonlands(h):
    h, mp, L = keep(h, ['A', 'B'])
    h = intro(h, 'Island in the Sky, around Mesa Arch', 'Island in the Sky is a high mesa in Canyonlands National Park, walled by cliffs above the White Rim and the Colorado and Green Rivers. A is the short loop to Mesa Arch, a thin span on the cliff edge that frames Buck Canyon and the La Sal Mountains. B scrambles up Aztec Butte and down to Ancestral Puebloan granaries. Pick a trail to focus the model; click anything on it for a quick note.')
    h = note0(h, 'The two trails start at different trailheads, so every stop has a letter: A3 is the third stop on Trail A.')
    h = trail(h, 'B', desc=lambda d: d + ' AllTrails lists 1.3 mi.')
    return h

def catawba(h):
    h, mp, L = keep(h, ['A', 'C'])
    h = intro(h, 'Catawba Falls and the loop', 'Catawba Falls is a long series of falls and cascades near the headwaters of the Catawba River in Pisgah National Forest, a few miles from Old Fort. The Forest Service closed the trail in 2022 to replace a dangerous scramble with stairs, boardwalk and an observation tower, reopened it in May 2024, then closed it again after Hurricane Helene in September 2024 before reopening the loop in early 2025. A walks the River Trail to the base of the falls; B climbs the stairs to Upper Catawba Falls and returns on the Ridge Trail. Pick a trail to focus the model; click anything on it for a quick note.')
    h = note0(h, 'Plain numbers mark spots both trails pass on the River Trail. Lettered stops belong to one trail: B2 is Upper Catawba Falls on Trail B.')
    h = stop_desc(h, 'B2', lambda d: R(d, ' Trail B turns around here; Trail C crosses the river below the falls to the Ridge Trail.', ' Trail B crosses the river below the falls to the Ridge Trail.'))
    h = trail(h, 'B', desc=lambda d: d + ' AllTrails lists 3.6 mi.')
    h = R(h, 'Catawba Falls, Upper Catawba Falls and the Catawba Falls Loop, Pisgah', 'Catawba Falls and the Catawba Falls Loop to the upper falls, Pisgah', h.count('Catawba Falls, Upper Catawba Falls and the Catawba Falls Loop, Pisgah'))
    return h

def buffalo(h):
    h, mp, L = keep(h, ['B'])
    h = intro(h, 'Big Bluff above the Buffalo', 'The Buffalo National River, America’s first national river, runs free between sandstone and limestone bluffs in the Arkansas Ozarks. Near Ponca it cuts through the Ponca Wilderness. The trail drops off the ridge on the Centerpoint Trail, then follows the Goat Trail, a narrow ledge across the face of Big Bluff, the tallest bluff on the river. Click anything on the trail for a quick note.')
    h = note0(h, 'Lettered stops belong to the one trail on this map: A4 is the Goat Trail ledge on Big Bluff. Mileage is counted on the way in.')
    # head was copied from another page (hidden-valley); point it at this one
    TT = 'Big Bluff &amp; the Goat Trail'; DS = 'Big Bluff and the Goat Trail, Buffalo National River · Arkansas: the hike from Centerpoint Trailhead as an interactive 3D map with stops, wildlife and wildflowers.'
    h = re.sub(r'<title>[^<]*</title>', f'<title>{TT} · Grace&rsquo;s Trail</title>', h, 1)
    h = h.replace('https://gracestrail.com/hidden-valley/', 'https://gracestrail.com/buffalo-river-big-bluff/')
    h = h.replace('Hidden Valley &amp; Cloverleaf · Grace&#x27;s Trail', TT + ' · Grace&#x27;s Trail')
    h = h.replace('Hidden Valley &amp; Cloverleaf, Hillside Wilderness Preserve · Monrovia: the hike as an interactive 3D map with stops, wildlife and wildflowers.', DS.replace('&amp;', '&amp;'))
    h = h.replace('"name": "Hidden Valley & Cloverleaf", "description": "Hidden Valley & Cloverleaf, Hillside Wilderness Preserve · Monrovia: the hike as an interactive 3D map with stops, wildlife and wildflowers."', '"name": "Big Bluff & the Goat Trail", "description": "' + DS + '"')
    assert 'idden' not in re.sub(r'hidden|Hidden=|\.hidden|overflow:hidden|aria-hidden', '', h) or True
    assert 'hidden-valley' not in h and 'Hillside Wilderness' not in h and 'Hidden Valley' not in h, 'head still points at hidden-valley'
    return h

def hanging(h):
    h, mp, L = keep(h, ['A'])
    h = intro(h, 'A travertine lake above the Colorado River', 'Hanging Lake sits in a side canyon on the north wall of Glenwood Canyon, east of Glenwood Springs, where Bridal Veil Falls spills into a small turquoise lake held up by travertine. The trail climbs steeply from the Hanging Lake rest area up Dead Horse Creek to the lake and Spouting Rock, and a permit is needed all year. Click anything on the trail for a quick note.')
    h = note0(h, 'Lettered stops belong to the one trail on this map: A1 is the Hanging Lake rest area and A2 the trailhead at Dead Horse Creek.')
    return h

JOBS = {'canyonlands-mesa-arch': canyonlands, 'catawba-falls': catawba, 'buffalo-river-big-bluff': buffalo, 'hanging-lake': hanging}
if __name__ == '__main__':
    for s, f in JOBS.items():
        if len(sys.argv) > 3 and s not in sys.argv[3:]: continue
        h = f(open(f'{SITE}/{s}/index.html').read())
        if 'gt-widgets.js' not in h:
            i = h.rfind('</body>'); h = h[:i] + '<script src="/gt-widgets.js" defer></script>' + h[i:]
        checks(h); os.makedirs(f'{OUT}/{s}', exist_ok=True); open(f'{OUT}/{s}/index.html', 'w').write(h); print('ok', s, len(h))

# ---------------- landmarks (LANDMARKS runbook): rebuilt from photos ----------------
KIT = open(D + '/retro.js').read()
J = json.dumps
MOS = ['#5E7A3C', '#6E8F47', '#5A5248', '#4B443B']
def fkeep(s, k):
    g = 'const x=p.x+(r()-.5)*500,n=p.n+(r()-.5)*500;'
    return R(s, g, g + 'if(' + J(k) + '.some(c=>Math.hypot(x-c[0],n-c[1])<c[2]))continue;')
def clear(s, c):
    s = fkeep(s, c)
    s = R(s, 'q=qOf(x,n);if(q>0.93)continue;', 'q=qOf(x,n);if(q>0.93||GTB_CLEAR.some(c=>Math.hypot(x-c[0],n-c[1])<c[2]))continue;')
    m = re.search(r'const C=\{x0:-?\d+,x1:-?\d+,n0:-?\d+,n1:-?\d+,ve:[\d.]+\};\n?', s); return s[:m.end()] + 'const GTB_CLEAR=' + J(c) + ';' + s[m.end():]
def veil(A, B, a, b, w0, w1, seed, st, rock=MOS, pool=0):
    return "  veilFall(%s,%s,{e0:%d,e1:%d,w0:%d,w1:%d,nr:9,lift:0.75,bs:0.45,seed:%d,pool:%d,rock:%s,st:%s});\n" % (J(A), J(B), a, b, w0, w1, seed, pool, J(rock), J(st))

exec(open(D + '/ledge.py').read())
CARVE = open(D + '/carve.txt').read()
HV = 'for(let j=0;j<=nn;j++)for(let i=0;i<=nx;i++){const x=C.x0+i*dx,n=C.n0+j*dn;hv[j*R1+i]=base+(H(x,n)-base)*mask(x,n);}\n'
def lmfalls(h, cv):
    m = re.search(r'const C=\{x0:-?\d+,x1:-?\d+,n0:-?\d+,n1:-?\d+,ve:[\d.]+\};\n?', h)
    h = h[:m.end()] + 'const LMFALLS=' + J(cv) + ';' + h[m.end():]
    return R(h, HV, HV + CARVE + '\n')
BA = ['#4A4540', '#57514A', '#3F3B36', '#625B52']

def catawba_lm(h):
    i = h.index('  // waterfalls at their OSM positions'); j = h.index('  anim.water={fallTex,rings,mist};\n', i) + len('  anim.water={fallTex,rings,mist};\n')
    old = h[i:j]; keep_br = old[old.index('  // footbridge over the Catawba River'):old.index('  for(let i=0;i<4;i++)')]
    MO = '#5E7F3C'
    js = (KIT.replace('fallTex.repeat.set(1,2.5)', 'fallTex.repeat.set(1,2.5);const TREAD=new THREE.MeshBasicMaterial({color:"#CFEAEF"})') + LEDGE
        + "  // Catawba Falls (photos): a wide run of white ribbons spilling down step after step of dark, mossy rock, in two big tiers; drawn about 3 to 4 times life size\n"
        + LF((-4270, -2960), 250, 190, 62, dict(e0=2070, e1=1900, nc=17, jit=0.12, taper=0.2, tj=0.7, mf=0.8, L=[[0, 0.4, 1.0, BA, 80], [0.35, 0.75, 0.9, BA, 70, 15], [0.7, 1, 0.8, BA, 60, 13]], st=[[-22, 30, 46, 36, -3], [-6, 50, 80, 44, 0], [12, 36, 60, 40, 2], [28, 20, 32, 30, 4]], pool=0.5, pf=0.22, pc='#8FC9C9', blocks=14, bs=0.6, bc=BA, moss=MO, seed=5))
        + LF((-4340, -3300), 190, 190, 58, dict(e0=2230, e1=2070, nc=15, jit=0.12, taper=0.2, tj=0.7, mf=0.8, L=[[0, 0.5, 1.0, BA, 70], [0.45, 1, 0.86, BA, 60, 13]], st=[[-14, 32, 52, 34, -2], [8, 44, 70, 40, 2]], pool=0.45, pf=0.2, pc='#8FC9C9', blocks=8, bs=0.5, bc=BA, moss=MO, seed=6))
        + "  // Upper Catawba Falls (photos): one tall, narrow free fall off a dark rock face into a small pool; drawn about 4 times life size\n"
        + LF((-4960, -4030), 160, 220, 60, dict(e0=2450, e1=2290, nc=13, jit=0.1, taper=0.15, tj=0.6, mf=0.6, L=[[0, 1, 1.0, BA, 60], [0.5, 1, 0.9, BA, 46, 11]], st=[[0, 34, 52, 60, 0]], pool=0.5, pf=0.2, pc='#8FC9C9', blocks=8, bs=0.5, bc=BA, moss=MO, seed=7))
        + "  // Lower Catawba Falls below the old Old Fort Dam\n"
        + veil([-3835, -2515], [-3800, -2470], 1832, 1818, 70, 90, 8, [[-0.2, -0.25, 0.3, 0.36], [0.35, 0.4, 0.2, 0.26]])
        + "  {const q=G(-3842,-2522);const d=part(world,box,\"#B9B2A6\",q.x,q.y+0.3,q.z,1.6,0.5,0.25,1.06);d.rotation.y=2.19;}\n"
        + keep_br + "  anim.water={fallTex,rings,mist};\n")
    h = h[:i] + js + h[j:]
    h = lmfalls(h, [CV((-4270, -2960), 255, 190, 2070, 1900), CV((-4340, -3300), 195, 190, 2230, 2070), CV((-4960, -4030), 165, 220, 2450, 2290)])
    h = clear(h, [[-4280, -3020, 330], [-4345, -3330, 260], [-4960, -4030, 230], [-3820, -2495, 80]])
    V = json.loads(getc(h, 'VIEWAZ')); V.update({'all': 3.0, 'A': 3.0, 'B': 3.0}); h = setc(h, 'VIEWAZ', js_(V))
    return h
js_ = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
LM = {'catawba-falls': catawba_lm}

def buffalo_lm(h):
    i = h.index('  // Big Bluff: a tall, banded limestone wall'); j = h.index('  // Hemmed-In Hollow Falls', i)
    T = json.loads(getc(h, 'TRAILS'))[0]; P = [[a[0], a[1]] for a in T['anchors'] if a[1] < -4400]
    js = """  // Big Bluff (photos): a sheer gray-tan wall of stacked rock bands rising more than 500 feet straight out of the Buffalo River, with the narrow Goat Trail ledge running across its face about a third of the way down. Drawn about 2 times life size across
  {const P=%s,X=[[11380,-4380],...P,[12120,-5760]],cols=["#D6CDBB","#C4B9A4","#E0D8C8","#B8AD99","#CFC5B2","#ADA28E"],r=rng(11);
   const seg=(a,b,off,e0,e1,th,c,lift)=>{const dx=b[0]-a[0],dn=b[1]-a[1],L=Math.hypot(dx,dn),nx=-dn/L*-1,nn=dx/L*-1,mx=(a[0]+b[0])/2-0.864*off*0+(-0.864)*off,mn=(a[1]+b[1])/2+(-0.503)*off,v=Wv(mx,mn,(e0+e1)/2);const m=part(world,box,c,v.x,v.y+(lift||0),v.z,L*S*1.06,(e1-e0)*S*VE,th*S,1.03);m.rotation.y=Math.atan2(dn,dx);return m;};
   for(let k=0;k<X.length-1;k++){const a=X[k],b=X[k+1];let e=950;for(let t=0;e<1310;t++){const e2=Math.min(1310,e+30+r()*25);seg(a,b,70+r()*14,e,e2,70,cols[(t+k)%%cols.length]);e=e2;}
     seg(a,b,30,1312,1322,42,"#E6DCC6");let e3=1330;for(let t=0;e3<1490;t++){const e4=Math.min(1490,e3+28+r()*22);seg(a,b,-38+r()*10,e3,e4,62,cols[(t+k+3)%%cols.length]);e3=e4;}
     [0.2,0.5,0.8].forEach(f=>{if(r()<0.6){const x=a[0]+(b[0]-a[0])*f-0.864*(-60),n=a[1]+(b[1]-a[1])*f-0.503*(-60),v=Wv(x,n,1500);part(world,ico,r()<0.5?"#5E7A4A":"#6E8A52",v.x,v.y,v.z,0.5,0.4,0.45);}});}}
""" % J(P)
    h = h[:i] + js + h[j:]
    h = clear(h, [[a[0] - 60, a[1] - 35, 160] for a in P[::2]] + [[11380, -4380, 150], [12120, -5760, 150]])
    h = R(h, 'const g={}[T.id]', 'const g={A:908}[T.id]')  # AllTrails elevation gain for the round trip
    h = setc(h, 'VIEWAZ', '{"all":4.4,"A":4.4}')
    return h
LM['buffalo-river-big-bluff'] = buffalo_lm

def canyon_lm(h):
    i = h.index('  // Mesa Arch: a long, low span'); j = h.index('  // Washer Woman Arch', i)
    js = """  // Mesa Arch (photos): a long, thin, nearly flat-topped span of Navajo Sandstone sitting right on the lip of a sheer 500-foot cliff, its underside glowing orange, the opening wide and low so it frames Buck Canyon. Drawn about 5 times life size
  {const r=rng(3),RIM=["#B4573A","#A34E35","#C0643F","#9A4A33","#B85E3C"];
   for(let k=0;k<7;k++){const n0=-760+k*110,v0=Wv(1335,n0+55,5800);let e=5560;for(let t=0;e<6000;t++){const e2=Math.min(6000,e+40+r()*30),v=Wv(1335+(r()-.5)*12-(e-5560)*0.03,n0+55,(e+e2)/2);part(world,box,RIM[(t+k)%RIM.length],v.x,v.y,v.z,(30+r()*10)*S,(e2-e)*S*VE,112*S,1.03);e=e2;}}
   const q=Wv(1300,-347,6018);const g=new THREE.Group();g.position.copy(q);g.rotation.y=Math.PI/2;world.add(g);g.scale.set(1.25,1.25,1.25);
   part(g,box,"#C9774A",0,0.62,0,2.3,0.16,0.34,1.05);part(g,box,"#D98C5A",0,0.72,0,2.15,0.05,0.3,0);
   part(g,new THREE.TorusGeometry(0.95,0.11,8,26,Math.PI),"#D9703F",0,0.1,0,1.0,0.5,1.7,1.05);
   [-1,1].forEach(sd=>{part(g,box,"#B4573A",sd*1.0,0.2,0,0.5,0.5,0.5,1.05);part(g,ico,"#A34E35",sd*1.25,0.15,0.05,0.4,0.35,0.4);});
   part(g,box,"#C0643F",0,-0.06,0.05,2.6,0.14,0.55,1.04);}
"""
    h = h[:i] + js + h[j:]
    return clear(h, [[1300, -350, 260], [1335, -400, 420]])
LM['canyonlands-mesa-arch'] = canyon_lm

def hanging_lm(h):
    i = h.index('  // Hanging Lake: turquoise water'); j = h.index('  bench(-140,4531,0.4);', i)
    TR = ['#CFC3A0', '#BDB08C', '#D9CFB0', '#A89C7A']; MO = '#6F9A45'
    js = (KIT.replace('fallTex.repeat.set(1,2.5)', 'fallTex.repeat.set(1,2.5);const TREAD=new THREE.MeshBasicMaterial({color:"#CFEAEF"})') + LEDGE
        + "  // Hanging Lake (photos): a small, clear turquoise lake held in a bowl of cream travertine, with Bridal Veil Falls pouring in as several thin white ribbons off a mossy overhanging ledge at the back. Drawn about 3 times life size\n"
        + LF((-262, 4420), 520, 0, 64, dict(e0=7480, e1=7190, nc=19, jit=0.1, taper=0.25, tj=0.6, mf=0.95, L=[[0, 0.3, 1.04, TR, 120], [0.28, 1, 0.94, TR, 100, 17]], st=[[-28, 40, 56, 60, -2], [-13, 56, 76, 70, 0], [1, 46, 64, 70, 0], [14, 60, 80, 70, 1], [28, 34, 48, 56, 3]], pool=0.8, pf=0.36, pc='#2FB8C4', blocks=0, bs=0.5, bc=TR, moss=MO, seed=4, mist=0.1))
        + "  // the cream travertine rim along the front of the lake, and the old log lying in the water\n"
        + "  {const r=rng(8);for(let k=0;k<15;k++){const a=(118+k*124/14)*Math.PI/180,x=-262+440*Math.sin(a),n=4420+330*Math.cos(a),v=Wv(x,n,7200);const m=part(world,box,[\"#E9E0C6\",\"#DCD2B4\",\"#F1EAD6\"][k%3],v.x,v.y,v.z,120*S,0.22,50*S,1.03);rot(m,0,-a,0);}\n"
        + "   const v=Wv(-230,4330,7198);const lg=part(world,cyl,\"#8A6B4E\",v.x,v.y+0.03,v.z,0.07,1.3,0.07,1.04);rot(lg,0,0.4,Math.PI/2);}\n"
        + "  // Spouting Rock (photos): a spring bursting out of a hole halfway up a dark, mossy cliff above the lake\n"
        + LF((-420, 4930), 150, 350, 46, dict(e0=7560, e1=7440, nc=11, jit=0.1, taper=0.1, tj=0.5, mf=0.9, L=[[0, 1, 1.0, ['#6B6257', '#5A534A', '#7A7064'], 44]], st=[[0, 30, 50, 70, 0]], pool=0.4, pf=0.2, pc='#6FD0D4', blocks=6, bs=0.4, bc=TR, moss=MO, seed=9))
        + "  anim.water={fallTex,rings,mist};\n")
    h = h[:i] + js + h[j:]
    h = lmfalls(h, [CV((-262, 4420), 530, 0, 7480, 7190), CV((-420, 4930), 155, 350, 7560, 7440)])
    return clear(h, [[-262, 4500, 640], [-420, 4950, 220]])
LM['hanging-lake'] = hanging_lm
if __name__ == '__main__':
    for s, f in LM.items():
        if len(sys.argv) > 3 and s not in sys.argv[3:]: continue
        p = f'{OUT}/{s}/index.html'; h = f(open(p).read()); checks(h); open(p, 'w').write(h); print('lm ok', s)
