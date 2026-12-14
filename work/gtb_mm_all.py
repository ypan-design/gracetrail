exec(open('/mnt/files/gtb/wb6.py').read())
import shutil, subprocess
slug='marymere'
print(slug, gt6_fetch(slug,(48.040,-123.802,48.063,-123.774),15), flush=True)
ph=gt6_photos(slug,[('falls','Marymere Falls',['marymere']),('ranger','Storm King Ranger Station',['storm king','ranger'])],per=6)
shutil.copy(f'/mnt/files/gtb/photos/{slug}/meta.json',f'/mnt/files/gtb/photos/{slug}/photos_meta.json')
print(slug,'photos',{k:[(x['f'],x['by'],x.get('t','')[:40]) for x in v] for k,v in ph.items()}, flush=True)
r=subprocess.run(['python3','-u','marymere_sheet.py'],cwd='/home/user/claude/parks',capture_output=True,text=True); print(r.stdout[-2500:], r.stderr[-2500:], flush=True)
