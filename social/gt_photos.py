"""Grace's Trail: find REAL photos taken at a park, for social posts.
  python3 gt_photos.py <slug> "<park name, state>" <out_dir>
Writes out_dir/candidates.json and out_dir/sheet.jpg (numbered contact sheet).
- Scenery/hiker photos: Wikimedia Commons, geotagged within ~3 km, CC0 / CC BY / CC BY-SA / public domain only.
- Animals: iNaturalist research-grade observations within ~4 km, licensed CC0 / CC BY / CC BY-SA,
  the most-observed mammals, birds, reptiles and amphibians, best-faved photo per species.
Never NC or ND licences. Every item carries photographer, licence, date and source URL for credits.
"""
import json, os, re, sys, requests
from PIL import Image, ImageDraw
H = {'User-Agent': 'GracesTrail/1.0 (gracestrail.com; gracemxapan@gmail.com)'}
OK_LIC = ('CC0', 'CC BY', 'Public domain', 'PDM')
SKIP = re.compile(r'map|logo|diagram|chart|plan|svg|flag|seal|coat of arms|sign of|poster|icon', re.I)

def coords(slug, name):
    try:
        idx = requests.get('https://gracestrail.com/search/index.json', headers=H, timeout=30).json()
        if slug in idx and idx[slug].get('ll'):
            return idx[slug]['ll']
    except Exception:
        pass
    r = requests.get('https://nominatim.openstreetmap.org/search', params={'q': name, 'format': 'json', 'limit': 1}, headers=H, timeout=30).json()
    return [float(r[0]['lat']), float(r[0]['lon'])] if r else None

def commons(lat, lng, radius=3000, n=60):
    r = requests.get('https://commons.wikimedia.org/w/api.php', params={
        'action': 'query', 'generator': 'geosearch', 'ggscoord': f'{lat}|{lng}', 'ggsradius': min(radius, 10000),
        'ggslimit': n, 'ggsnamespace': 6, 'prop': 'imageinfo', 'iiprop': 'url|extmetadata|size|mime',
        'iiurlwidth': 1600, 'format': 'json'}, headers=H, timeout=60).json()
    out = []
    for p in (r.get('query', {}).get('pages', {}) or {}).values():
        if not p.get('imageinfo'): continue
        ii = p['imageinfo'][0]; m = ii.get('extmetadata', {})
        lic = m.get('LicenseShortName', {}).get('value', '')
        if not lic.startswith(OK_LIC) or 'NC' in lic or 'ND' in lic: continue
        if ii.get('mime') != 'image/jpeg' or (ii.get('width') or 0) < 1200 or SKIP.search(p['title']): continue
        out.append({'kind': 'scene', 'title': p['title'][5:], 'lic': lic,
                    'by': re.sub('<[^>]+>', '', m.get('Artist', {}).get('value', '')).strip()[:60],
                    'date': re.sub('<[^>]+>', '', m.get('DateTimeOriginal', {}).get('value', ''))[:10],
                    'url': ii.get('thumburl'), 'src': ii.get('descriptionurl'), 'w': ii['width'], 'h': ii['height']})
    return out

def inat(lat, lng, radius_km=4, species=8):
    base = 'https://api.inaturalist.org/v1/'
    sc = requests.get(base + 'observations/species_counts', params={
        'lat': lat, 'lng': lng, 'radius': radius_km, 'quality_grade': 'research',
        'iconic_taxa': 'Mammalia,Aves,Reptilia,Amphibia', 'per_page': 30}, headers=H, timeout=60).json()
    out = []
    for x in sc.get('results', []):
        t = x['taxon']
        obs = requests.get(base + 'observations', params={
            'lat': lat, 'lng': lng, 'radius': radius_km, 'taxon_id': t['id'], 'quality_grade': 'research',
            'photo_license': 'cc0,cc-by,cc-by-sa', 'order_by': 'votes', 'per_page': 3, 'photos': 'true'}, headers=H, timeout=60).json()
        for o in obs.get('results', [])[:2]:
            ph = o['photos'][0]
            out.append({'kind': 'animal', 'name': (t.get('preferred_common_name') or t['name']).capitalize(),
                        'sci': t['name'], 'count': x['count'], 'by': o['user'].get('name') or o['user']['login'],
                        'lic': (ph.get('license_code') or '').upper().replace('CC-BY', 'CC BY').replace('-SA', '-SA'),
                        'date': o.get('observed_on'), 'place': o.get('place_guess'),
                        'url': ph['url'].replace('square', 'large'), 'src': o['uri']})
        if len({a['name'] for a in out}) >= species: break
    return out

def sheet(items, out_dir):
    W = 300; cols = 6; rows = (len(items) + cols - 1) // cols
    s = Image.new('RGB', (cols * W, max(1, rows) * (W + 34)), 'white'); d = ImageDraw.Draw(s)
    for i, it in enumerate(items):
        fp = os.path.join(out_dir, f'c{i:02d}.jpg')
        try:
            open(fp, 'wb').write(requests.get(it['url'], headers=H, timeout=60).content)
            im = Image.open(fp).convert('RGB'); it['file'] = fp; it['size'] = im.size
        except Exception:
            continue
        im.thumbnail((W, W)); x, y = (i % cols) * W, (i // cols) * (W + 34)
        s.paste(im, (x, y)); d.text((x + 4, y + W + 4), f"{i}: {(it.get('name') or it.get('title', ''))[:34]}", fill='black')
        d.text((x + 4, y + W + 18), f"{it['lic']} {it['size'][0]}x{it['size'][1]}", fill='gray')
    s.save(os.path.join(out_dir, 'sheet.jpg'), quality=75)

if __name__ == '__main__':
    slug, name, out = sys.argv[1], sys.argv[2], sys.argv[3]
    os.makedirs(out, exist_ok=True)
    ll = coords(slug, name)
    items = commons(*ll)[:18] + inat(*ll)
    sheet(items, out)
    json.dump({'slug': slug, 'name': name, 'll': ll, 'items': items}, open(os.path.join(out, 'candidates.json'), 'w'), indent=1)
    print(len(items), 'candidates', ll)
