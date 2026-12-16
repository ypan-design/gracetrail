import subprocess as _s
_s.run('swapon --show | grep -q swapgt || (sudo fallocate -l 2G /home/swapgt; sudo chmod 600 /home/swapgt; sudo mkswap /home/swapgt; sudo swapon /home/swapgt)',shell=True,capture_output=True)

import os,io,json,requests,zipfile,subprocess,time,glob,re,math,shutil,base64
from concurrent.futures import ThreadPoolExecutor
P='/home/user/claude/parks'; GA='googledrive_ajava-dirhem'; R='https://raw.githubusercontent.com/ypan-design/gracetrail/'
os.makedirs(P,exist_ok=True); os.makedirs('/tmp/gts',exist_ok=True); os.makedirs('/home/user/gtsite/photos',exist_ok=True); os.makedirs('/home/user/claude/site',exist_ok=True)
if not os.path.exists(P+'/lib.py'): zipfile.ZipFile('/mnt/files/gt/parks.zip').extractall(P)
if not os.path.exists('/home/user/claude/site/out'): os.symlink('/home/user/gtsite','/home/user/claude/site/out')
for f in ('geo.js','keyplan.svg','sitemap.xml','index.html','hidden-valley/index.html'):
    q='/home/user/gtsite/'+f
    if not os.path.exists(q): os.makedirs(os.path.dirname(q),exist_ok=True); open(q,'wb').write(requests.get(R+'main/'+f,timeout=60).content)
def gtb_b(fid):
    r,e=run_composio_tool('GOOGLEDRIVE_DOWNLOAD_FILE',{'fileId':fid},account=GA)
    if e: raise Exception(str(e)[:300])
    return requests.get(r['data']['downloaded_file_content']['s3url'],timeout=120).content
src=open(P+'/lite.py').read().split('# GTB_RESTORE')[0].replace("if not os.path.exists('/tmp/gts/setup.log'):","if False:")
exec(src)
if not os.path.exists('/tmp/gts/setup.log'):
    if os.path.exists('/mnt/files/gt/chrome.tgz'):
        gtb_bg('tar xzf /mnt/files/gt/chrome.tgz -C / ; pip install -q playwright','/tmp/gts/setup.log',dict(os.environ))
    else:
        gtb_bg("""mkdir -p /tmp/debs /tmp/gtlibs && cd /tmp/debs && sudo apt-get update -qq; apt-get download libnspr4 libnss3 libatk1.0-0t64 libatk-bridge2.0-0t64 libdbus-1-3 libxcomposite1 libxdamage1 libxfixes3 libxrandr2 libgbm1 libxkbcommon0 libasound2t64 libatspi2.0-0t64 libwayland-server0 libdrm2 libxshmfence1 libxi6 libxext6 libxrender1 libx11-6 libxcb1 libxau6 libxdmcp6 libbsd0 libmd0 libcups2t64 libavahi-client3 libavahi-common3 libavahi-common-data >/dev/null 2>&1; for d in *.deb; do dpkg -x $d /tmp/gtlibs; done; pip install -q playwright; python3 -m playwright install chromium-headless-shell >/dev/null 2>&1; tar czf /tmp/chrome.tgz -C / tmp/gtlibs root/.cache/ms-playwright && cp /tmp/chrome.tgz /mnt/files/gt/chrome.tgz""",'/tmp/gts/setup.log',dict(os.environ))
for n in ('gt_capture.py','gt_social.py'):
    if not os.path.exists('/tmp/gts/'+n): open('/tmp/gts/'+n,'w').write(requests.get(R+'social-assets/social/'+n).text.replace('device_scale_factor=2','device_scale_factor=1.2').replace('"--use-gl=','"--no-sandbox","--use-gl=',1))
if not os.path.exists('/tmp/gts/kitten.webp'): open('/tmp/gts/kitten.webp','wb').write(requests.get(R+'main/kitten.webp').content)
def unz(k):
    if not os.path.exists(f'{P}/{k}/{k}_meta.json'): os.makedirs(f'{P}/{k}',exist_ok=True); zipfile.ZipFile(f'/mnt/files/gtb/data/{k}.zip').extractall(f'{P}/{k}')

SH_=open(P+'/lite.py') and requests.get(R+'gtb-work/work/gtb_shot16.py').text.replace('/mnt/files/gtb_d16/out','/tmp/out') if not os.path.exists('/tmp/gts/shot.py') else None
if SH_: open('/tmp/gts/shot.py','w').write(SH_)
os.makedirs('/tmp/out',exist_ok=True)
def gtb_pg(s,br='main'):
    os.makedirs('/home/user/gtsite/'+s,exist_ok=True); open(f'/home/user/gtsite/{s}/index.html','wb').write(requests.get(R+f'{br}/{s}/index.html',timeout=60).content)
def gtb_serve():
    subprocess.run('pkill -f "http.server 8778"',shell=True); subprocess.Popen(['python3','-m','http.server','8778','--bind','127.0.0.1'],cwd='/home/user/gtsite',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,start_new_session=True)
def gtb_shots(slugs,log='/tmp/gts/sh.log',extra=''):
    gtb_serve(); gtb_bg(' ; '.join(f'timeout 240 python3 /tmp/gts/shot.py {s} {extra}; sleep 2' for s in slugs),log)

shutil.copy('/mnt/files/gt/shot2.py','/tmp/gts/shot2.py')
def gtb_shots(jobs,log='/tmp/gts/sh.log'):
    """jobs: list of (slug,[views])"""
    gtb_serve(); gtb_bg(' ; '.join(f'timeout 150 python3 /tmp/gts/shot2.py {s} {v}' for s,vs in jobs for v in vs),log)

def unz(k):
    if not os.path.exists(f'{P}/{k}/{k}_dem.npy'): os.makedirs(f'{P}/{k}',exist_ok=True); zipfile.ZipFile(f'/mnt/files/gtb/data/{k}.zip').extractall(f'{P}/{k}')
