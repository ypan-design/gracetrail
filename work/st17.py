
import threading
from PIL import Image
HD={'User-Agent':'GracesTrail/1.0 (gracestrail.com; gracemxapan@gmail.com)'}
exec(open('/mnt/files/gt/pk.py').read())
CM=json.load(open('/mnt/files/gtb/cm17.json')); _s=json.load(open('/mnt/files/gtb/sp17.json')); SEL=_s['sel']; ITEMS=_s['items']
def grab2(a):
    url,fn=a; p='/mnt/files/gtb/ph17/'+fn
    if os.path.exists(p): return fn,True
    for t in range(4):
        try:
            r=requests.get(url,headers=HD,timeout=25)
            if r.status_code==200:
                im=Image.open(io.BytesIO(r.content)).convert('RGB'); im=im.resize((560,int(im.height*560/im.width))); b=io.BytesIO(); im.save(b,'JPEG',quality=82); open(p,'wb').write(b.getvalue()); return fn,True
        except Exception as e: pass
        time.sleep(3+2*t)
    return fn,False
PKI={'adams':dict(flower=dict(bcolumbine=2,monument=5,fireweed=7,fairyslipper=11,twinflower=12,pinedrops=16),animal=dict(moose=18,marmot=22,squirrel=24,swift=27,osprey=32)),
'glenellis':dict(flower=dict(bunchberry=37,bluebead=40,ptrillium=43,hobblebush=46,ladyslipper=48,woodsorrel=53),animal=dict(moose=18,squirrel=56,bear=58,nutcracker=60)),
'hedgecreek':dict(flower=dict(umbrella=66,dogwood=69,deerbrush=73,sorchid=75,leopardlily=80,rlarkspur=82),animal=dict(swift=27,squirrel=87,steller=92,bear=58)),
'battlecreek':dict(flower=dict(firecracker=94,cliffrose=98,segolily=100,balsamroot=103,sweetvetch=105,milkvetch=109),animal=dict(goat=111,bighorn=116,squirrel=117,quail=120,snake=124,jay=128)),
'noccalula':dict(flower=dict(oakhydrangea=130,mtlaurel=134,elforpine=137,jessamine=139,strawbush=142,cardflower=144),animal=dict(heron=147,turtle=151,squirrel=153,cardinal=158,egret=160))}
PLI={'adams':[18,20,21,30,38,41],'glenellis':[6,8,10,11,18],'hedgecreek':[2],'battlecreek':[5,11,13,14,16],'noccalula':[0,1,8,10,11]}
