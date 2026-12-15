import re,json,sys
KIT=open('retro.js').read()
W=',rings,mist}'
DARK=['#5A5248','#6B6154','#4B443B','#756A5B']; MOS=['#5E7A3C','#6E8F47','#5A5248','#4B443B']
SAND=['#9A8468','#8A7459','#AA9576','#7C674F']
J=json.dumps
def rep(s,a,b,n=1):
    assert s.count(a)==n,(s.count(a),a[:70]); return s.replace(a,b)
def clear(s,c):
    s=rep(s,'q=qOf(x,n);if(q>0.93)continue;','q=qOf(x,n);if(q>0.93||GTB_CLEAR.some(c=>Math.hypot(x-c[0],n-c[1])<c[2]))continue;')
    m=re.search(r'const C=\{x0:-?\d+,x1:-?\d+,n0:-?\d+,n1:-?\d+,ve:[\d.]+\};\n',s); return s[:m.end()]+'const GTB_CLEAR='+J(c)+';\n'+s[m.end():]
END='  anim.water=anim.water||{fallTex:{offset:{y:0}},rings:[],mist:[]};\n'
def cascades(s):
    i=s.index('  [[2012,1941,2.2]].forEach('); j=s.index(END,i)
    js=KIT+"  // Cascades Falls (photos): 66 feet, one broad sheet fanning over a dark stepped cliff into a round pool\n  veilFall([2312,2212],[2262,2070],{e0:2960,e1:2852,w0:95,w1:230,nr:9,lift:0.85,bs:0.5,pool:120,rock:%s,st:[[-0.3,-0.45,0.3,0.36],[0.28,0.4,0.28,0.4],[0.0,0.0,0.12,0.16]]});\n  anim.water={fallTex,rings,mist};\n"%J(DARK)
    return clear(s[:i]+js+s[j:],[[2280,2130,330],[2235,1990,200]])
def crabtree(s):
    i=s.index('  [[971,1200,1.6],[1299,196,2.4]'); j=s.index(END,i)
    v=lambda A,B,a,b,w0,w1,seed,st:"  veilFall(%s,%s,{e0:%d,e1:%d,w0:%d,w1:%d,nr:9,lift:0.75,bs:0.45,seed:%d,rock:%s,st:%s});\n"%(J(A),J(B),a,b,w0,w1,seed,J(MOS),J(st))
    js=KIT+"  // Crabtree Falls (photos): a long white cascade that keeps sliding down mossy rock, one drop after another\n"+v([1392,-150],[1345,30],2125,2058,50,75,4,[[-0.1,0.1,0.34,0.4]])+v([1335,60],[1302,270],2075,1950,60,110,5,[[-0.35,-0.5,0.26,0.3],[0.35,0.4,0.24,0.34]])+v([1302,300],[1312,545],1955,1795,70,120,6,[[0.1,-0.25,0.36,0.34],[0.45,0.62,0.12,0.2]])+v([1330,580],[1370,760],1790,1735,50,70,7,[[0,0.1,0.36,0.4]])+"  anim.water={fallTex,rings,mist};\n"
    s=s[:i]+js+s[j:]; s=rep(s,'"id":"A2","trails":["A"],"x":971,"n":1200','"id":"A2","trails":["A"],"x":1291,"n":933')
    s=rep(s,'const PHOTOS={"stop":{}','const PHOTOS={"stop":{"A1":[{"f":"../photos/pl_crabtreeva_falls_3.jpg","by":"Famartin","lic":"CC BY-SA 4.0","src":"https://commons.wikimedia.org/wiki/File:2016-05-27_13_21_28_Trailhead_for_the_Crabtree_Falls_Trail_in_the_section_of_the_George_Washington_and_Jefferson_National_Forests_within_Nelson_County,_Virginia.jpg","t":"Crabtree Falls trailhead"}]}')
    return clear(s,[[1370,-60,130],[1318,160,150],[1307,420,160],[1350,670,120],[2160,-2110,90]])

def cumberland(s):
    i=s.index('  {const q=G(-76,151);'); j=s.index('  house(1709,261',i)
    js=KIT+"  // Cumberland Falls (photos): a 125-foot-wide curtain dropping straight off a sandstone ledge, with big blocks on the banks\n  curtainFall([-40,70],[-50,125],{w:265,e0:868,e1:797,n:17,bow:16,river:170,pool:75,rock:%s,blocks:16,st:[[0,0,0,0.99,0.96]]});\n  // Eagle Falls (44 feet): a thin ribbon off an overhanging ledge into a side-creek pool\n  veilFall([333,2062],[342,1968],{e0:860,e1:770,w0:60,w1:80,nr:8,lift:0.8,bs:0.5,pool:45,seed:9,rock:%s,st:[[0,0,0.3,0.42]]});\n  anim.water={fallTex,rings,mist};\n"%(J(SAND),J(SAND))
    return clear(s[:i]+js+s[j:],[[-50,110,260],[-70,290,190],[338,2010,130]])
def burney(s):
    i=s.index('  // Burney Falls: a wide curtain'); j=s.index('  anim.water={fallTex,rings,mist};\n',i)
    st=[[-0.2,-0.3,0,0.06,0.1],[0.14,0.14,0,0.09,0.13]]+[[u,u*1.02,f-0.06,0.02,0.04] for u,f in ((-0.95,0.5),(-0.86,0.42),(-0.77,0.48),(-0.68,0.36),(-0.59,0.44),(-0.5,0.4),(-0.41,0.5),(-0.07,0.45),(0.0,0.55),(0.32,0.4),(0.41,0.5),(0.5,0.38),(0.59,0.46),(0.68,0.4),(0.77,0.5),(0.86,0.44),(0.95,0.55))]
    js=KIT+"  // Burney Falls (photos): two big plumes over the rim and dozens of springs pouring straight out of the mossy cliff\n  curtainFall([-318,-112],[-258,22],{w:330,e0:2950,e1:2799,n:19,bow:-34,pool:95,rock:%s,cap:\"#5E8A46\",st:%s});\n"%(J(['#4E5A3A','#5F7F3C','#4A443B','#5A5248','#6E8F47']),J(st))
    s=s[:i]+js+s[j:]; return clear(s,[[-290,-50,230],[-240,70,130]])
FN={'cascades-pembroke':cascades,'crabtree-falls':crabtree,'cumberland-falls':cumberland,'burney-falls':burney}
