import sys;sys.path.insert(0,'/home/user/gtb/rf')
from lmkit import *
h=open('/home/user/gtb/rf/orig/petit-jean.html').read()
old_s='  [[1609,420,3.0]].forEach(([x,n,h])=>'; old_e='  anim.water=anim.water||{fallTex:{offset:{y:0}},rings:[],mist:[]};\n'
# Cedar Falls (Arkansas State Parks: 95 ft): a thin white plunge off one end of a huge curved amphitheater of thin, grey, horizontally layered sandstone, overhanging, into a pool at the head of Cedar Creek Canyon; drawn ~2x
F=[{"x0":1700,"n0":482,"e0":745,"x1":1622,"n1":432,"e1":650,"w":22,"wx":4,"R":170,"cols":24,"arc":85,"skew":-60,"taper":0.12,"out":0.14,"box":True,"layers":11,"rock":["#8E887C","#A39C8E","#7D776C","#B3AC9D","#958E80"],"moss":"#6B7F4A"}]
h=add_falls(h,F,[[1640,470,380]],old_s,old_e)
h=R(h,'const VIEWAZ={"all":0.8,"A":0.6};','const VIEWAZ={"all":0.8,"A":-1.0};')
checks(h); open('/home/user/gtb/rf/out/petit-jean/index.html','w').write(h); print('ok')
