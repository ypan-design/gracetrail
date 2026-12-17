import sys; sys.argv=['x','none']
_P='/home/user/claude/parks/'
exec(open(_P+'gtb_e17.py').read())
exec(open(_P+'gtb_transplant.py').read())
SRC=f'{SITE}/camels-hump/index.html'; old=open(SRC).read()
p=Park('camelshump',44.3196,-72.8862)
TA=(11713,-1406); M0=(9497,-1217); DJ=(4527,-3573); WG=(985,-5832); S=(-30,-13); HC=(176,836); BU=(-5589,-5307); LO=(-8512,-7519)
OA=json.loads(getc(old,'TRAILS'))
R={'A':route_xy(p,TA,(11497,-3053),TA),'B':route_xy(p,BU,HC,S,HC,BU),'C':route_xy(p,M0,DJ,HC,S,HC,M0),
   'D':route_xy(p,M0,DJ,WG,S,HC,DJ,M0),'E':route_xy(p,LO,(820,-6574),WG,S,HC,BU,(-5515,-5287),(-5163,-5744),LO)}
for k in R: p.describe(R[k],k)
for k in 'BCDE': Park.smooth_E(R[k],5)
OS=json.loads(getc(old,'STOPS')); d={s['name']:s['desc'] for s in OS}
names=[('1','CD','Monroe trailhead',d['Monroe trailhead']),('2','CD','Dean Trail junction',d['Dean Trail junction']),
 ('3','DE','Wind Gap','A low saddle where the Dean Trail and the Forest City side meet the Long Trail. From here the Long Trail climbs north to the summit, about a mile and a half of steep, rocky trail with some rock scrambles.'),
 ('4','BCDE','Camel’s Hump summit',d['Camel’s Hump summit']),('5','BCDE','Hut Clearing',d['Hut Clearing']),
 ('A1','A','Camel’s Hump View Trail start',d['Camel’s Hump View Trail start']),('A2','A','Benches and mountain views',d['Benches and mountain views']),
 ('6','BE','Burrows trailhead','The upper lot at the end of Camel’s Hump Road in Huntington, on the west side. It fills up early. If it’s full, use the lower lot. Please don’t park along the narrow road, because the town may ticket or tow.'),
 ('E1','E','Forest City lower lot','A dirt pull-off about 0.7 mile below the upper lot. The Forest City Trail starts here on an old logging road and crosses Brush Brook.'),
 ('E2','E','Montclair Glen Lodge','A Long Trail shelter near the top of the Forest City Trail, 2.2 miles in. Turn left (north) here and follow the white blazes.')]
ST={'1':(*M0,'CD'),'2':(*DJ,'CD'),'3':(*WG,'DE'),'4':(*S,'BCDE'),'5':(*HC,'BCDE'),'A1':(*TA,'A'),'A2':(11497,-3053,'A'),'6':(*BU,'BE'),'E1':(*LO,'E'),'E2':(820,-6560,'E')}
TR=[OA[0],
 dict(id='B',name='Burrows Trail to the summit',short='Burrows Trail',official=4.8,unit='round trip',route='Out and back',time='4–5 hr',level='Difficult',desc='The popular way up from the west side in Huntington. The Burrows Trail climbs 2.1 miles to the Hut Clearing, then the Long Trail goes 0.3 mile south over open rock to the summit. Back the same way. About 2,400 feet of climbing.'),
 OA[1],OA[2],
 dict(id='E',name='Forest City, Long Trail and Burrows loop',short='Forest City loop',official=7.6,unit='loop',route='Loop',time='6–7 hr',level='Difficult',desc='Up the Forest City Trail, north on the Long Trail past Wind Gap to the summit, and down the Burrows Trail, starting from the lower lot in Huntington. About 2,460 feet of climbing, with rock scrambles near the top.')]
TR[2]['id']='C'; TR[3]['id']='D'; TR[3]['desc']='Monroe Trail 1.3 miles, Dean Trail 1.0 mile to Wind Gap, the Long Trail north 1.5 miles to the summit and on 0.3 mile to the Hut Clearing, then the Monroe Trail 3.1 miles down. About 3,100 feet of climbing.'
keepA=TR[0]['anchors']
for t in TR: t.pop('anchors',None); t['every']=170 if t['id']!='A' else 100
photos=lambda s:dict(animal={},flower={}); SPK['camelshump']={}
G=(-11500,15200,-11000,4500); SITE_=SITE; 
GMC='https://greenmountainclub.org/'
run('camelshump','_ch','Camel’s Hump','Camel’s Hump',p,R,ST,names,TR,G,150,1.4,99999,'conifer',[],'',(),(),
 [sp('x1','X','X','#fff','cup',[5],'x')],[('moose','B',0.2,1,400,'at')],['moose'],{},dict(h2='x',p='x',numbers='x',wild_h='x',note='x'),
 {'A':[('Camel’s Hump View Trail · Green Mountain Club',GMC+'?p=21355')],'B':[('Burrows Trail · Green Mountain Club',GMC+'hikes/burrows-trail/')],'C':[('Camel’s Hump area · Green Mountain Club',GMC+'region/camels-hump-area/')],'D':[('Monroe and Dean Trails · Green Mountain Club',GMC+'hikes/monroe-and-dean-trails/')],'E':[('Forest City, Long Trail and Burrows loop · Green Mountain Club',GMC+'hikes/forest-city-long-trail-and-burrows-trail-loop/')]},
 {'all':0.9,'A':0.8,'B':-0.9,'C':0.9,'D':0.7,'E':-0.7},'x')
new=open(f'{SITE}/_ch/index.html').read()
h=transplant(old,new,{'A':'A','B':'C','C':'D'})
h=setc(h,'FLORA',json.dumps({'A':['chlabtea'],**{k:['chsandwort','chbilberry','chlabtea','chcranberry'] for k in 'BCDE'}}))
h=remap_photos(h,OS,json.loads(getc(h,'STOPS'))); h=noscript(h)
m=re.search(r'<h2>Vermont’s resting lion</h2></div>\n    <p>.*?</p>',h); assert m
h=h[:m.start()]+'<h2>Vermont’s resting lion</h2></div>\n    <p>Camel’s Hump, 4,083 feet, is one of Vermont’s highest mountains, with the Long Trail running over its rocky alpine top. Samuel de Champlain called it the resting lion in 1609. There are trails on both sides. From Duxbury on the east, A is the short, accessible View Trail, C climbs the Monroe Trail, and D loops over Wind Gap. From Huntington on the west, B climbs the Burrows Trail and E loops up the Forest City Trail. The Green Mountain Club takes care of these trails. Pick one to focus the model; click anything on it for a quick note.</p>'+h[m.end():]
a='Plain numbers mark spots both summit hikes pass, like the trailhead and the summit. Lettered stops are on one trail only: C1 is a stop on Trail C.'; assert h.count(a)==1
h=h.replace(a,'Plain numbers mark spots more than one hike passes, like the trailheads and the summit. Lettered stops are on one trail only: E2 is a stop on Trail E.')
a='Camel’s Hump State Park, Duxbury, VT. Camel’s Hump Road is not plowed in winter; park at the winter lot.'; assert h.count(a)==1
h=h.replace(a,'Camel’s Hump State Park, Duxbury and Huntington, VT. There are two Camel’s Hump Roads, one on each side of the mountain, so check which trailhead you want. On the Duxbury side the road is not plowed in winter; park at the winter lot.')
import shutil; shutil.rmtree(f'{SITE}/_ch')
for k in ('/* gt-roam v1','/* gt-ground v1','gt-widgets.js'): assert h.count(k)==1,k
assert 'dim.visible=!on' not in h and 'Green Mountain Club’s loop' not in h
h=h.replace('Camel’s Hump View Trail, the Monroe Trail and the Monroe and Dean Trails loop, Camel’s Hump State Park · Duxbury, Vermont','Camel’s Hump View Trail, the Monroe and Burrows trails and two summit loops, Camel’s Hump State Park · Duxbury and Huntington, Vermont')
open(SRC,'w').write(h); js_=re.findall(r'<script>(.*?)</script>',h,re.S); open('/tmp/c.js','w').write('\n'.join(js_)); print(subprocess.run(['node','--check','/tmp/c.js'],capture_output=True,text=True))
print([ (t['id'],t['official']) for t in json.loads(getc(h,'TRAILS'))],getc(h,'ORDER')); print(re.findall(r'<meta name="description"[^>]*>',h))
