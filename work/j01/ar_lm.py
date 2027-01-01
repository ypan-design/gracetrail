import sys,json;sys.path.insert(0,'/home/user/gtb/rf')
from lmkit import *
J=json.dumps
h=open('/home/user/gtb/rf/orig/arethusa-falls.html').read()
old_s='  [[-6342,-218,3.0]].forEach(([x,n,h])=>'; old_e='  anim.water=anim.water||{fallTex:{offset:{y:0}},rings:[],mist:[]};\n'
A,B=[-6690,-118],[-6385,-236]
ROCK=["#8A7E78","#9B8F88","#6F6660","#A89C92","#7D736C"]
ST=[[-0.62,-0.7,0.06,0.12],[-0.3,-0.36,0.09,0.17],[0.0,0.02,0.12,0.22],[0.3,0.38,0.09,0.16],[0.6,0.72,0.06,0.11]]
EXTRA=("  // Arethusa Falls (photos; NH State Parks: about 140 ft): Bemis Brook slides and spreads in white strands down a broad, steep face of pink-grey granite ledges, widening toward the bottom, onto a boulder field; drawn about 3 times life size so it reads on this wide map\n"
 +"  veilFall(%s,%s,{e0:2215,e1:2025,w0:200,w1:460,nr:14,lift:0.6,bs:0.42,seed:7,pool:60,rock:%s,st:%s});\n"%(J(A),J(B),J(ROCK),J(ST))
 +"  {const r=rng(71);for(let i=0;i<16;i++){const x=-6330+(r()-.5)*260,n=-250+(r()-.5)*220,v=G(x,n),s=0.25+r()*0.35;part(world,ico,%s[i%%5],v.x,v.y+s*0.3,v.z,s*1.3,s*0.8,s,1.05);}}\n"%J(ROCK))
h=add_falls(h,[],[[-6500,-190,420],[-6330,-250,200]],old_s,old_e,EXTRA)
AZ=sys.argv[1] if len(sys.argv)>1 else '1.2'
h=R(h,'const VIEWAZ={"all":0.8,"A":0.6,"B":0.7};','const VIEWAZ={"all":0.8,"A":'+AZ+',"B":0.7};')
checks(h); open('/home/user/gtb/rf/out/arethusa-falls/index.html','w').write(h); print('ok')
