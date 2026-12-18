"""In-place retrofit keeping several trails: new = keep(old_html, ['A','C']). Generalizes gtb_drop.drop.
Needs getc/setc/noscript from gtb_transplant.py. Afterwards fix intro text, numbers note and landing SHEETS entry, then render."""
import re, json
js = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
def keep(h, K):
    T = json.loads(getc(h, 'TRAILS')); S = json.loads(getc(h, 'STOPS')); O = json.loads(getc(h, 'ORDER'))
    L = {k: chr(65 + i) for i, k in enumerate(K)}
    sid = {s['id']: s for s in S}
    # which kept trails pass each stop
    on = {}
    for k in K:
        for o in O[k]: on.setdefault(o, []).append(L[k])
    mp = {}; nshared = 0; per = {L[k]: 0 for k in K}
    for k in K:
        for o in O[k]:
            if o in mp: continue
            if len(on[o]) >= 2: nshared += 1; mp[o] = str(nshared)
            else: per[L[k]] += 1; mp[o] = L[k] + str(per[L[k]])
    NT = []
    for k in K:
        t = next(x for x in T if x['id'] == k); t['id'] = L[k]; t['color'] = '--t' + L[k]; NT.append(t)
    NS = []
    for s in S:
        if s['id'] in mp:
            x = dict(s); x['id'] = mp[s['id']]; x['trails'] = sorted(on[s['id']]); NS.append(x)
    NO = {L[k]: [mp[o] for o in O[k]] for k in K}
    F = json.loads(getc(h, 'FLORA')); V = json.loads(getc(h, 'VIEWAZ')); Ph = json.loads(getc(h, 'PHOTOS'))
    Ph['stop'] = {mp[k]: v for k, v in Ph['stop'].items() if k in mp}
    NV = {'all': V.get('all', V[K[0]])}; NV.update({L[k]: V[k] for k in K})
    if len(K) == 1: NV['all'] = V[K[0]]
    for k, v in dict(TRAILS=NT, STOPS=NS, ORDER=NO, FLORA={L[k]: F[k] for k in K}, VIEWAZ=NV, PHOTOS=Ph).items(): h = setc(h, k, js(v))
    # source links per trail
    m = re.search(r'\$\{\(\{A:`.*?`\}\)\[T\.id\]\|\|""\}', h, re.S); blk = m.group(0)
    parts = {}
    for k in K: parts[L[k]] = re.search(r'[{,]' + k + r':`(.*?)`', blk, re.S).group(1)
    h = h[:m.start()] + '${({' + ','.join(f'{a}:`{b}`' for a, b in parts.items()) + '})[T.id]||""}' + h[m.end():]
    m = re.search(r'const g=(\{[^}]*\})\[T\.id\];if\(g\)T\.gain=g;', h)
    if m:
        g = {}
        for k in K:
            v = re.search(r'\b' + k + r':(\d+)', m.group(1))
            if v: g[L[k]] = v.group(1)
        h = h[:m.start(1)] + '{' + ','.join(f'{a}:{b}' for a, b in g.items()) + '}' + h[m.end(1):]
    h = re.sub(r'FLORA\["([A-Z])"\]', lambda m: 'FLORA["' + L.get(m.group(1), 'Z') + '"]', h)
    keys = ','.join(f'"{i+1}":"{chr(65+i)}"' for i in range(len(K)))
    h = re.sub(r'\{"0":"all",[^E}]*Escape:"esc"\}', '{"0":"all",' + keys + ',Escape:"esc"}', h)
    h = re.sub(r'T\.id==="[A-Z]"\?4:3', '3', h)
    def zr(m):
        d = json.loads(m.group(1)); return json.dumps({L[k]: d[k] for k in K if k in d}) + '[v]'
    h = re.sub(r'(\{"A": [\d.]+(?:, "[A-Z]": [\d.]+)*\})\[v\]', zr, h)
    h = re.sub(r'\.switch\{display:grid;grid-template-columns:[^;]*;', '.switch{display:grid;grid-template-columns:1.25fr' + ' 1fr' * len(K) + ';', h, count=1)
    return noscript(h), mp, L

def checks(h):
    assert h.count('/* gt-roam v1') == 1 and h.count('/* gt-ground v1') == 1 and h.count('gt-widgets.js') == 1 and 'dim.visible=!on' not in h and re.search(r'<nav class="sitemenu', h)
