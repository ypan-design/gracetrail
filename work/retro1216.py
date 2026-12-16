"""Dec 16 PM one-trail retrofits: pinnacle-peak, rattlesnake-ledge, old-rag, hawksbill-crag"""
import re,json,sys
exec(open(TRP).read().split("if __name__")[0]); exec(open(DRP).read())
TXT={
'pinnacle-peak':('C','One trail around a granite pinnacle','Pinnacle Peak is a 3,169-ft granite spire in north Scottsdale. The city park around it has one trail, out and back along the mountain below the summit, past Grandview and Owl’s Rest to the west end. You can turn around at any of them. The summit itself is for rock climbers only. Click anything on the trail for a quick note.','Lettered stops belong to the one trail on this map: A3 is Grandview and A5 is Owl’s Rest. Mileage is counted on the way out.','AllTrails lists 4.0 mi.'),
'rattlesnake-ledge':('B','A rock ledge above Rattlesnake Lake','Rattlesnake Mountain rises straight out of Rattlesnake Lake at the edge of the Cedar River Watershed, Seattle’s main water supply, about 35 miles east of the city. The trail starts at the lake and climbs through mossy forest to Rattlesnake Ledge, a flat rock with a big drop and a view over the water. Click anything on the trail for a quick note.','Lettered stops belong to the one trail on this map: A5 is Rattlesnake Ledge. All miles start at the parking lot.','AllTrails lists 5.5 mi for its version.'),
'old-rag':('C','Granite scramble in the Blue Ridge','Old Rag stands apart from the main Blue Ridge on the east side of Shenandoah National Park, a bare granite summit above the farms of Madison and Rappahannock counties. The classic circuit goes up the ridge, over the famous rock scramble to the summit, and back down the Saddle Trail and the fire road. Click anything on the trail for a quick note.','Lettered stops belong to the one trail on this map, in order around the loop: A4 is the start of the rock scramble and A5 is the summit.',''),
'hawksbill-crag':('B','Hawksbill Crag and the bluff line','Hawksbill Crag, also called Whitaker Point, is a sandstone ledge that juts out from a bluff about 150 feet above the forest in the Upper Buffalo Wilderness of the Ozark National Forest, near the headwaters of the Buffalo River. The trail is about 1.5 miles one way, downhill on the way in, along a creek past Haley Falls and then the top of the bluff. Click anything on the trail for a quick note.','Lettered stops belong to the one trail on this map: A3 is Haley Falls, which only runs after rain, and A5 is the crag.','AllTrails lists 2.7 mi.')}
def retro(slug,h):
    k,h2,p,num,dst=TXT[slug]; h=drop(h,k)
    m=re.search(r'<h2>[^<]*</h2></div>\n    <p>.*?</p>',h); h=h[:m.start()]+f'<h2>{h2}</h2></div>\n    <p>{p}</p>'+h[m.end():]
    ns=list(re.finditer(r'<p class="note">(.*?)</p>',h)); a=ns[0]; h=h[:a.start(1)]+num+h[a.end(1):]
    T=json.loads(getc(h,'TRAILS'))
    if dst and dst not in T[0]['desc']: T[0]['desc']=T[0]['desc'].rstrip()+' '+dst
    h=h.replace(' Trail B stays on the road and fire road instead.','')
    h=setc(h,'TRAILS',json.dumps(T,ensure_ascii=False,separators=(',',':')))
    assert h.count('/* gt-roam v1')==1 and h.count('/* gt-ground v1')==1 and h.count('gt-widgets.js')==1
    return h
LEDGE='''const ledge=(g,top,und,lay)=>{const sh=p=>{const s=new THREE.Shape();p.forEach((a,i)=>i?s.lineTo(a[0],a[1]):s.moveTo(a[0],a[1]));return s;},slab=(p,y,d,c)=>{const e=new THREE.ExtrudeGeometry(sh(p),{depth:d,bevelEnabled:false});e.rotateX(-Math.PI/2);part(g,e,c,0,y,0,1,1,1,1.03);};top.forEach(a=>slab(...a));und.forEach(a=>slab(...a));lay.forEach(([x,y,z,w,h,d,c,r])=>{const m=part(g,box,c,x,y,z,w,h,d,1.03);rot(m,0,r||0,0);});};'''
def landmarks(slug,h):
    def r(a,b):
        nonlocal h
        assert h.count(a)==1,(h.count(a),a[:60]); h=h.replace(a,b)
    if slug=='hawksbill-crag':
        i=h.index('  // Hawksbill Crag: sandstone ledge jutting'); j=h.index('  // bluff-line boulders',i)
        h=h[:i]+'''  // Hawksbill Crag (photos): a long flat sandstone beak that narrows to a point, hanging out over the trees from a layered bluff
  {'''+LEDGE+'''const q=G(5155,-2701);const g=new THREE.Group();g.position.copy(q);g.rotation.y=5.061;g.position.y+=2.3;world.add(g);g.scale.set(1.35,1.35,1.35);
   ledge(g,[[[[-1.6,-1.5],[0.2,-1.15],[1.6,-0.72],[2.9,-0.22],[3.15,0.02],[2.8,0.2],[1.5,0.55],[0.2,0.95],[-1.6,1.4]],0,0.3,"#C9B691"]],
    [[[[-1.6,-1.35],[0.2,-1.0],[1.4,-0.6],[2.45,-0.15],[1.3,0.42],[0.2,0.8],[-1.6,1.25]],-0.28,0.28,"#A8957A"],[[[-1.6,-1.2],[0.1,-0.9],[1.2,-0.4],[1.6,-0.05],[1.0,0.35],[0.1,0.7],[-1.6,1.1]],-0.56,0.28,"#8F7E64"]],
    [[-0.7,-1.0,0,1.8,0.9,3.2,"#B09D7C"],[-0.75,-1.75,0.1,1.6,0.6,3.9,"#8C7B63"],[-0.6,-2.35,-0.1,1.9,0.6,3.6,"#A8957A"],[-0.7,-2.95,0.1,1.8,0.6,4.2,"#7D6E58"],[-0.9,-1.2,-2.3,1.3,1.6,1.4,"#9C8A6C",0.2],[-0.9,-1.4,2.3,1.3,1.8,1.4,"#A08E70",-0.2],[-0.9,-3.6,0,2.0,0.8,4.6,"#9C8A6C"]]);
   const tr=part(g,new THREE.ConeGeometry(0.28,1.0,6),"#3E6B3A",-0.7,0.95,0.7,1,1,1,1.06);part(g,cyl,"#6B4F3A",-0.7,0.4,0.7,0.05,0.3,0.05,0);}
'''+h[j:]
    if slug=='rattlesnake-ledge':
        r('rock(-2373,438,0.8,PAL.stone);','''
  // Rattlesnake Ledge (photos): a bare, flat gray rock platform with a sheer drop on the lake side
  {'''+LEDGE+'''const q=G(-2400,470);const g=new THREE.Group();g.position.copy(q);g.rotation.y=-0.927;g.position.y+=0.35;world.add(g);g.scale.set(1.15,1.15,1.15);
   ledge(g,[[[[-1.3,-1.7],[0.6,-1.9],[1.7,-1.1],[2.0,-0.1],[1.7,0.9],[0.8,1.6],[-1.3,1.5]],0,0.32,"#B7B4AA"]],
    [[[[-1.3,-1.5],[0.5,-1.7],[1.5,-1.0],[1.75,0],[1.45,0.8],[0.6,1.4],[-1.3,1.3]],-0.5,0.5,"#8E8C84"]],
    [[0.35,-1.0,-0.95,1.9,1.1,1.0,"#A3A198",0.08],[0.6,-1.1,0.05,1.9,1.3,1.0,"#8A887F",-0.05],[0.2,-1.0,0.95,1.8,1.1,0.9,"#9B9990",-0.12],[0.4,-2.0,-0.5,1.8,1.1,1.5,"#7C7A72",0.05],[0.35,-2.0,0.75,1.7,1.1,1.2,"#95938A",-0.08],[0.2,-2.9,0,1.8,1.0,2.6,"#84827A"]]);
   part(g,box,"#C9C6BC",0.3,0.42,-0.9,0.7,0.2,0.6,1.04);part(g,box,"#ACA99F",-0.5,0.45,0.6,0.6,0.28,0.7,1.04);}
  ''')
    c={'hawksbill-crag':'[[5155,-2701,430],[5330,-3120,430],[5500,-3500,430],[5750,-3050,430],[6100,-3400,430]]','rattlesnake-ledge':'[[-2400,470,330],[-2200,200,330],[-1950,-150,330]]'}.get(slug)
    if c: r('q=qOf(x,n);if(q>0.93)continue;','q=qOf(x,n);if(q>0.93||'+c+'.some(c=>Math.hypot(x-c[0],n-c[1])<c[2]))continue;')
    return h
