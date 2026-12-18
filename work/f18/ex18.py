
import json,sys,math
k=sys.argv[1]; d=f'/home/user/claude/parks/{k}/'
W=json.load(open(d+k+'_ways.json')); N=json.load(open(d+k+'_nodes.json'))
def L(p):
    s=0
    for a,b in zip(p,p[1:]): s+=math.hypot((b[0]-a[0])*math.cos(math.radians(a[1]))*364000,(b[1]-a[1])*364000)
    return s/5280
for w in W:
    if w['k'] in ('path','footway','track','steps','bridleway','cycleway') or w['n'] or w['k'] in('stream','river','waterfall','cliff'):
        print('W',w['id'],w['k'],repr(w['n']),round(L(w['p']),2),w['p'][0],w['p'][-1],{a:b for a,b in w['tags'].items() if a in('ref','sac_scale','bridge','access','informal')})
for n in N: print('N',n['id'],n['p'],{a:b for a,b in n['tags'].items() if a in('name','natural','tourism','amenity','ele','height','waterway')})
