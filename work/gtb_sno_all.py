exec(open('/mnt/files/gtb/wb6.py').read())
import shutil, subprocess
slug='snoqualmie'
print(slug, gt6_fetch(slug,(47.533,-121.850,47.549,-121.826),15), flush=True)
ph=gt6_photos(slug,[('falls','Snoqualmie Falls',['snoqualmie falls']),('lodge','Salish Lodge Snoqualmie Falls',['salish','lodge']),('trail','Snoqualmie Falls trail boardwalk',['trail','boardwalk','lower','river','plant','power']),('plant','Snoqualmie Falls Hydroelectric Plant',['plant','power','hydro'])],per=6)
shutil.copy(f'/mnt/files/gtb/photos/{slug}/meta.json',f'/mnt/files/gtb/photos/{slug}/photos_meta.json')
print(slug,'photos',{k:[(x['f'],x['by']) for x in v] for k,v in ph.items()}, flush=True)
r=subprocess.run(['python3','-u','snoqualmie_sheet.py'],cwd='/home/user/claude/parks',capture_output=True,text=True); print(r.stdout[-2500:], r.stderr[-2500:], flush=True)
