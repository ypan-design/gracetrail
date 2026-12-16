
import os,json,subprocess,urllib.request,time,re,base64,requests
M='/mnt/files/gtb_d16'; P='/home/user/claude/parks'; os.makedirs('/tmp/gts',exist_ok=True); os.makedirs('/home/user/gtsite',exist_ok=True)
src=urllib.request.urlopen('https://raw.githubusercontent.com/ypan-design/gracetrail/gtb-work/work/lite.py').read().decode()
exec(src.split('# GTB_RESTORE')[0])
def light_page(s,branch='main'):
    os.makedirs('/home/user/gtsite/'+s,exist_ok=True); open(f'/home/user/gtsite/{s}/index.html','wb').write(requests.get(RAW+f'{branch}/{s}/index.html',timeout=60).content)
def serve():
    subprocess.run('pkill -f "http.server 8778"',shell=True); subprocess.Popen(['python3','-m','http.server','8778','--bind','127.0.0.1'],cwd='/home/user/gtsite',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,start_new_session=True)
