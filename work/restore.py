
import os,subprocess,zipfile,requests,json,shutil,glob,io
P='/home/user/claude/parks'
def _dl(fid):
    r,e=run_composio_tool('GOOGLEDRIVE_DOWNLOAD_FILE',{'fileId':fid},account='googledrive_ajava-dirhem')
    return requests.get(r['data']['downloaded_file_content']['s3url']).content
if not os.path.exists(P+'/lib.py'):
    os.makedirs(P,exist_ok=True)
    zipfile.ZipFile(io.BytesIO(_dl('13NVS4n4hPtDHXh_p0SvCSkg3au0reiZn'))).extractall(P)
    zipfile.ZipFile(io.BytesIO(_dl('1RSiZRNQeV3g5ExFuzccK-S4mLLSz8Uk4'))).extractall(P)
    for n,i in {'wb6.py':'16wYaVyATApLWkO3tGcpEr3lDhLjBSio2','gtb_seo2.py':'12UsUEylps8io30iPEOv5RGt9syViWhnJ','gt_roam_v1.js':'1rF70LlcFlBpzYmJYvtSmkZKskGFbkvAW'}.items(): open(f'{P}/{n}','wb').write(_dl(i))
    subprocess.run(f"cd {P} && sed -i 's#/home/claude#/home/user/claude#g' *.py",shell=True)
    os.makedirs('/mnt/files/gtb/cfg',exist_ok=True); os.makedirs('/mnt/files/gtb/logs',exist_ok=True); shutil.copy(P+'/wb6.py','/mnt/files/gtb/wb6.py')
    # my configs from the work branch
    for n in ['snoqualmie_sheet.py','marymere_sheet.py','gtb_fetch_1214pm.py']:
        try:
            b=requests.get(f'https://raw.githubusercontent.com/ypan-design/gracetrail/gtb-work/work/{n}',timeout=30)
            if b.status_code==200: open(f'{P}/{n}','wb').write(b.content)
        except Exception: pass
if not os.path.isdir('/home/user/gtsite/.git'):
    subprocess.run("cd /home/user && git clone -q --depth 1 --filter=blob:none --sparse https://github.com/ypan-design/gracetrail.git gtsite && cd gtsite && git sparse-checkout set --no-cone '/*.html' '/*/index.html' '/geo.js' '/keyplan.svg' '/sitemap.xml' '/gt-widgets.js'",shell=True)
os.makedirs('/home/user/claude/site',exist_ok=True)
if not os.path.islink('/home/user/claude/site/out'):
    if os.path.exists('/home/user/claude/site/out'): shutil.rmtree('/home/user/claude/site/out')
    os.symlink('/home/user/gtsite','/home/user/claude/site/out')
os.makedirs('/home/user/gtsite/photos',exist_ok=True)
subprocess.run('chmod -R a+rwX /home/user/claude /home/user/gtsite /mnt/files/gtb',shell=True)
print('restored', len(os.listdir(P)), len(os.listdir('/home/user/gtsite')))
