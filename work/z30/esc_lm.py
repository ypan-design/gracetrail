"""Escondido Falls landmark rebuild (GracesTrail_Daily 2026-12-30 12:43 PM). In: held trimmed page; out: page with falls rebuilt from photos."""
import re,json,sys,os
D=os.path.dirname(os.path.abspath(__file__))
exec(open(D+'/gtb_transplant.py').read().split("if __name__")[0]); exec(open(D+'/keep.py').read())
KIT=open(D+'/retro.js').read().replace('pos.push(v.x+ux*S*6,v.y+up-(sd?0.12:0),v.z-un*S*6)','pos.push(v.x+ux*S*(o.off||6),v.y+up-(sd?0.12:0),v.z-un*S*(o.off||6))'); J=json.dumps
def R(h,a,b,n=1):
    assert h.count(a)==n,(h.count(a),a[:70]); return h.replace(a,b)
def clear(s,c):
    g='const x=p.x+(r()-.5)*500,n=p.n+(r()-.5)*500;'
    s=R(s,g,g+'if('+J(c)+'.some(c=>Math.hypot(x-c[0],n-c[1])<c[2]))continue;')
    s=R(s,'q=qOf(x,n);if(q>0.93)continue;','q=qOf(x,n);if(q>0.93||GTB_CLEAR.some(c=>Math.hypot(x-c[0],n-c[1])<c[2]))continue;')
    m=re.search(r'const C=\{x0:-?\d+,x1:-?\d+,n0:-?\d+,n1:-?\d+,ve:[\d.]+\};\n?',s); return s[:m.end()]+'const GTB_CLEAR='+J(c)+';'+s[m.end():]
def veil(A,B,a,b,w0,w1,seed,st,rock,pool=0,nr=9,bs=0.45):
    return "  veilFall(%s,%s,{e0:%d,e1:%d,w0:%d,w1:%d,nr:%d,lift:0.75,off:28,bs:%s,seed:%d,pool:%s,rock:%s,st:%s});\n"%(J(A),J(B),a,b,w0,w1,nr,bs,seed,pool,J(rock),J(st))
MOSS=['#6E8F47','#5E7A3C','#7C9A52','#4F6B33','#A8997A']
UP=['#8A7F6E','#9C9079','#6E8F47','#7A6F5F','#5E7A3C']
h=open(sys.argv[1]).read()
i=h.index('  // Escondido Falls: the lower fall'); e='  anim.water={fallTex,rings,mist};\n'; j=h.index(e,i)+len(e)
js=(KIT
 +"  // Lower Escondido Falls (photos): about 50 feet of thin white strands spreading in a lacy veil over a bulging face of green moss and tan travertine, into a small shallow pool where the public trail ends; drawn about 2 times life size\n"
 +veil([-26,5930],[-46,5876],448,362,60,210,5,[[-0.55,-0.7,0.10,0.16],[-0.25,-0.32,0.12,0.2],[0.05,0.02,0.14,0.22],[0.32,0.42,0.11,0.18],[0.6,0.75,0.09,0.15]],MOSS,pool=40,nr=12,bs=0.32)
 +"  // Upper Escondido Falls (photos): a taller cascade, about 150 feet, stepping down a mossy rock wall above the lower falls; off limits to the public, seen from the end of the trail\n"
 +veil([80,6092],[14,6052],600,463,60,110,8,[[-0.3,-0.35,0.12,0.2],[0.1,0.15,0.14,0.24],[0.45,0.5,0.1,0.16]],UP,pool=18,nr=12,bs=0.32)
 +e)
h=h[:i]+js+h[j:]
h=clear(h,[[-38,5905,170],[-45,5862,150],[45,6070,170]])
h=R(h,'const VIEWAZ={"all":0.6,"A":0.6};','const VIEWAZ={"all":0.6,"A":-0.3};')
checks(h); open(sys.argv[2],'w').write(h); print('ok',len(h))
