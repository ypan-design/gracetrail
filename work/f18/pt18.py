
import sys,json,math
sys.path.insert(0,'/home/user/claude/parks')
exec(open('/home/user/claude/parks/gtb_common.py').read().split('KITJS')[0]) if False else None
from lib import Park
k,lat0,lon0=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); pts=json.loads(sys.argv[4]); creek=sys.argv[5] if len(sys.argv)>5 else ''
p=Park(k,lat0,lon0)
for nm,(lon,lat) in pts.items():
    x,n=p.xy((lon,lat)); print(nm,round(x),round(n),'elev',round(p.elev(x,n)))
if creek:
    for cid in creek.split(','):
        w=p.WID[cid]['p']; print('creek',cid,[ (round(p.xy(q)[0]),round(p.xy(q)[1]),round(p.elev(*p.xy(q)))) for q in w[::max(1,len(w)//60)]])
