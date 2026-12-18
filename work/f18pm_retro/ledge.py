LEDGE="""
  /* ledgeFall (2026-12-17): a curved cliff built in layers around a plunge pool. c pool centre, R wall radius ft, az compass bearing from pool to lip.
     o.L layers [top fraction, bottom fraction, radius factor, colours, depth ft]; o.st strands [bearing offset deg, top width, foot width, throw ft, drift deg] */
  function ledgeFall(c,R,az,arc,o){const D=Math.PI/180,yT=Wv(c[0],c[1],o.e0).y,yB=Wv(c[0],c[1],o.e1).y,r=rng(o.seed||7),H=yT-yB,NC=o.nc||15,P=(rr,a)=>Wv(c[0]+rr*Math.sin(a),c[1]+rr*Math.cos(a),o.e1);
   o.L.forEach((l,li)=>{const n=l[5]||NC;for(let i=0;i<n;i++){const f=i/(n-1)*2-1,a=(az+f*arc)*D,ff=Math.abs(f),tp=(o.taper||0)*ff*ff*H,j=(o.jit==null?0.05:o.jit),rr=R*l[2]*(1+(r()-.5)*j)+l[4]/2,p=P(rr,a);
     let y1=yT-l[0]*H-tp*(1-l[0])+(r()-.5)*(li?0.08:(o.tj||0.08)),y0=yT-l[1]*H-tp*(1-l[1]);if(l[1]>=1)y0=yB-0.6;const h=Math.max(0.05,y1-y0),w=2*(R*l[2]+l[4])*Math.sin(arc*D/(n-1)/1)*S*1.02;
     const m=part(world,box,l[3][Math.floor(r()*l[3].length)],p.x,(y1+y0)/2,p.z,Math.max(0.2,w),h,l[4]*S,1.02);rot(m,0,-a,0);
     if(li===0&&o.moss&&r()<(o.mf==null?0.55:o.mf)){const q=part(world,box,o.moss,p.x,y1+0.05,p.z,w,0.12,l[4]*S*1.02,0);rot(q,0,-a,0);}}});
   const rl=R*o.L[0][2];
   o.st.forEach((q,j)=>{const N=18,pos=[],uv=[],idx=[];for(let i=0;i<=N;i++){const t=i/N,a=(az+q[0]+(q[4]||0)*t)*D,rr=rl-1/S*0.06-(q[3]||10)*Math.sqrt(t),hw=(q[1]+(q[2]-q[1])*t)/2*(0.92+0.08*Math.sin(t*19+j)),y=yT+0.1-(H)*t;
      [-1,1].forEach(s=>{const v=Wv(c[0]+rr*Math.sin(a)+s*hw*Math.cos(a),c[1]+rr*Math.cos(a)-s*hw*Math.sin(a),o.e1);pos.push(v.x,y,v.z);uv.push((s+1)/2*Math.max(1,hw*S),(1-t)*2);});if(i<N){const k=i*2;idx.push(k,k+1,k+2,k+1,k+3,k+2);}}
     const g=new THREE.BufferGeometry();g.setAttribute("position",new THREE.Float32BufferAttribute(pos,3));g.setAttribute("uv",new THREE.Float32BufferAttribute(uv,2));g.setIndex(idx);const m=new THREE.Mesh(g,FOAM);m.renderOrder=2;world.add(m);
     const a=(az+q[0]+(q[4]||0))*D,v=P(rl-(q[3]||10)*1.1,a);v.y=yB+0.2;mistAt(v,4,o.mist||0.22);
     const tp=P(rl+o.L[0][4]/2,(az+q[0])*D),w=new THREE.Mesh(new THREE.BoxGeometry(q[1]*S,0.07,(o.L[0][4]+8)*S),TREAD);w.position.set(tp.x,yT+0.12,tp.z);w.rotation.y=-(az+q[0])*D;world.add(w);});
   const a=az*D,pr=o.pool||0.5,pc=P(R*(o.pf==null?0.2:o.pf),a),m=part(world,new THREE.CylinderGeometry(1,1,0.08,30),o.pc||"#8FD0DA",pc.x,yB+0.12,pc.z,R*pr*S,1,R*pr*0.85*S,1.03,false);rot(m,0,-a,0);
   const rr=rng(31);for(let i=0;i<(o.blocks||0);i++){const b=(az+(rr()*2-1)*(arc+25))*D,v=P(R*(pr+0.12+rr()*0.28),b),s=(o.bs||0.4)*(0.6+rr()*0.8),k=part(world,ico,o.bc[i%o.bc.length],v.x,Math.max(yB,G(c[0]+R*(pr+0.2)*Math.sin(b),c[1]+R*(pr+0.2)*Math.cos(b)).y*0+yB)+s*0.35,v.z,s*1.3,s*0.8,s,1.04);rot(k,rr(),rr()*3,rr());}}
"""
def LF(c,R,az,arc,o): return '  ledgeFall(%s,%d,%d,%d,%s);\n'%(json.dumps(c),R,az,arc,json.dumps(o))
def CV(c,R,az,e0,e1):
    a=math.radians(az); return dict(x0=round(c[0]+R*.9*math.sin(a),1),n0=round(c[1]+R*.9*math.cos(a),1),e0=e0,x1=c[0],n1=c[1],e1=e1,w=10,R=R,nd=1)

HEAD="""  /* waterfalls rebuilt from photos (2026-12-17) */
  const fallTex=stripeTex("#E4F6F6","#FFFFFF",64,128,22,9,14);fallTex.repeat.set(1,2.5);const rings=[],mist=[];
  const FOAM=new THREE.MeshBasicMaterial({map:fallTex,side:THREE.DoubleSide}),TREAD=new THREE.MeshBasicMaterial({color:"#CFEAEF"}),RIV=new THREE.MeshBasicMaterial({color:"#8FD0DA",side:THREE.DoubleSide});
  function mistAt(v,n,sz){for(let i=0;i<n;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(sz||0.2,8,6),new THREE.MeshBasicMaterial({color:"#FFFFFF",transparent:true}));m.position.copy(v);world.add(m);mist.push({m,ph:i/n,x:(i%3-1)*0.5});}}
  function wideRiver(P,w,up){const pos=[],idx=[];P.forEach((a,i)=>{const b=P[Math.min(i+1,P.length-1)],c=P[Math.max(i-1,0)],dx=b[0]-c[0],dn=b[1]-c[1],L=Math.hypot(dx,dn)||1;[-1,1].forEach(s=>{const v=Wv(a[0]-dn/L*s*w/2,a[1]+dx/L*s*w/2,a[2]+(up||3));pos.push(v.x,v.y,v.z);});if(i<P.length-1){const k=i*2;idx.push(k,k+1,k+2,k+1,k+3,k+2);}});
   const g=new THREE.BufferGeometry();g.setAttribute("position",new THREE.Float32BufferAttribute(pos,3));g.setIndex(idx);world.add(new THREE.Mesh(g,RIV));}
"""
