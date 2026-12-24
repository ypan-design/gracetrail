
exec(open('/home/user/claude/parks/gtb_m23h.py').read())
for _k in ('spencer','mtrose'):
    _f='/mnt/files/gtb/n24/ph_%s_final.json'%_k
    if os.path.exists(_f):
        _g=json.load(open(_f)); _J['sph'][_k]=_g['sph']; _J['pm'][_k]={i:{kk:vv for kk,vv in v.items() if kk!='url'} for i,v in _g['pm'].items()}
        for _gg in _J['sph'][_k].values():
            for _v in _gg.values():
                for _x in _v: _x.pop('url',None)
SPK.update({'spencer':{'Spencer Butte summit':['0','1','2']}})
