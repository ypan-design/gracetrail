
import os,json,time,re,io,base64,subprocess,shutil,requests,math,gc
from concurrent.futures import ThreadPoolExecutor
gtb_D='googledrive_ajava-dirhem'
def gtb_dl(i,out=None):
    r,e=run_composio_tool('GOOGLEDRIVE_DOWNLOAD_FILE',{'fileId':i},account=gtb_D)
    if e: raise Exception(e)
    c=r['data']['downloaded_file_content']; b=requests.get(c['s3url'],timeout=170).content
    os.makedirs('/home/user/gtb/rb',exist_ok=True); p=out or '/home/user/gtb/rb/'+c['name']; open(p,'wb').write(b); return p
def gtb_push(files,branch,msg):
    up=[{'path':k,'content':base64.b64encode(v if isinstance(v,bytes) else open(v,'rb').read()).decode(),'encoding':'base64'} for k,v in files.items()]
    r,e=run_composio_tool('GITHUB_COMMIT_MULTIPLE_FILES',{'owner':'ypan-design','repo':'gracetrail','branch':branch,'message':msg,'upserts':up},account='github_recon-estoc')
    d=(r or {}).get('data') or {}
    return e or d.get('new_commit_sha') or (d.get('commit') or {}).get('sha')
def gtb_bg(cmd,log,env=None):
    if os.path.exists(log): os.remove(log)
    subprocess.Popen(['bash','-c',f'({cmd}) > {log} 2>&1; echo EXIT $? >> {log}'],env=env or E,start_new_session=True)
def gtb_wait(log,sec=150):
    t=time.time()
    while time.time()-t<sec:
        if os.path.exists(log) and 'EXIT ' in open(log).read()[-30:]: break
        time.sleep(3)
    return open(log).read()[-3500:] if os.path.exists(log) else 'nolog'
E=dict(os.environ,LD_LIBRARY_PATH='/tmp/gtlibs/usr/lib/x86_64-linux-gnu:/tmp/gtlibs/lib/x86_64-linux-gnu',PLAYWRIGHT_BROWSERS_PATH='/root/.cache/ms-playwright')
RAW='https://raw.githubusercontent.com/ypan-design/gracetrail/'
P='/home/user/claude/parks'
os.makedirs('/tmp/gts',exist_ok=True)
if not os.path.exists('/tmp/gts/three.js'):
    for n in (): open('/tmp/gts/'+n,'wb').write(requests.get(RAW+'social-assets/social/'+n,timeout=60).content)
    open('/tmp/gts/three.js','wb').write(requests.get('https://raw.githubusercontent.com/mrdoob/three.js/r128/build/three.min.js',timeout=60).content)
if not os.path.exists('/tmp/gts/setup.log'):
    gtb_bg("""mkdir -p /tmp/debs /tmp/gtlibs && cd /tmp/debs && sudo apt-get update -qq; apt-get download libnspr4 libnss3 libatk1.0-0t64 libatk-bridge2.0-0t64 libdbus-1-3 libxcomposite1 libxdamage1 libxfixes3 libxrandr2 libgbm1 libxkbcommon0 libasound2t64 libatspi2.0-0t64 libwayland-server0 libdrm2 libxshmfence1 libxi6 libxext6 libxrender1 libx11-6 libxcb1 libxau6 libxdmcp6 libbsd0 libmd0 libcups2t64 libavahi-client3 libavahi-common3 libavahi-common-data; for d in *.deb; do dpkg -x $d /tmp/gtlibs; done; pip install -q playwright; python3 -m playwright install chromium-headless-shell""",'/tmp/gts/setup.log',dict(os.environ))
print('boot ok',time.strftime('%H:%M'))

def gtb_up(fid,obj,name,mt='application/json'):
    p='/tmp/up_'+name; open(p,'w').write(obj if isinstance(obj,str) else json.dumps(obj,ensure_ascii=False,indent=1))
    u,e=upload_local_file(p); u=u.get('data',u) if isinstance(u,dict) else u
    r,e2=run_composio_tool('GOOGLEDRIVE_UPLOAD_UPDATE_FILE',{'fileId':fid,'file_to_upload':{'name':name,'mimetype':mt,'s3key':u['s3key']}},account=gtb_D)
    return e or e2 or 'saved '+name

# GTB_RESTORE
import zipfile
def gtb_restore(slugs):
    os.makedirs('/home/user/gtsite/photos',exist_ok=True)
    for s_ in slugs:
        if not os.path.exists(f'{P}/{s_}/{s_}_meta.json'): os.makedirs(f'{P}/{s_}',exist_ok=True); zipfile.ZipFile(f'/mnt/files/gtb/data/{s_}.zip').extractall(f'{P}/{s_}')
        for f in os.listdir(f'/mnt/files/gtb/photos/{s_}'):
            if f.startswith('pl_') and not os.path.exists('/home/user/gtsite/photos/'+f): shutil.copy(f'/mnt/files/gtb/photos/{s_}/{f}','/home/user/gtsite/photos/'+f)
    for f in (os.listdir('/mnt/files/gtb/photos_pm') if os.path.exists('/mnt/files/gtb/photos_pm') else []):
        if not os.path.exists('/home/user/gtsite/photos/'+f): shutil.copy('/mnt/files/gtb/photos_pm/'+f,'/home/user/gtsite/photos/'+f)
