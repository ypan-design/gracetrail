"""Shared landmark patch helpers for the 2027-01-01 retrofits (GracesTrail_Daily 5:43 AM)."""
import re,json
KIT=open('/home/user/gtb/rf/retro.js').read()
CLIFF=r'''
  /* lm2 cliffFall (Landmarks runbook) + o.geo box option for layered sandstone */
  function cliffFall(o){const x0=o.x0,n0=o.n0,e0=o.e0,x1=o.x1,n1=o.n1,e1=o.e1;const L=Math.hypot(x0-x1,n0-n1)||1,ux=(x0-x1)/L,un=(n0-n1)/L,px=-un,pn=ux;
    const R=o.R||Math.max(L*0.5,o.w*1.6),cx=x0-ux*R*0.9,cn=n0-un*R*0.9,arc=(o.arc||95)*Math.PI/180,NC=o.cols||17;
    const hex=o.box?new THREE.BoxGeometry(1,1,1):new THREE.CylinderGeometry(1,1,1,6),rockC=o.rock||["#3F4441","#4B514D","#565C57","#474C48"];
    const yb=Wv(x1,n1,e1-25).y,yt=Wv(x0,n0,e0).y;
    [1,1.28].forEach((rr,ring)=>{for(let i=0;i<NC;i++){const a=-arc+2*arc*i/(NC-1)+(o.skew||0)*Math.PI/180;const x=cx+R*rr*(ux*Math.cos(a)+px*Math.sin(a)),n=cn+R*rr*(un*Math.cos(a)+pn*Math.sin(a));
      const v=Wv(x,n,e1);const top=yt-(Math.abs(a)/arc)*(yt-yb)*(o.taper||0.25)+((i*37+ring*11)%7-3)*0.04;const bot=Math.min(yb,Wv(x,n,surf(x,n)).y-0.3);
      const rad=R*rr*S*(2*arc/(NC-1))*0.62;const sy=Wv(x,n,surf(x,n)).y;if(top-bot<0.1||sy>top-0.25)continue;
      const ang=Math.atan2(x-cx,n-cn);
      if(o.box){const nl=o.layers||4;for(let l=0;l<nl;l++){const y0=bot+(top-bot)*l/nl,y1=bot+(top-bot)*(l+1)/nl,ww=rad*1.9*(l===nl-1?1.12:1-0.05*((i+l)%3));const m=part(world,hex,rockC[(i+ring+l)%rockC.length],v.x,(y0+y1)/2,v.z,ww,y1-y0,rad*1.6,1.02);rot(m,0,ang,0);}}
      else part(world,hex,rockC[(i+ring)%rockC.length],v.x,(top+bot)/2,v.z,rad,top-bot,rad,1.02);
      const mc=part(world,hex,o.moss||"#6E8F4E",v.x,top+0.05,v.z,o.box?rad*1.9:rad*1.02,0.12,o.box?rad*1.6:rad*1.02,0);if(o.box)rot(mc,0,ang,0);}});
    const W=o.w*S*(o.wx||1.7),N=18,pos=[],uv=[],idx=[];const lip=R*0.9,out=o.out||0.18;
    for(let i=0;i<=N;i++){const t=i/N,d=lip-R*out*Math.sin(t*Math.PI/2),x=cx+ux*d,n=cn+un*d,y=yt-(yt-(Wv(x1,n1,e1).y+0.05))*t;
      [-1,1].forEach(sd=>{const v=Wv(x+px*sd*W/S/2*(1+0.25*t),n+pn*sd*W/S/2*(1+0.25*t),e1);pos.push(v.x,y,v.z);uv.push(sd<0?0:1,1-t);});
      if(i<N){const a=i*2;idx.push(a,a+1,a+2,a+1,a+3,a+2);}}
    const geo=new THREE.BufferGeometry();geo.setAttribute("position",new THREE.Float32BufferAttribute(pos,3));geo.setAttribute("uv",new THREE.Float32BufferAttribute(uv,2));geo.setIndex(idx);
    const m=new THREE.Mesh(geo,o.mat);m.renderOrder=2;world.add(m);
    const lv=Wv(cx+ux*lip,cn+un*lip,e0);
    const pd=Wv(cx+ux*R*0.55,cn+un*R*0.55,e1);part(world,new THREE.CylinderGeometry(1,1,0.06,24),"#BFE7EC",pd.x,Wv(x1,n1,e1).y+0.03,pd.z,R*S*0.75,1,R*S*0.6,1.03,false);
    mistAt(new THREE.Vector3(pd.x,Wv(x1,n1,e1).y+0.2,pd.z),5,0.22);
    if(o.river){const rv=Wv(x0+ux*o.river,n0+un*o.river,e0);const w=new THREE.Mesh(new THREE.BoxGeometry(W*0.9,0.06,o.river*S),RIV);w.position.set((rv.x+lv.x)/2,yt+0.02,(rv.z+lv.z)/2);w.rotation.y=Math.atan2(ux,-un)+Math.PI/2;world.add(w);}
    return {pool:pd,top:lv};}
'''
CARVE='if(typeof LMFALLS!=="undefined")LMFALLS.forEach(o=>{const L=Math.hypot(o.x0-o.x1,o.n0-o.n1)||1,ux=(o.x0-o.x1)/L,un=(o.n0-o.n1)/L,R=o.R,cxx=o.x0-ux*R*0.9,cnn=o.n0-un*R*0.9;for(let j=0;j<=nn;j++)for(let i=0;i<=nx;i++){const x=C.x0+i*dx,n=C.n0+j*dn,d=Math.hypot(x-cxx,n-cnn);if(d<R*0.92){const t=Math.max(0,(d-R*0.55)/(R*0.37));hv[j*R1+i]=Math.min(hv[j*R1+i],o.e1+4+t*t*(o.e0-o.e1)*0.15);}}});\n'
def R(h,a,b,n=1):
    assert h.count(a)==n,(h.count(a),a[:90]); return h.replace(a,b)
def add_falls(h,falls,clear,old_start,old_end,extra=''):
    """falls: list of cliffFall option dicts (JS keys); clear: [[x,n,r],...]; replaces h[old_start:old_end_incl] with the new landmark code."""
    m=re.search(r'const C=\{x0:-?\d+,x1:-?\d+,n0:-?\d+,n1:-?\d+,ve:[\d.]+\};\n?',h)
    h=h[:m.end()]+'const LMFALLS='+json.dumps(falls)+';const LMCLEAR='+json.dumps(clear)+';function lmClear(x,n){return LMCLEAR.some(c=>Math.hypot(x-c[0],n-c[1])<c[2]);}\n'+h[m.end():]
    a='hv[j*R1+i]=base+(H(x,n)-base)*mask(x,n);}\n'; h=R(h,a,a+CARVE)
    h=R(h,'q=qOf(x,n);if(q>0.93)continue;','q=qOf(x,n);if(q>0.93||lmClear(x,n))continue;')
    i=h.index(old_start); j=h.index(old_end,i)+len(old_end)
    code=KIT+CLIFF+'  LMFALLS.forEach(o=>cliffFall(Object.assign({mat:FOAM},o)));\n'+extra+'  anim.water={fallTex,rings,mist};\n'
    return h[:i]+code+h[j:]
def checks(h):
    assert h.count('/* gt-roam v1')==1 and h.count('/* gt-ground v1')==1 and h.count('gt-widgets.js')==1 and 'dim.visible=!on' not in h and re.search(r'<nav class="sitemenu',h)
