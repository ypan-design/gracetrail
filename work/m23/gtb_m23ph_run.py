
import sys,json
exec(open('/home/user/claude/parks/gtb_m23ph.py').read())
k=sys.argv[1]; S=json.load(open(W+'spec_'+k+'.json'))
la,lo,rad=S['c']
sph={'animal':{},'flower':{}}
for grp,flower in (('animal',False),('flower',True)):
    for key,tid in S[grp].items():
        o=[]
        for rr in (rad,rad*4,80,250,600):
            o=obs(tid,la,lo,rr,3,flower)
            if o: break
            time.sleep(1)
        sph[grp][key]=o; print(grp,key,len(o),flush=True)
allsp=[x for g in sph.values() for v in g.values() for x in v]
sheet(allsp,W+'cs_sp_'+k+'.jpg')
pm=[];seen=set()
for (a,b,r) in S['pts']:
    for it in commons(a,b,r):
        if it['src'] in seen: continue
        seen.add(it['src']); pm.append(it)
for i,it in enumerate(pm): it['f']='../photos/pl_%sm23_%d.jpg'%(k,i)
sheet(pm[:96],W+'cs_pm_'+k+'.jpg',cols=8,Wd=200)
json.dump({'sph':sph,'pm':{str(i):it for i,it in enumerate(pm)}},open(W+'ph_'+k+'.json','w'))
print('done',len(allsp),len(pm),flush=True)
