"""Dec 17 AM retrofits: diamond-head, arches-delicate-arch (one trail each), seneca-rocks (fin rebuilt)"""
import re,json,os
_d=os.path.dirname(os.path.abspath(__file__))+'/'
exec(open(_d+'gtb_transplant.py').read().split("if __name__")[0]); exec(open(_d+'gtb_drop.py').read())
def rr(h,a,b):
    assert h.count(a)==1,(h.count(a),a[:70]); return h.replace(a,b)
def ovw(h,h2,p,num):
    m=re.search(r'<h2>[^<$]*</h2></div>\n    <p>.*?</p>',h); h=h[:m.start()]+f'<h2>{h2}</h2></div>\n    <p>{p}</p>'+h[m.end():]
    a=list(re.finditer(r'<p class="note">(.*?)</p>',h))[0]; return h[:a.start(1)]+num+h[a.end(1):]
def diamond(h):
    h=drop(h,'A')
    h=ovw(h,'Lēʻahi: up the inside of a crater','Diamond Head, Lēʻahi in Hawaiian, is a 475-acre tuff cone at the east end of Waikīkī, formed in a single eruption about 300,000 years ago. There is one trail to the summit. It starts on the crater floor, switchbacks up the inside wall, and goes through stairs and a tunnel to an old lookout on the rim. Non-residents need an entry reservation. Click anything on the trail for a quick note.','Lettered stops belong to the one trail on this map: A4 is the tunnel and A6 is the summit station.')
    h=rr(h,' Trails B and C are public sidewalks, open any time.','')
    T=json.loads(getc(h,'TRAILS')); T[0]['desc']=T[0]['desc'].rstrip()+' AllTrails lists 1.5 mi.'
    return setc(h,'TRAILS',json.dumps(T,ensure_ascii=False,separators=(',',':')))
ARCH="""  // Delicate Arch (photos): one free-standing arch on the lip of a slickrock bowl, thick flared legs, a pinched left leg and a heavy cap, in bands of orange and rust
  {const q=G(6025,2960);const g=new THREE.Group();g.position.set(q.x,q.y-0.15,q.z);g.rotation.y=0.95;world.add(g);g.scale.set(1.75,1.75,1.75);
    const O=[[-1.35,0],[-1.2,0.45],[-0.98,0.85],[-0.86,1.2],[-1.02,1.6],[-1.08,2.1],[-0.95,2.65],[-0.6,3.05],[-0.1,3.25],[0.45,3.2],[0.9,2.95],[1.15,2.45],[1.12,1.9],[0.98,1.35],[0.98,0.8],[1.15,0.35],[1.3,0]],I=[[0.6,0],[0.52,0.5],[0.46,1.1],[0.5,1.7],[0.44,2.15],[0.18,2.42],[-0.18,2.42],[-0.45,2.15],[-0.52,1.7],[-0.46,1.2],[-0.55,0.8],[-0.62,0.4],[-0.66,0]];
    const B=[0,0.55,1.2,1.75,2.45,3.3],CO=["#B9573A","#CF7145","#C26040","#D98552","#C9673F"];
    const clip=(P,y0,y1)=>{const cut=(P,y,s)=>{const R=[];for(let i=0;i<P.length;i++){const a=P[i],b=P[(i+1)%P.length],ia=(a[1]-y)*s>=0,ib=(b[1]-y)*s>=0;if(ia)R.push(a);if(ia!==ib){const t=(y-a[1])/(b[1]-a[1]);R.push([a[0]+(b[0]-a[0])*t,y]);}}return R;};return cut(cut(P,y0,1),y1,-1);};
    const iy=x=>I;const half=(k)=>{const o=O.filter(a=>k<0?a[0]<=0.45:a[0]>=-0.1),i=I.filter(a=>k<0?a[0]<=0.18:a[0]>=-0.18);return k<0?o.concat(i.slice().reverse().length?[[0.18,2.42]].concat(i.filter(a=>a[0]<0.18)):[]):null;};
    const L=[[-1.35,0],[-1.2,0.45],[-0.98,0.85],[-0.86,1.2],[-1.02,1.6],[-1.08,2.1],[-0.95,2.65],[-0.6,3.05],[-0.1,3.25],[0.02,3.25],[0.02,2.43],[-0.18,2.42],[-0.45,2.15],[-0.52,1.7],[-0.46,1.2],[-0.55,0.8],[-0.62,0.4],[-0.66,0]],R=[[0.6,0],[0.52,0.5],[0.46,1.1],[0.5,1.7],[0.44,2.15],[0.18,2.42],[-0.02,2.43],[-0.02,3.25],[0.45,3.2],[0.9,2.95],[1.15,2.45],[1.12,1.9],[0.98,1.35],[0.98,0.8],[1.15,0.35],[1.3,0]];
    [L,R].forEach(P=>{for(let b=0;b<5;b++){const c=clip(P,B[b],B[b+1]);if(c.length<3)continue;const s=new THREE.Shape();c.forEach((a,i)=>i?s.lineTo(a[0],a[1]):s.moveTo(a[0],a[1]));const d=0.62-(b===2?0.08:0)+(b===0?0.2:0);const e=new THREE.ExtrudeGeometry(s,{depth:d,bevelEnabled:false});e.translate(0,0,-d/2);part(g,e,CO[b],0,0,0,1,1,1,1.02);}});
    part(g,new THREE.CylinderGeometry(1.0,1.25,0.35,14),"#D8936A",0,-0.1,0,2.0,1,1.5,1.02);}
"""
def arches(h):
    h=drop(h,'C')
    h=ovw(h,'The hike to Delicate Arch','Delicate Arch is the most famous arch in Arches National Park, outside Moab, Utah, and probably the one on your license plate if you live there. The trail starts at Wolfe Ranch and climbs open slickrock, and you can’t see the arch until the very end. Click anything on the trail for a quick note.','Lettered stops belong to the one trail on this map: A4 is the slickrock climb and A6 is the arch.')
    h=h.replace('No water at these trailheads','No water at the trailhead')
    T=json.loads(getc(h,'TRAILS')); T[0]['desc']=T[0]['desc'].rstrip()+' AllTrails lists 3.2 mi.'; h=setc(h,'TRAILS',json.dumps(T,ensure_ascii=False,separators=(',',':')))
    h=setc(h,'VIEWAZ','{"all":0.95,"A":0.95}')
    h=rr(h,'const C={x0:-6200,x1:7000,n0:-19300,n1:4000,ve:2.6}','const C={x0:-1500,x1:7500,n0:-1800,n1:4500,ve:1.9}')
    i=h.index('  // Delicate Arch: tall, thin, free-standing'); j=h.index('  // Frame Arch (small)'); h=h[:i]+ARCH+h[j:]
    i=h.index('  // North and South Windows in one fin'); j=h.index('  // Wolfe Ranch cabin'); h=h[:i]+h[j:]
    h=rr(h,'gate(5380,-532,0.2);gate(-4645,-17538,-0.6);gate(-42,46,0.7);','gate(-42,46,0.7);'); h=rr(h,'  bench(5345,793,0.3);\n','')
    m=re.search(r'const ANIMALS=\[.*?\n\];',h,re.S); L=m.group(0).split('\n'); K=[]
    for l in L:
        c=re.search(r'(?:at|path):\[+(-?\d+),(-?\d+)',l)
        if c and not (-1100<int(c.group(1))<7100 and -1400<int(c.group(2))<4100): print('animal out',l[:80]); continue
        K.append(l)
    b='\n'.join(K); b=re.sub(r',\n\];','\n];',b); return h[:m.start()]+b+h[m.end():]
FIN="""  /* Seneca Rocks (photos): a thin, jagged wall of pale quartzite standing on edge, with the Gunsight Notch between the north and south peaks. Drawn taller than life */
  {const P=[[395,790],[300,600],[205,405],[105,205],[5,5],[-95,-190],[-185,-380]],N=40,r=rng(12),CQ=["#D9D3C6","#C9C1B2","#E4DFD3","#B9B0A0","#CFC6B4"];
    const at=t=>{const f=t*(P.length-1),i=Math.min(P.length-2,Math.floor(f)),u=f-i;return [P[i][0]+(P[i+1][0]-P[i][0])*u,P[i][1]+(P[i+1][1]-P[i][1])*u];};
    const prof=t=>{const a=Math.exp(-Math.pow((t-0.3)/0.17,2))*150,b=Math.exp(-Math.pow((t-0.62)/0.15,2))*170,c=Math.abs(t-0.465)<0.028?-70:0;return Math.max(12,Math.max(a,b)+c+45);};
    const A=at(0),Z=at(1),th=Math.atan2(Z[1]-A[1],Z[0]-A[0]);
    for(let lay=0;lay<4;lay++)for(let i=0;i<N;i++){const t=(i+0.5)/N,[x0,n0]=at(t),off=lay*26,x=x0-off*Math.sin(-th)*-1*(1)-0,ux=-Math.abs(Math.sin(th)),un=Math.abs(Math.cos(th)),x1=x0+ux*off,n1=n0+un*off*0.3;
      const ce=surf(x0,n0),top=ce+prof(t)*(1-lay*0.23)*(0.86+r()*0.28)-lay*18,v=Wv(x1,n1,top),b=G(x1,n1).y-0.5,h=v.y-b;if(h<0.25)continue;
      const m=part(world,box,CQ[Math.floor(r()*5)],v.x,v.y-h/2,v.z,1150/N*S*1.15,h,30*S,1.02);rot(m,(r()-.5)*0.05,th,(r()-.5)*0.04);}
    for(let i=0;i<34;i++){const t=r(),[x0,n0]=at(t),d=110+r()*230,q=G(x0-d*0.9,n0+d*0.25),s=0.16+r()*0.4;const m=part(world,ico,CQ[i%5],q.x,q.y+s*0.3,q.z,s*1.3,s*0.8,s,1.04);rot(m,r(),r()*3,r());}}
"""
def seneca(h):
    i=h.index('  {const q=G(218,504);const g=new THREE.Group()'); j=h.index('  house(-1738,425,1.4,0.2);'); h=h[:i]+FIN+h[j:]
    h=setc(h,'VIEWAZ','{"all":-1.25,"A":-1.25}')
    a='q=qOf(x,n);if(q>0.93)continue;'
    if h.count(a)==1: h=h.replace(a,'q=qOf(x,n);if(q>0.93||[[395,790,150],[300,600,190],[205,405,210],[105,205,210],[5,5,200],[-95,-190,170],[60,420,170],[-60,200,170],[-150,0,150]].some(c=>Math.hypot(x-c[0],n-c[1])<c[2]))continue;')
    else: print('no tree hook',h.count('q>0.93'))
    return h
ALL={'diamond-head':diamond,'arches-delicate-arch':arches,'seneca-rocks':seneca}
def chk(h): assert h.count('/* gt-roam v1')==1 and h.count('/* gt-ground v1')==1 and h.count('gt-widgets.js')==1; return h
