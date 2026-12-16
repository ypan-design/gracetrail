"""In-place retrofit: keep one trail of a live Grace's Trail page. new = drop(old_html, 'B'). Needs getc/setc/noscript from GracesTrail_AllTrails zip tools/gtb_transplant.py.
Afterwards edit the overview text and 'How the numbers work', fix the T.gain map ({A:..,B:..}[T.id]) and the landing SHEETS entry, then render."""
import re,json
def drop(h,keep):
    T=json.loads(getc(h,'TRAILS')); S_=json.loads(getc(h,'STOPS')); O=json.loads(getc(h,'ORDER'))[keep]; mp={o:f'A{i+1}' for i,o in enumerate(O)}
    tk=next(x for x in T if x['id']==keep); tk['id']='A'; tk['color']='--tA'
    sid={x['id']:x for x in S_}; N=[]
    for o in O: x=dict(sid[o]); x['id']=mp[o]; x['trails']=['A']; N.append(x)
    js=lambda o: json.dumps(o,ensure_ascii=False,separators=(',',':'))
    F=json.loads(getc(h,'FLORA')); V=json.loads(getc(h,'VIEWAZ')); Ph=json.loads(getc(h,'PHOTOS')); Ph['stop']={mp[k]:v for k,v in Ph['stop'].items() if k in mp}
    for k,v in dict(TRAILS=[tk],STOPS=N,ORDER={'A':[mp[o] for o in O]},FLORA={'A':F[keep]},VIEWAZ={'all':V[keep],'A':V[keep]},PHOTOS=Ph).items(): h=setc(h,k,js(v))
    m=re.search(r'\$\{\(\{A:`.*?`\}\)\[T\.id\]\|\|""\}',h,re.S); l=re.search(r'[{,]'+keep+r':`(.*?)`',m.group(0),re.S).group(1); h=h[:m.start()]+'${({A:`'+l+'`})[T.id]||""}'+h[m.end():]
    m=re.search(r'const g=(\{[^}]*\})\[T\.id\];if\(g\)T\.gain=g;',h)
    if m: v=re.search(r'\b'+keep+r':(\d+)',m.group(1)); h=h[:m.start(1)]+('{A:%s}'%v.group(1) if v else '{}')+h[m.end(1):]
    h=re.sub(r'\{"0":"all",[^E}]*Escape:"esc"\}','{"0":"all","1":"A",Escape:"esc"}',h).replace('T.id==="C"?4:3','3')
    h=h.replace('.switch{display:grid;grid-template-columns:1.25fr 1fr 1fr 1fr;','.switch{display:grid;grid-template-columns:1.25fr 1fr;',1)
    return noscript(h)
