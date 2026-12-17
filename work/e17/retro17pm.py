"""Dec 17 PM: gooseberry-falls (four falls and the river rebuilt from OSM positions and photos), tahquamenon-falls (view, clearings, curtain falls), burgess-falls (four falls and the river)"""
import sys,json,re,math,base64; sys.argv=['x','none']
_P='/home/user/claude/parks/'
exec(open(_P+'gtb_e17.py').read()); exec(open(_P+'gtb_transplant.py').read())
HEAD="""  /* waterfalls rebuilt from photos (2026-12-17) */
  const fallTex=stripeTex("#E4F6F6","#FFFFFF",64,128,22,9,14);fallTex.repeat.set(1,2.5);const rings=[],mist=[];
  const FOAM=new THREE.MeshBasicMaterial({map:fallTex,side:THREE.DoubleSide}),TREAD=new THREE.MeshBasicMaterial({color:"#CFEAEF"}),RIV=new THREE.MeshBasicMaterial({color:"#8FD0DA",side:THREE.DoubleSide});
  function mistAt(v,n,sz){for(let i=0;i<n;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(sz||0.2,8,6),new THREE.MeshBasicMaterial({color:"#FFFFFF",transparent:true}));m.position.copy(v);world.add(m);mist.push({m,ph:i/n,x:(i%3-1)*0.5});}}
  function wideRiver(P,w,up){const pos=[],idx=[];P.forEach((a,i)=>{const b=P[Math.min(i+1,P.length-1)],c=P[Math.max(i-1,0)],dx=b[0]-c[0],dn=b[1]-c[1],L=Math.hypot(dx,dn)||1;[-1,1].forEach(s=>{const v=Wv(a[0]-dn/L*s*w/2,a[1]+dx/L*s*w/2,a[2]+(up||3));pos.push(v.x,v.y,v.z);});if(i<P.length-1){const k=i*2;idx.push(k,k+1,k+2,k+1,k+3,k+2);}});
   const g=new THREE.BufferGeometry();g.setAttribute("position",new THREE.Float32BufferAttribute(pos,3));g.setIndex(idx);world.add(new THREE.Mesh(g,RIV));}
"""
END='  anim.water=anim.water||{fallTex:{offset:{y:0}},rings:[],mist:[]};\n'
def one(h,a,b):
    assert h.count(a)==1,(h.count(a),a[:70]); return h.replace(a,b)
def prep(h,lmf,clear):
    h=re.sub(r'const LMFALLS=\[.*?\];\n?','',h,count=1) if 'const LMFALLS=' in h else h
    m=re.search(r'const C=\{x0:-?\d+,x1:-?\d+,n0:-?\d+,n1:-?\d+,ve:[\d.]+\};\n?',h)
    h=h[:m.end()]+'\nconst GTB_CLEAR='+json.dumps(clear)+';\nconst LMFALLS='+json.dumps(lmf)+';\n'+h[m.end():]
    h=one(h,'q=qOf(x,n);if(q>0.93)continue;','q=qOf(x,n);if(q>0.93||GTB_CLEAR.some(c=>Math.hypot(x-c[0],n-c[1])<c[2]))continue;')
    if 'LMFALLS.forEach(o=>{const L=' not in h:
        old='for(let j=0;j<=nn;j++)for(let i=0;i<=nx;i++){const x=C.x0+i*dx,n=C.n0+j*dn;hv[j*R1+i]=base+(H(x,n)-base)*mask(x,n);}\n'; h=one(h,old,old+CARVE+'\n')
    return h
def caps(h,c):
    a='fitFor("all",VIEWAZ.all,0.58).zoom*2.4)'; return one(h,a,a[:-4]+'('+json.dumps(c)+'[v]||2.4))')
def keep(h,k):
    g='const x=p.x+(r()-.5)*500,n=p.n+(r()-.5)*500;'; return one(h,g,g+'if('+json.dumps(k)+'.some(c=>Math.hypot(x-c[0],n-c[1])<c[2]))continue;')
class D:
    def __init__(s,h):
        s.X0,s.X1,s.N0,s.N1,s.ST=[int(v) for v in re.search(r'const X0=(-?\d+),X1=(-?\d+),N0=(-?\d+),N1=(-?\d+),STEP=(\d+);',h).groups()]
        import numpy as np; s.D=np.frombuffer(base64.b64decode(re.search(r'const DEM_B64="([^"]*)"',h).group(1)),'<i2').reshape(-1,round((s.X1-s.X0)/s.ST)+1)
    def e(s,x,n):
        i=(x-s.X0)/s.ST; j=(n-s.N0)/s.ST; a,b=int(i),int(j); u,v=i-a,j-b; Z=s.D; return Z[b,a]*(1-u)*(1-v)+Z[b,a+1]*u*(1-v)+Z[b+1,a]*(1-u)*v+Z[b+1,a+1]*u*v
BA=['#4F4A48','#5D5754','#6B6561','#57504C']
def goose(h):
    d=D(h); lat0,lon0=47.14219,-91.46931; K=math.cos(math.radians(lat0))*364000
    riv=json.load(open(_P+'goose_river.json')); P=[(round((a+91.46931)*K),round((b-lat0)*364000)) for a,b in riv]; P=[q for q in P if -2900<q[0]<4100 and -1900<q[1]<3200]
    def seg(a,b):
        i=min(range(len(P)),key=lambda i:math.dist(P[i],a)); j=min(range(len(P)),key=lambda i:math.dist(P[i],b))
        return [[q[0],q[1],round(d.e(*q))] for q in P[i:j+1]]
    S=[seg(P[0],(-1949,2403)),seg((-1941,2276),(113,682)),seg((67,588),(284,317)),seg((499,208),P[-1])]
    i=h.index('  [[94,726],[169,310],[460,369],[-1949,2403]].forEach('); j=h.index('  {const q=G(-81,97)',i)
    js=HEAD+LEDGE+''.join('  wideRiver(%s,%d,9);\n'%(json.dumps(s),w) for s,w in zip(S,(60,64,70,80)))+"""  // Upper Falls (photos): a chute of white water between dark basalt walls, with the highway bridge behind it
"""+LF((90,596),74,12,78,dict(e0=748,e1=697,nc=15,jit=0.13,taper=0,tj=0.8,mf=0.3,L=[[0,1,1.0,BA,46],[0.4,1,0.8,BA,24]],st=[[-6,34,52,22,0],[24,16,22,20,0]],pool=0.55,pf=0.15,pc='#A9794A',blocks=10,bs=0.7,bc=BA,moss='#6E8F4E',seed=4))+"""  // Middle Falls: the wide one, a long curtain over flat ledges
"""+LF((372,272),112,312,58,dict(e0=704,e1=652,nc=17,jit=0.06,taper=0,tj=0.4,mf=0.1,L=[[0,0.45,0.96,BA,60],[0.42,1,0.84,BA,40]],st=[[0,120,140,20,0]],pool=0.6,pf=0.2,pc='#A9794A',blocks=6,bs=0.6,bc=BA,moss='#6E8F4E',seed=6))+"""  // Lower Falls: two drops side by side around a rock island
"""+LF((520,168),96,318,64,dict(e0=654,e1=606,nc=15,jit=0.1,taper=0,tj=0.6,mf=0.15,L=[[0,0.5,1.0,BA,50],[0.45,1,0.86,BA,34]],st=[[-24,36,48,20,0],[24,36,48,20,0]],pool=0.6,pf=0.15,pc='#A9794A',blocks=10,bs=0.6,bc=BA,moss='#6E8F4E',seed=9))+"""  // Fifth Falls: a smaller, quieter drop upstream
"""+LF((-1968,2342),66,20,76,dict(e0=845,e1=806,nc=13,jit=0.12,taper=0,tj=0.6,mf=0.4,L=[[0,1,1.0,BA,40],[0.45,1,0.8,BA,22]],st=[[0,36,50,20,0]],pool=0.55,pf=0.15,pc='#A9794A',blocks=8,bs=0.6,bc=BA,moss='#6E8F4E',seed=2))+'  anim.water={fallTex,rings,mist};\n'
    h=h[:i]+js+h[j:]
    cv=[CV((90,596),80,12,748,697),CV((150,520),50,12,700,690),CV((372,272),120,312,704,652),CV((520,168),104,318,654,606),CV((-1968,2342),70,20,845,806)]
    h=prep(h,cv,[[90,620,170],[180,480,130],[360,290,190],[520,170,190],[620,20,140],[-1968,2350,170]]); h=caps(h,{'A':6,'B':5,'C':3,'D':3,'E':3.4}); h=keep(h,[[90,620,220],[360,290,230],[520,170,220],[-1968,2350,200]])
    return setc(h,'VIEWAZ','{"all":0.6,"A":0.72,"B":0.75,"C":0.75,"D":0.6,"E":0.35}')
def tahq(h):
    h=re.sub(r'  LMFALLS\.forEach\(o=>cliffFall\(Object\.assign\(\{mat:fallMat\},o\)\)\);\n','@@\n',h,count=1); assert h.count('@@\n')==1
    RK=['#A08458','#8C7048','#B89A68','#7A6040']; BR=['#7A5638','#8C6442','#6B4B31','#94704E']
    hd=HEAD.replace('const fallTex=','const fallTex2=').replace('fallTex.repeat','fallTex2.repeat').replace('map:fallTex','map:fallTex2').replace('"#E4F6F6"','"#EBCF9C"')
    js=hd+LEDGE+"""  // Upper Falls (photos): one straight curtain about 200 feet wide and 48 feet high, amber with a white foot, on layered sandstone. Drawn much bigger than life
"""+LF((-6300,-5690),640,290,44,dict(e0=772,e1=600,nc=23,jit=0.03,taper=0.0,tj=0.2,mf=0.5,L=[[0,0.35,0.98,RK,220],[0.33,1,0.94,BR,200]],st=[[0,700,740,60,0]],pool=0.55,pf=0.35,pc='#8A6238',blocks=0,bs=0.5,bc=BR,moss='#5F7F45',seed=3,mist=0.4))+"""  // Lower Falls: smaller drops on both sides of the island
"""+LF((6080,5330),300,246,60,dict(e0=690,e1=585,nc=13,jit=0.05,taper=0.0,tj=0.3,mf=0.5,L=[[0,0.5,1.0,RK,120],[0.45,1,0.88,BR,90]],st=[[0,250,290,40,0]],pool=0.6,pf=0.2,pc='#8A6238',blocks=6,bs=0.6,bc=BR,moss='#5F7F45',seed=4))+LF((6120,4530),300,246,60,dict(e0=695,e1=590,nc=13,jit=0.05,taper=0.0,tj=0.3,mf=0.5,L=[[0,0.5,1.0,RK,120],[0.45,1,0.88,BR,90]],st=[[0,250,290,40,0]],pool=0.6,pf=0.2,pc='#8A6238',blocks=6,bs=0.6,bc=BR,moss='#5F7F45',seed=5))
    h=h.replace('@@\n',js); h=one(h,END,'  anim.water={fallTex:fallTex2,rings,mist};\n')
    cv=[CV((-6300,-5690),690,290,772,600),CV((6080,5330),330,246,690,585),CV((6120,4530),330,246,695,590)]
    h=prep(h,cv,[[-6300,-5690,1000],[-5700,-6050,700],[-5600,-5300,500],[6080,5330,620],[6120,4530,620],[6700,4900,600]])
    h=one(h,'.zoom*({"A": 6, "B": 6}[v]||2.4))','.zoom*({"A": 11, "B": 10}[v]||2.4))')
    return setc(h,'VIEWAZ','{"all":0.9,"A":1.2,"B":1.95,"C":0.9}')
def burgess(h):
    d=D(h); P=json.load(open(_P+'burgess_river.json')); SH=['#8F8570','#A1967E','#7C735F','#978B73']; DK=['#6E6653','#7C735F','#5E5747']
    def seg(i,j): return [[q[0],q[1],round(d.e(*q))] for q in P[i:j]]
    ix=lambda a:min(range(len(P)),key=lambda i:math.dist(P[i],a))
    S=[seg(5,ix((30,411))+1),seg(ix((-219,124)),ix((-827,-409))+1),seg(ix((-886,-213)),ix((-1064,656))+1),seg(ix((-1325,769)),len(P)-3)]
    i=h.index('  [[128,193,0.6],[-66,44,1.0]'); j=h.index(END,i)
    js=HEAD+LEDGE+''.join('  wideRiver(%s,62,6);\n'%json.dumps(x) for x in S)+"""  // Burgess Falls (photos): 136 feet, a wide sheet that steps down a wall of thin gray shale and spreads out at the bottom into a green pool
"""+LF((-1205,748),150,122,72,dict(e0=756,e1=640,nc=21,jit=0.05,taper=0,tj=0.3,mf=0.4,L=[[0,0.3,1.0,SH,60],[0.28,0.62,0.93,SH,56],[0.6,1,0.84,DK,60]],st=[[-4,110,170,44,0],[34,18,30,30,6]],pool=0.6,pf=0.1,pc='#7FA382',blocks=14,bs=0.6,bc=SH,moss='#6E8F4E',seed=5))+"""  // Middle Falls: a broad curtain over stacked ledges
"""+LF((-880,-225),104,168,62,dict(e0=822,e1=768,nc=17,jit=0.05,taper=0,tj=0.3,mf=0.3,L=[[0,0.4,1.0,SH,50],[0.38,1,0.9,DK,44]],st=[[0,104,128,26,0]],pool=0.6,pf=0.15,pc='#8FB39A',blocks=8,bs=0.6,bc=SH,moss='#6E8F4E',seed=7))+"""  // Little Falls and the Falling Water Cascades
"""+LF((-205,140),62,39,70,dict(e0=842,e1=814,nc=13,jit=0.06,taper=0,tj=0.3,mf=0.3,L=[[0,1,1.0,SH,36]],st=[[0,50,62,16,0]],pool=0.6,pf=0.15,pc='#9CC3B0',blocks=6,bs=0.5,bc=SH,moss='#6E8F4E',seed=8))+LF((12,398),56,62,70,dict(e0=866,e1=842,nc=13,jit=0.06,taper=0,tj=0.3,mf=0.3,L=[[0,1,1.0,SH,34]],st=[[0,46,58,16,0]],pool=0.6,pf=0.15,pc='#9CC3B0',blocks=6,bs=0.5,bc=SH,moss='#6E8F4E',seed=9))+'  anim.water={fallTex,rings,mist};\n'
    h=h[:i]+js+h[j:]
    cv=[CV((-1205,748),158,122,756,640),CV((-880,-225),110,168,822,768),CV((-205,140),66,39,842,814),CV((12,398),60,62,866,842)]
    cl=[[-1205,748,260],[-1330,790,190],[-880,-225,200],[-840,-60,130],[-205,140,130],[12,398,120]]
    h=prep(h,cv,cl); h=caps(h,{'A':2.6,'B':2.6}); h=keep(h,[[c[0],c[1],c[2]+50] for c in cl])
    return setc(h,'VIEWAZ','{"all":-2.2,"A":-2.3,"B":-2.3}')
FN={'gooseberry-falls':goose,'tahquamenon-falls':tahq,'burgess-falls':burgess}
if __name__=='__main__':
    import os; S_=os.environ.get('GT_SITE','/home/claude/site')
    for s,f in FN.items():
        h=f(open(f'{S_}/{s}/index.html.orig').read())
        for k in ('/* gt-roam v1','/* gt-ground v1','gt-widgets.js'): assert h.count(k)==1,k
        open(f'{S_}/{s}/index.html','w').write(h); open('/tmp/c.js','w').write('\n'.join(re.findall(r'<script>(.*?)</script>',h,re.S))); print(s,len(h),hashlib.sha256(h.encode()).hexdigest()[:16] if 'hashlib' in globals() else '',subprocess.run(['node','--check','/tmp/c.js'],capture_output=True,text=True).stderr[:400])
