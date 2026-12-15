exec(open('/home/user/claude/parks/gtb_common.py').read())
KITJS = r"""
  const FOAM=new THREE.MeshBasicMaterial({map:fallTex,side:THREE.DoubleSide});
  const TREAD=new THREE.MeshBasicMaterial({color:"#CFEAEF"}),LIPM=new THREE.MeshBasicMaterial({color:"#A6D0DA"});
  function mistAt(v,n,sz){for(let i=0;i<n;i++){const m=new THREE.Mesh(new THREE.SphereGeometry(sz||0.2,8,6),new THREE.MeshBasicMaterial({color:"#FFFFFF",transparent:true}));m.position.copy(v);world.add(m);mist.push({m,ph:i/n,x:(i%3-1)*0.5});}}
  /* stairFall: white water stepping down dark ledges from A (lip) to B (pool); o.w width ft, o.ns steps, o.lift extra drop in ft per whole fall, o.f(t) width factor */
  function stairFall(A,B,o){const L=Math.hypot(B[0]-A[0],B[1]-A[1]),ux=(B[0]-A[0])/L,un=(B[1]-A[1])/L,px=un,pn=-ux,th=Math.atan2(pn,px),NS=o.ns||7,rk=o.rock||["#4E4036","#5B4A3E"],pts=[];
   const yA=Wv(A[0],A[1],o.e0).y,yB=Wv(B[0],B[1],o.e1).y;
   for(let i=0;i<=NS;i++){const t=i/NS;const x=A[0]+ux*L*t,n=A[1]+un*L*t,q=Wv(x,n,o.e1);const g=G(x,n,0.1).y;q.y=Math.max(g,yA+(yB-yA)*(o.ease?Math.pow(t,o.ease):t));pts.push({x,n,q,w:o.w*S*(o.f?o.f(t):1)});}
   pts.forEach((p,i)=>{const g=G(p.x,p.n).y,h=Math.max(0.5,p.q.y-g+0.5);const led=part(world,box,rk[i%rk.length],p.q.x,p.q.y-h/2,p.q.z,p.w*(o.rim||1.3),h,Math.max(0.35,L*S/NS*1.05),1.03);rot(led,0,th,0);
     if(i<NS){const d=L*S/NS,nx=pts[i+1],sh=new THREE.Mesh(new THREE.BoxGeometry(p.w,0.1,d*1.02),TREAD);sh.position.set(p.q.x,p.q.y+0.06,p.q.z);sh.rotation.y=th;world.add(sh);
       const dy=Math.max(0.12,p.q.y-nx.q.y);const f=new THREE.Mesh(new THREE.PlaneGeometry((p.w+nx.w)/2,dy+0.08),FOAM);f.position.set(p.q.x+ux*S*L/NS*0.53,p.q.y-dy/2+0.05,p.q.z-un*S*L/NS*0.53);f.rotation.y=th;world.add(f);
       const lp=new THREE.Mesh(new THREE.BoxGeometry(p.w,0.05,0.07),LIPM);lp.position.set(p.q.x+ux*S*L/NS*0.54,p.q.y+0.1,p.q.z-un*S*L/NS*0.54);lp.rotation.y=th;world.add(lp);
       if(o.rocks){const r=rng(17+i);for(let k=0;k<o.rocks;k++){const u=(r()-.5)*p.w*0.9,rk2=part(world,box,rk[(k+i)%rk.length],p.q.x+Math.cos(th)*u+ux*S*L/NS*0.56,p.q.y-dy*(0.3+r()*0.5),p.q.z-Math.sin(th)*u-un*S*L/NS*0.56,0.18+r()*0.4,dy*(0.35+r()*0.4),0.12,0);rot(rk2,0,th,0);}}}
     if(o.sides)[-1,1].forEach(s=>{const k=p.w*(o.rim||1.3)/2*s;part(world,ico,rk[(i+1)%rk.length],p.q.x+Math.cos(th)*k,p.q.y-0.1,p.q.z-Math.sin(th)*k,o.sides,o.sides*1.2,o.sides);});});
   const e=pts[NS].q.clone();e.y+=0.15;e.x+=ux*0.4;e.z-=un*0.4;
   if(o.pool){const pd=Wv(B[0]+ux*o.pool*0.7,B[1]+un*o.pool*0.7,o.e1);part(world,new THREE.CylinderGeometry(1,1,0.08,28),"#BFE7EC",pd.x,Math.max(pd.y,G(B[0]+ux*o.pool*0.7,B[1]+un*o.pool*0.7).y)+0.07,pd.z,o.pool*S*1.15,1,o.pool*S*0.85,1.03,false);}
   mistAt(e,5,0.2);return pts;}
  /* lakeAt: flat blue water polygon at elevation e */
  function lakeAt(P,e){const sh=P.map(a=>new THREE.Vector2(a[0],a[1])),tri=THREE.ShapeUtils.triangulateShape(sh,[]),pos=[];let y=-1e9;P.forEach(a=>{y=Math.max(y,G(a[0],a[1]).y);});y=Math.min(y,Wv(P[0][0],P[0][1],e).y+0.6)+0.06;
   P.forEach(a=>{const v=Wv(a[0],a[1],e);pos.push(v.x,y,v.z);});const g=new THREE.BufferGeometry();g.setAttribute("position",new THREE.Float32BufferAttribute(pos,3));g.setIndex(tri.flat());g.computeVertexNormals();
   world.add(new THREE.Mesh(g,new THREE.MeshBasicMaterial({color:"#9FD6DF",side:THREE.DoubleSide})));
   const lg=new THREE.BufferGeometry();lg.setAttribute("position",new THREE.Float32BufferAttribute(pos,3));world.add(new THREE.LineLoop(lg,new THREE.LineBasicMaterial({color:PAL.waterEdge||"#5AA6B4"})));}
"""
def sp(k, name, latin, color, shape, bloom, s_, d=450, fruit=None):
    return k, k + ':{name:' + json.dumps(name, ensure_ascii=False) + ',latin:"' + latin + '",color:"' + color + '",shape:"' + shape + '",bloom:' + json.dumps(bloom) + (',fruit:' + json.dumps(fruit) if fruit else '') + ',sum:' + json.dumps(s_, ensure_ascii=False) + ',rule:(d,e,g,s)=>d<' + str(d) + '}'
PICK = json.load(open('/home/user/claude/parks/gtb_pick_1215.json')) if os.path.exists('/home/user/claude/parks/gtb_pick_1215.json') else {}
def stop_ph(slug, stops):
    out = {}
    for nm, fs in PICK.get(slug, {}).items():
        sid = next(s['id'] for s in stops if s['name'] == nm); out[sid] = ph(slug, fs)
    return out
def mkst(ST, names):
    return [dict(id=i, trails=list(tr), x=ST[i][0], n=ST[i][1], name=nm, desc=d) for i, tr, nm, d in names]
def stats(slug, R): json.dump({k: {q: R[k][q] for q in ('mi', 'gain', 'lo', 'hi')} for k in R}, open(f'{slug}/stats.json', 'w'))
