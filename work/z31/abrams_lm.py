"""Abrams Falls landmark rebuild (GracesTrail_Daily 2026-12-31 5:43 AM). In: held trimmed page (p24/retro_hold); out: page with the falls rebuilt from photos."""
import re,json,sys,os
D=os.path.dirname(os.path.abspath(__file__))
exec(open(D+'/gtb_transplant.py').read().split("if __name__")[0]); exec(open(D+'/keep.py').read())
KIT=open(D+'/retro.js').read(); J=json.dumps
def R(h,a,b,n=1):
    assert h.count(a)==n,(h.count(a),a[:70]); return h.replace(a,b)
def clear(s,c):
    g='const x=p.x+(r()-.5)*500,n=p.n+(r()-.5)*500;'
    if s.count(g)==1: s=R(s,g,g+'if('+J(c)+'.some(c=>Math.hypot(x-c[0],n-c[1])<c[2]))continue;')
    s=R(s,'q=qOf(x,n);if(q>0.93)continue;','q=qOf(x,n);if(q>0.93||GTB_CLEAR.some(c=>Math.hypot(x-c[0],n-c[1])<c[2]))continue;')
    m=re.search(r'const C=\{x0:-?\d+,x1:-?\d+,n0:-?\d+,n1:-?\d+,ve:[\d.]+\};\n?',s); return s[:m.end()]+'const GTB_CLEAR='+J(c)+';'+s[m.end():]
ROCK=['#5C5449','#6B6256','#4A443C','#7A6E5E','#565048']
W0,W1,DROP,POOL=[float(x) for x in (sys.argv[3:7] if len(sys.argv)>6 else (1300,1922,1521,800))]
h=open(sys.argv[1]).read()
i=h.index('  // Abrams Falls: wide, low fall'); e='  anim.water={fallTex,rings,mist};\n'; j=h.index(e,i)+len(e)
js=(KIT+"  // Abrams Falls (photos): Abrams Creek pours over a broad dark sandstone ledge in one heavy white sheet off one side of the ledge, only about 20 feet high, into a pool about 100 feet across; drawn several times life size so it reads on this wide map\n"
 +"  curtainFall([-7980,6370],[-7976,6425],{w:%d,e0:%d,e1:%d,n:17,bow:40,river:400,pool:%d,rock:%s,blocks:14,st:[[0.22,0.28,0,0.4,0.5],[-0.42,-0.46,0.12,0.07,0.11]]});\n"%(W0,W1,DROP,POOL,J(ROCK))
 +e)
h=h[:i]+js+h[j:]
h=clear(h,[[-7978,6650,2000],[-7985,6150,1300]])
h=R(h,'const GTB_CLEAR=','function lmClear(x,n){return Math.hypot(x+7978,n-6600)<2100;}\nconst GTB_CLEAR=')
h=R(h,'const VIEWAZ={"all":0.35,"A":0.35};','const VIEWAZ={"all":0.35,"A":3.0};')
h=R(h,'{k:"otter",path:[-7975,6650,-8010,6900],per:18}','{k:"otter",path:[-9008,6503,-9283,6147],per:18}')
checks(h); open(sys.argv[2],'w').write(h); print('ok',len(h))
