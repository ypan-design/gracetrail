import os, re, json, time, base64, subprocess, requests, html as H
SH = '/home/user/sh'
os.makedirs(SH + '/site', exist_ok=True); os.makedirs(SH + '/out', exist_ok=True)
env = dict(os.environ, LD_LIBRARY_PATH=f'{SH}/libs/usr/lib/x86_64-linux-gnu:{SH}/libs/lib/x86_64-linux-gnu')
UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36'}

def gdl(fid):
    r, e = run_composio_tool('GOOGLEDRIVE_DOWNLOAD_FILE', {'fileId': fid}, account='googledrive_ajava-dirhem')
    return requests.get(r['data']['downloaded_file_content']['s3url']).content

_src = gdl('1t_2uCA-K4buvvLKlX_w0oB1Y6_zwmsaE').decode().replace("gt_ACCT = 'gmail_versor-vod'", "gt_ACCT = 'gmail_plier-coop'")
exec(_src, globals())

SHOTS = r'''
import sys, os, shutil
from playwright.sync_api import sync_playwright
slug=sys.argv[1]; out='/home/user/sh/out'; os.makedirs(out,exist_ok=True)
ARGS=["--no-sandbox","--use-gl=angle","--use-angle=swiftshader","--enable-unsafe-swiftshader","--ignore-gpu-blocklist","--disable-dev-shm-usage","--in-process-gpu","--disable-gpu-sandbox"]
with sync_playwright() as p:
    b=p.chromium.launch(args=ARGS,ignore_default_args=["--disable-gpu"])
    pg=b.new_page(viewport={"width":1200,"height":737})
    def route(r):
        u=r.request.url
        if 'three' in u and u.endswith('.js'): return r.fulfill(path='/home/user/sh/three128.js',content_type='application/javascript')
        if u.startswith('http://127.0.0.1'): return r.continue_()
        return r.abort()
    pg.route('**/*',route)
    pg.goto(f'http://127.0.0.1:8777/{slug}/',wait_until='load',timeout=90000); pg.wait_for_timeout(5000)
    pg.screenshot(path=f'{out}/{slug}-map.jpg',type='jpeg',quality=78); print('map',flush=True)
    vs=pg.eval_on_selector_all('#switch button[data-v]','els=>els.map(e=>e.dataset.v)')
    tr=[v for v in vs if v!='all']
    for v in tr:
        pg.click(f'#switch button[data-v="{v}"]'); pg.wait_for_timeout(3500)
        pg.screenshot(path=f'{out}/{slug}-{v}.jpg',type='jpeg',quality=78); print(v,flush=True)
    if len(tr)==1: shutil.copy(f'{out}/{slug}-{tr[0]}.jpg',f'{out}/{slug}-trail.jpg')
    b.close()
'''

def setup_shots():
    if not os.path.exists(SH + '/libs/usr/lib/x86_64-linux-gnu/libnss3.so'):
        cmd = f'''mkdir -p {SH}/debs {SH}/libs && cd {SH}/debs && sudo apt-get update -qq >/dev/null 2>&1; apt-get download libnspr4 libnss3 libatk1.0-0t64 libatk-bridge2.0-0t64 libdbus-1-3 libxcomposite1 libxdamage1 libxfixes3 libxrandr2 libgbm1 libxkbcommon0 libasound2t64 libatspi2.0-0t64 libwayland-server0 libdrm2 libxshmfence1 libxi6 libxext6 libxrender1 libx11-6 libxcb1 libxau6 libxdmcp6 libbsd0 libmd0 libcups2t64 libavahi-client3 libavahi-common3 libavahi-common-data >/dev/null 2>&1; for d in *.deb; do dpkg -x $d {SH}/libs; done; pip install -q playwright >/dev/null 2>&1; python3 -m playwright install chromium-headless-shell >/dev/null 2>&1'''
        subprocess.run(cmd, shell=True, timeout=150)
    if not os.path.exists(SH + '/three128.js'):
        open(SH + '/three128.js', 'wb').write(requests.get('https://raw.githubusercontent.com/mrdoob/three.js/r128/build/three.min.js', timeout=60).content)
    open(SH + '/shots.py', 'w').write(SHOTS)
    subprocess.Popen(['python3', '-m', 'http.server', '8777'], cwd=SH + '/site', stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)

def fetch_page(slug):
    os.makedirs(f'{SH}/site/{slug}', exist_ok=True)
    p = f'{SH}/site/{slug}/index.html'
    if not os.path.exists(p): open(p, 'wb').write(requests.get(f'https://raw.githubusercontent.com/ypan-design/gracetrail/main/{slug}/index.html', timeout=60).content)

def shots_bg(slugs, log='shots.log'):
    for s in slugs: fetch_page(s)
    cmd = 'cd ' + SH + ' && for s in ' + ' '.join(slugs) + '; do echo START $s; timeout 200 python3 shots.py $s; echo END $s $?; done >> ' + log + ' 2>&1'
    subprocess.Popen(['bash', '-c', cmd], env=env, start_new_session=True)

def page_info(slug):
    fetch_page(slug)
    s = open(f'{SH}/site/{slug}/index.html').read()
    i = s.find('TRAILS=['); d = 0
    for j in range(i + 7, len(s)):
        if s[j] == '[': d += 1
        elif s[j] == ']':
            d -= 1
            if d == 0: break
    T = json.loads(s[i + 7:j + 1])
    t = re.search(r'<h1[^>]*>(.*?)</h1>', s, re.S); t = re.sub('<[^>]+>', '', t.group(1)).strip() if t else slug
    return dict(title=H.unescape(t), trails=[dict(id=x['id'], name=x['name'], official=x.get('official'), unit=x.get('unit'), level=x.get('level'), desc=x.get('desc', '')) for x in T])

INFO = {}
GREEN = '#2E6B50'; INK = '#1D2B26'; GRAY = '#6B7B74'
def A_(url, text, bold=False): return f'<a href="{url}" style="color:{GREEN};{"font-weight:600;" if bold else ""}text-decoration:underline">{H.escape(text)}</a>'
def IMG(src, alt): return f'<img src="{src}" width="600" alt="{H.escape(alt)}" style="display:block;width:100%;max-width:600px;height:auto;border-radius:10px;border:1px solid #DCE7E0;margin:6px 0 4px">'
INTRO1 = "My name is Grace, and I'm a senior in high school. I love hiking, so I built <a href=\"https://gracestrail.com\" style=\"color:#2E6B50\">Grace&rsquo;s Trail</a>, a free website that turns hikes into 3D maps you can spin and explore, with the plants and animals you'll meet along the way. I hope it gets more people my age, and their families, outside."
IDEA = {'school': "Teachers could use the maps to preview a field trip, learn the plants before seeing them for real, or read contour lines and elevation profiles in math and geography.",
        'city': "It could help visitors pick the right trail before they go, and it might fit into nature programs, library story times, camps and teen volunteer projects.",
        'park': "It could help visitors and school groups pick the right walk before they go and learn the plants and animals they'll pass.",
        'group': "Hikers could use the maps to preview a trail before an outing, learn the plants and animals they'll pass, or share an easy first hike with friends and families who are new to the trails. If anyone in your group hikes there and spots something I got wrong, I would love to hear it."}
def build_html(greeting, intro2, pages, aud, ask):
    h = [f'<div style="font:15px/1.6 -apple-system,Segoe UI,Helvetica,Arial,sans-serif;color:{INK};max-width:640px">']
    for p_ in [greeting, INTRO1, intro2]: h.append(f'<p style="margin:0 0 14px">{p_}</p>')
    for slug, hook in pages:
        if slug not in INFO: INFO[slug] = page_info(slug)
        inf = INFO[slug]; url = f'https://gracestrail.com/{slug}/'
        h.append(f'<p style="margin:20px 0 4px;font:600 17px Georgia,serif">{A_(url, inf["title"])}</p>')
        h.append(f'<p style="margin:0 0 14px">{H.escape(hook)}</p>')
        h.append(f'<a href="{url}">' + IMG(f'https://gracestrail.com/outreach/{slug}-map.jpg', f'3D map of {inf["title"]}') + '</a>')
        h.append(f'<p style="margin:0 0 14px;font-size:14px">&#9654; {A_(url, "Open the " + inf["title"] + " 3D map", True)}</p>')
        for t in inf['trails']:
            turl = f'{url}#trail-{t["id"]}'
            h.append(f'<a href="{turl}">' + IMG(f'https://gracestrail.com/outreach/{slug}-{t["id"]}.jpg', f'{t["name"]} on the 3D map') + '</a>')
            h.append(f'<p style="margin:0 0 14px;font-size:14px">&#9654; {A_(turl, t["name"], True)} <span style="color:{GRAY};font-size:13px">({t["official"]} mi, {t["unit"]}, {str(t["level"]).lower()})</span></p>')
    h.append(f'<p style="margin:0 0 14px">On every map you can pick a trail to see it on its own, with its stops, elevation profile, and the plants and animals people see along the way. {IDEA[aud]}</p>')
    h.append(f'<p style="margin:0 0 14px">{ask}</p>')
    h.append('<p style="margin:0 0 14px">Everything on the site is free, with no ads and no sign-up. If anything on the maps is wrong, I would be really grateful to hear it so I can fix it.</p>')
    h.append('<p style="margin:0 0 4px">Thank you so much for your time,</p><p style="margin:0">Grace</p></div>')
    return '\n'.join(h)

MARK = ['ydsarch', 'YDS', 'tetheredpets', 'Tethered', 'redlinepermit', 'Redline', 'qc-research', 'Quantum Clinical', '818-445', 'Primrose', 'yifuxpan', 'Arcadia High']
def send_one(eid, city, to, cc, subject, html_):
    hr = int(time.strftime('%H', time.gmtime(time.time() - 8 * 3600)))
    assert 6 <= hr < 18, 'outside 6 AM-6 PM Pacific'
    bad = [m for m in MARK if m in html_ or m in subject]; assert not bad, bad
    rows = gt_tracker(); out, sent = gt_blocked(rows)
    dup = [x for x in [to] + cc if x.lower() in out or x.lower() in sent]
    if dup: return ('skip-dup', dup)
    for u in re.findall(r'https://gracestrail.com/outreach/[\w.-]+\.jpg', html_):
        if requests.get(u, timeout=20).status_code != 200: return ('wait-screenshot', u)
    tid = gt_gmail_send_checked(to, cc, subject, html_)
    rows.append(dict(date=time.strftime('%Y-%m-%d'), batch='2026-12-14', email_id=eid, cities=city, to=to, cc='; '.join(cc), subject=subject, thread_id=tid, status='sent', last_reply='', notes='catch-up after Gmail reconnect 2026-12-14; every trail screenshot inline'))
    gt_save_tracker(rows); return ('sent', tid)

def commit_shots(prefixes, msg):
    fs = [f for f in sorted(os.listdir(SH + '/out')) if f.startswith(tuple(prefixes))]
    if not fs: return ([], 'none')
    up = [{'path': 'outreach/' + f, 'content': base64.b64encode(open(f'{SH}/out/{f}', 'rb').read()).decode(), 'encoding': 'base64'} for f in fs]
    r, e = run_composio_tool('GITHUB_COMMIT_MULTIPLE_FILES', {'owner': 'ypan-design', 'repo': 'gracetrail', 'branch': 'main', 'message': msg, 'upserts': up})
    return fs, (e or r['data']['new_commit_sha'])

def emails(u):
    try: t = H.unescape(requests.get(u, headers=UA, timeout=12).text)
    except Exception as ex: return 'ERR ' + str(ex)[:60]
    return sorted(set(e.lower() for e in re.findall(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}', t) if not e.lower().endswith(('.png', '.jpg', '.gif', '.webp')) and 'sentry' not in e and 'wix' not in e))
