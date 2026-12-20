import sys,json,math
_P='/home/user/claude/parks/'
_q=open(_P+'gtb_f18pm.py').read().split("if WH=='kilgore':")[0]
exec(_q)
_G=json.load(open('/mnt/files/gtb/h20ph.json'))
for _k,_v in _G['sph'].items(): _J['sph'][_k]=_v
for _k,_v in _G['pm'].items(): _J['pm'][_k]=_v
SPK.update({'switzer':{'Lower Switzer Falls':['0']}})
if WH=='switzer':
    p=Park('switzer',34.26633,-118.14572)
    S0=(281,-72); LF_=(-2137,-3561); UF=(-2776,-3083); JN=(-2423,-3398)
    R={'A':route_xy(p,S0,(-1484,-465),(-2116,-1446),JN,(-1778,-4261),(-2142,-3770),(-1778,-4261),JN,(-2116,-1446),(-1484,-465),S0)}
    for q in R: Park.smooth_E(R[q],7); p.describe(R[q],q)
    rv=[p.xy(q) for q in p.WID['1071786917']['p']]
    0 and print('river near falls',[(round(a),round(b),round(p.elev(a,b))) for a,b in rv if -4100<b<-2400])
    for nm,q in [('LF',LF_),('UF',UF),('JN',JN)]: print(nm,round(p.elev(*q)))
    if len(sys.argv)>2 and sys.argv[2]=='dry': sys.exit(0)
    G=(-3900,1400,-4900,1100)
    PL=['#CFCAC0','#DAD6CC','#BDB7AB','#C6BFB2']; RU=['#A0623A','#8E5634','#B07548']
    lc=(-2140,-3600); uc=(-2765,-3130)
    CL=KIT2+"""
  // Switzer Falls (photo): a thin ribbon of water sliding down a steep wall of pale gray, almost white rock with a rust-orange streak beside it, into a dark, still pool at the bottom of a narrow gorge with oaks on the rim
"""+LF(lc,70,4,48,dict(e0=2850,e1=2780,nc=15,jit=0.14,taper=0.18,tj=0.5,mf=0.3,L=[[0,1,1.0,PL,30],[0.1,0.9,0.97,RU,10,5],[0.25,1,1.08,PL,22,11]],st=[[0,12,24,26,2]],pool=0.75,pf=0.12,pc='#4F6F68',blocks=8,bs=0.12,bc=PL,moss='#5F7F3C',seed=5,mist=0.15))+"""
  // Upper Switzer Falls (about 50 ft): the same pale rock, a taller, thinner ribbon in a grotto just upstream
"""+LF(uc,70,349,44,dict(e0=3010,e1=2895,nc=15,jit=0.14,taper=0.15,tj=0.5,mf=0.3,L=[[0,1,1.0,PL,30],[0.1,0.9,0.97,RU,10,5],[0.3,1,1.08,PL,22,11]],st=[[0,8,18,40,3]],pool=0.6,pf=0.15,pc='#4F6F68',blocks=6,bs=0.12,bc=PL,moss='#5F7F3C',seed=7,mist=0.12))
    CVS=[CV(lc,76,4,2850,2780),CV(uc,76,349,3010,2895)]
    run('switzer','switzer-falls','Switzer Falls','Switzer Falls on the Arroyo Seco in the Angeles National Forest, above La Cañada Flintridge and Altadena, California',p,R,
     {'A1':(S0[0],S0[1],'A'),'A2':(-2700,-2746,'A'),'A3':(JN[0],JN[1],'A'),'A4':(-2142,-3770,'A')},
     [('A1','A','Switzer Picnic Area','The trail starts at the lower lot of the Switzer Picnic Area, off the Angeles Crest Highway. You need a Forest Adventure Pass to park, and the gate to the lower lot closes in the early evening, around 5 to 6 p.m.'),
      ('A2','A','Switzer Camp ruins','Stone walls and old stoves are what is left of Switzer’s Camp, a trail resort Commodore Perry Switzer started here in 1884. It was one of the most popular mountain resorts in the San Gabriels in the early 1900s and was taken down in the late 1950s.'),
      ('A3','A','Above the falls','The Gabrielino Trail climbs the canyon wall above the falls. Upper Switzer Falls, about 50 feet tall, drops into a grotto below the trail. Stay on the trail here: the edges of the gorge are steep and crumbly.'),
      ('A4','A','Lower Switzer Falls','A side trail drops back to the Arroyo Seco and follows it upstream into the gorge to the foot of Lower Switzer Falls, about 25 feet tall, with a pool below. Going on above the lower falls is a rough scramble, not a trail.')],
     [dict(id='A',name='Switzer Falls via Gabrielino Trail',short='Switzer Falls',official=3.8,unit='round trip',route='Out and back',time='2–2.5 hr',level='Moderate',every=60,desc='Down the Arroyo Seco on the Gabrielino Trail, crossing the creek and passing the ruins of Switzer’s Camp, then up along the canyon wall above the falls and down a side trail into the gorge to the pool below Lower Switzer Falls. Back the same way, mostly uphill. AllTrails lists 3.8 mi.')],
     G,26,1.6,99999,'mixed',[dict(id='as',**p.creek(['1071786917'],G,minor=False,every=60))],CL,CVS,
     cone(lc,(-2142,-3770),200,120,70)+cone(uc,(-2423,-3398),400,140,90)+along(R,'A',60,30),
     [sp('yucca','Chaparral yucca','Hesperoyucca whipplei','#F4EFD8','spike',[4,5,6,7],'The flower people record most here: a ball of sharp gray leaves that sends up one giant stalk of creamy bells, then dies.',700),
      sp('mariposa','Plummer’s mariposa lily','Calochortus plummerae','#D9A6E0','cup',[5,6,7],'Big pink-lavender cups with a fuzzy yellow center. It grows only in Southern California.',600),
      sp('humboldtlily','Humboldt’s lily','Lilium humboldtii','#F08A1E','star',[5,6,7],'Tall stems of nodding orange lilies with dark spots, in shady spots by the creek.',300),
      sp('monkeyflower','Scarlet monkeyflower','Erythranthe cardinalis','#D8262E','tube',[6,7,8,9,10],'Bright red flowers right by the water.',250),
      sp('bushpoppy','Bush poppy','Dendromecon rigida','#F2CF2A','cup',[2,3,4,5],'A shrub covered in bright yellow poppy flowers in spring.',600),
      sp('fuchsia','California fuchsia','Epilobium canum','#E8452A','tube',[7,8,9,10,11],'Red-orange trumpets on rocky slopes from late summer into fall, when hummingbirds need them most.',600)],
     [('squirrel','A',0.1,1,90,'at'),('deer','A',0.3,-1,260,'path'),('snake','A',0.18,-1,60,'at'),('bear','A',0.38,1,420,'at'),('squirrel','A',0.85,-1,90,'at')],
     ['squirrel','deer','bear','snake','woodpecker','steller'],
     dict(squirrel=('Western gray squirrel','The mammal people record most here: silver-gray with a big bushy tail, busy in the oaks.'),deer=('Mule deer','Big ears and a black-tipped tail. Out most at dawn and dusk.'),bear=('American black bear','Bears live in these mountains. Keep food packed away and give them lots of room.'),snake=('Southern Pacific rattlesnake','Watch where you step and where you put your hands on warm rocks. Give it room and it will move off.'),woodpecker=('Acorn woodpecker','Noisy, clown-faced woodpeckers that store acorns in holes they drill in trees.'),steller=('Steller’s jay','A dark blue jay with a black crest, loud around the picnic area.')),
     dict(h2='A waterfall in the Arroyo Seco gorge',p='Switzer Falls is on the Arroyo Seco in the Angeles National Forest, in the San Gabriel Mountains above La Cañada Flintridge and Altadena. From the Switzer Picnic Area, the Gabrielino Trail follows the creek down a shady canyon of oaks and alders, past the ruins of an old trail resort, to a gorge with two waterfalls. Click anything on the trail for a quick note.',numbers='Lettered stops belong to the one trail on this map: A4 is the lower falls.',wild_h='Wildlife along the Arroyo Seco',note='The Switzer Picnic Site is in the Angeles National Forest and needs a Forest Adventure Pass. The area closed after the 2025 Eaton Fire and reopened in April 2025; check the Angeles National Forest alerts before you go. Flash floods can come down the canyon after storms.'+NOTE),
     {'A':[('Angeles National Forest alerts · USDA Forest Service','https://www.fs.usda.gov/r05/angeles/alerts'),('Switzer Falls via Gabrielino Trail · AllTrails',AT+'california/switzer-falls-via-gabrielino-trail')]},
     {'all':0.0,'A':0.0},
     'Switzer Falls in the Angeles National Forest, California: the Gabrielino Trail from the Switzer Picnic Area past Switzer’s Camp to the falls as an interactive 3D map with stops, wildlife and wildflowers.',
     pal={"ground":"#E6E0CF","groundN":"#DCD4C0","rock":"#CDC6B6","rockDeep":"#B3AB9A","ridge":"#EFEADD","oak":"#5E7A4A","shrub":"#8E9A6E"})
    ground('switzer-falls'); tune('switzer-falls',{'A':3.0},[[lc[0],lc[1],120],[uc[0],uc[1],120]])
