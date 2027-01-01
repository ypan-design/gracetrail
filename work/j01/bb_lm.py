import sys;sys.path.insert(0,'/home/user/gtb/rf')
from lmkit import *
h=open('/home/user/gtb/rf/orig/bash-bish-falls.html').read()
old_s='  [[-435,303,2.0]].forEach(([x,n,h])=>'; old_e='  anim.water=anim.water||{fallTex:{offset:{y:0}},rings:[],mist:[]};\n'
# Bash Bish Falls (MA DCR: final drop about 60 ft): Bash Bish Brook splits around a tall pointed grey boulder into two white falls that drop side by side into a deep green pool in a grey rock gorge; drawn ~2x
L=dict(x0=-428,n0=372,x1=-436,n1=300)
F=[{"x0":L['x0'],"n0":L['n0'],"e0":1020,"x1":L['x1'],"n1":L['n1'],"e1":958,"w":40,"wx":3.2,"R":95,"cols":15,"arc":88,"taper":0.35,"out":0.16,"rock":["#6E6F6A","#7D7E78","#5F605B","#8A8B84","#73746E"],"moss":"#4F7A45"}]
EXTRA='''  // the split boulder between the twin falls: tall, pointed, grey, standing at the lip
  {const o=LMFALLS[0],L=Math.hypot(o.x0-o.x1,o.n0-o.n1),ux=(o.x0-o.x1)/L,un=(o.n0-o.n1)/L,bx=o.x0-ux*o.R*0.16,bn=o.n0-un*o.R*0.16,yt=Wv(bx,bn,o.e0).y,yb=Wv(bx,bn,o.e1).y,v=Wv(bx,bn,o.e1);
   const bw=o.w*o.wx*S*0.2;part(world,ico,"#7A7B75",v.x,(yt+yb)/2+0.2,v.z,bw,(yt-yb)*0.62,bw*1.2,1.04);part(world,ico,"#8E8F88",v.x,yt+0.15,v.z,bw*0.6,(yt-yb)*0.28,bw*0.7,1.04);
   part(world,ico,"#686963",v.x+ux*S*20,yb+0.2,v.z-un*S*20,bw*0.9,0.5,bw*0.8,1.04);}
'''
h=add_falls(h,F,[[-420,305,260]],old_s,old_e,EXTRA)
AZ=sys.argv[1] if len(sys.argv)>1 else '0.0'
h=R(h,'const VIEWAZ={"all":0.8,"A":0.6,"B":0.7};','const VIEWAZ={"all":0.8,"A":'+AZ+',"B":'+AZ+'};')
checks(h); open('/home/user/gtb/rf/out/bash-bish-falls/index.html','w').write(h); print('ok')
