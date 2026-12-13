"""Grace's Trail Instagram carousel renderer (8 slides, 1080x1350).
Usage in the Composio workbench:
    import gt_social; gt_social.render(spec, out_dir)   # writes 01.png .. 08.png
spec: see SPEC_EXAMPLE at the bottom. Image fields are local file paths.
Style matches gracestrail.com: mint paper, topo contour lines, liquid-glass cards,
trail colour badges, Archivo / Hanken Grotesk / IBM Plex Mono.
"""
import math, os, random, html, json

INK = '#1D2B26'; MUTED = '#4F5F58'; PAPER = '#EEF4F1'
# slide tints (ground, contour line colour)
TINTS = [('#DDEFE5', '#A9D3BE'), ('#DCEAF6', '#A7C8E6'), ('#F4E7D2', '#E2C597'),
         ('#E7E0F4', '#BFAFE3'), ('#F8E1D9', '#EDB19F'), ('#F3EDCB', '#DCCB7C'),
         ('#DDEFE5', '#A9D3BE'), ('#DCEAF6', '#A7C8E6')]
ACCENTS = ['#E2553F', '#E39A21', '#6E4AA8', '#1F8A84', '#3C6FB4', '#C8457E', '#7C9A2E']
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900'
         '&family=Hanken+Grotesk:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap">')

def e(s):
    return html.escape(str(s), quote=True)

def img_src(p):
    if p.startswith(('http://', 'https://', 'data:', 'file:')):
        return p
    return 'file://' + os.path.abspath(p)

def contours(seed, line, w=1080, h=1350):
    """Topo-map contour rings, deterministic per slide."""
    rnd = random.Random(seed)
    paths = []
    for _ in range(2):
        cx, cy = rnd.uniform(0.15, 0.85) * w, rnd.uniform(0.15, 0.85) * h
        ph = [rnd.uniform(0, 6.28) for _ in range(4)]
        amp = [rnd.uniform(0.08, 0.2) for _ in range(4)]
        for k in range(1, 15):
            r0 = 48 * k + rnd.uniform(-4, 4)
            pts = []
            for i in range(73):
                t = i / 72 * 2 * math.pi
                rr = r0 * (1 + sum(amp[j] * math.sin((j + 2) * t + ph[j] + k * 0.12) for j in range(4)) * 0.6)
                pts.append(f'{cx + rr * math.cos(t):.1f},{cy + rr * math.sin(t) * 1.15:.1f}')
            sw = 2.6 if k % 5 == 0 else 1.4
            paths.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{line}" stroke-width="{sw}"/>')
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="position:absolute;inset:0" '
            f'aria-hidden="true">{"".join(paths)}</svg>')

CSS = """
*{box-sizing:border-box}
body{margin:0;width:1080px;height:1350px;overflow:hidden;font-family:'Hanken Grotesk',system-ui,sans-serif;color:%(ink)s}
.slide{position:relative;width:1080px;height:1350px;overflow:hidden}
.disp{font-family:Archivo,sans-serif;font-stretch:118%%;font-weight:430;letter-spacing:-.025em;line-height:1.0;margin:0}
.mono{font-family:'IBM Plex Mono',monospace;letter-spacing:.1em;text-transform:uppercase}
.glass{background:linear-gradient(150deg,rgba(255,255,255,.86),rgba(255,255,255,.58) 55%%,rgba(236,247,243,.66));
  border:2px solid rgba(255,255,255,.95);border-radius:40px;
  box-shadow:inset 0 2px 0 rgba(255,255,255,1),0 2px 4px rgba(29,43,38,.06),0 30px 60px -20px rgba(29,43,38,.30);
  -webkit-backdrop-filter:blur(26px) saturate(1.8);backdrop-filter:blur(26px) saturate(1.8)}
.brand{position:absolute;left:56px;top:52px;display:flex;align-items:center;gap:12px;padding:14px 24px 14px 20px;border-radius:999px;
  font-family:Archivo,sans-serif;font-stretch:118%%;font-weight:430;font-size:30px;letter-spacing:-.015em}
.dot{width:16px;height:16px;border-radius:50%%;background:#E39A21;box-shadow:0 0 0 5px rgba(227,154,33,.25)}
.badge{display:inline-flex;align-items:center;justify-content:center;border-radius:999px;color:#fff;font-family:'IBM Plex Mono',monospace;font-weight:500}
.foot{position:absolute;left:64px;right:64px;bottom:44px;display:flex;justify-content:space-between;align-items:center;
  font-family:'IBM Plex Mono',monospace;font-size:24px;letter-spacing:.06em}
.pager{display:flex;gap:8px}.pager i{display:block;width:12px;height:12px;border-radius:50%%;background:rgba(29,43,38,.18)}
.credit{font-family:'IBM Plex Mono',monospace;font-size:18px;letter-spacing:.02em;color:%(muted)s}
.photo{display:block;width:100%%;object-fit:cover;border-radius:30px;border:6px solid #fff;box-shadow:0 20px 40px -16px rgba(29,43,38,.35)}
"""

def page(body, n, tint, dark_foot=False, photo_bg=None, seed=0):
    ground, line = tint
    bg = (f'<img src="{img_src(photo_bg["img"])}" alt="" style="position:absolute;inset:0;width:100%;height:100%;'
          f'object-fit:cover;object-position:{photo_bg.get("pos", "center")}">') if photo_bg else contours(seed, line)
    fc = '#fff' if dark_foot else INK
    pager = ''.join(f'<i style="{"background:" + ("#fff" if dark_foot else INK) + ";width:34px;border-radius:6px" if i == n else ("background:rgba(255,255,255,.55)" if dark_foot else "")}"></i>' for i in range(1, 9))
    foot = (f'<div class="foot" style="color:{fc}"><span style="display:flex;align-items:center;gap:12px;'
            f'{"text-shadow:0 1px 6px rgba(0,0,0,.45)" if dark_foot else ""}">@gracestrail</span>'
            f'<span class="pager">{pager}</span></div>')
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8">{FONTS}<style>{CSS % {"ink": INK, "muted": MUTED}}</style></head>'
            f'<body><div class="slide" style="background:{ground}">{bg}'
            f'<div class="brand glass"><span class="dot"></span>Grace’s Trail</div>{body}{foot}</div></body></html>')

def trail_badge(t, size=64, fs=30):
    return f'<span class="badge" style="width:{size}px;height:{size}px;font-size:{fs}px;background:{t["color"]}">{e(t["letter"])}</span>'

def build(spec):
    t = spec['trail']; c = t['color']; S = []
    # 1 cover
    cv = spec['cover']
    S.append(page(f'''
<div class="glass" style="position:absolute;left:44px;right:44px;bottom:104px;padding:44px 50px 46px;display:flex;flex-direction:column;gap:20px">
  <div style="display:flex;align-items:center;gap:16px">{trail_badge(t, 52, 26)}
    <span class="mono" style="font-size:24px;color:{MUTED}">{e(spec["park"])} · Trail {e(t["letter"])}</span></div>
  <h1 class="disp" style="font-size:98px">{e(spec["hook"])}</h1>
  <p style="margin:0;font-size:34px;line-height:1.3;color:{MUTED}">{e(cv["sub"])}</p>
</div>
<div class="credit" style="position:absolute;right:56px;top:64px;color:#fff;background:rgba(29,43,38,.55);padding:8px 16px;border-radius:999px">Photo: {e(cv["credit"])}</div>''',
        1, TINTS[0], True, cv))
    # 2 the map
    s2 = spec['map']
    S.append(page(f'''
<div style="position:absolute;left:56px;right:56px;top:150px;bottom:110px;display:flex;flex-direction:column;gap:30px">
  <div style="display:flex;flex-direction:column;gap:18px;padding:0 8px">
    <span class="mono" style="font-size:24px;color:{ACCENTS[4]}">gracestrail.com/{e(spec["slug"])}</span>
    <h2 class="disp" style="font-size:84px">{e(s2["headline"])}</h2>
    <p style="margin:0;font-size:36px;line-height:1.32;color:{MUTED}">{e(s2["body"])}</p></div>
  <div class="glass" style="flex:1;min-height:0;padding:14px;border-radius:44px">
    <div style="width:100%;height:100%;overflow:hidden;border-radius:32px;background:#EEF4F1"><img src="{img_src(s2["img"])}" alt="" style="display:block;width:100%;height:100%;object-fit:cover;object-position:{s2.get("pos","50% 45%")};transform:scale({s2.get("zoom",1.22)});transform-origin:{s2.get("origin","50% 55%")}"></div></div>
</div>''', 2, TINTS[1], seed=2))
    # 3 the trail
    s3 = spec['trailshot']
    tint_chips = ['#FCE3DD', '#FBEACB', '#E5DDF5', '#D7ECEA']
    lab_cols = [ACCENTS[0], '#B26B00', ACCENTS[2], ACCENTS[3]]
    chips = ''.join(f'<div style="padding:20px 22px;border-radius:26px;background:{tint_chips[i]};display:flex;flex-direction:column;gap:6px">'
                    f'<span class="mono" style="font-size:19px;color:{lab_cols[i]}">{e(a)}</span>'
                    f'<span class="disp" style="font-size:46px">{e(b)}</span>'
                    f'<span style="font-size:23px;color:{MUTED}">{e(cc)}</span></div>' for i, (a, b, cc) in enumerate(t['stats'][:4]))
    S.append(page(f'''
<div style="position:absolute;left:56px;right:56px;top:150px;bottom:110px;display:flex;flex-direction:column;gap:26px">
  <div style="display:flex;align-items:center;gap:20px;padding:0 8px">{trail_badge(t, 76, 36)}
    <div style="display:flex;flex-direction:column;gap:6px"><span class="mono" style="font-size:22px;color:{c}">Trail {e(t["letter"])} · {e(t["difficulty"])}</span>
    <h2 class="disp" style="font-size:64px">{e(t["name"])}</h2></div></div>
  <div class="glass" style="height:500px;padding:14px;border-radius:44px;flex:none">
    <div style="width:100%;height:100%;overflow:hidden;border-radius:32px;background:#EEF4F1"><img src="{img_src(s3["img"])}" alt="" style="display:block;width:100%;height:100%;object-fit:cover;object-position:{s3.get("pos","50% 45%")};transform:scale({s3.get("zoom",1.0)});transform-origin:{s3.get("origin","50% 45%")}"></div></div>
  <div class="glass" style="padding:16px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px;border-radius:40px">{chips}</div>
</div>''', 3, TINTS[2], seed=3))
    # 4 on the ground
    s4 = spec['ground']
    ph = ''.join(f'<div style="display:flex;flex-direction:column;gap:12px;transform:rotate({r}deg)">'
                 f'<img class="photo" src="{img_src(p["img"])}" alt="" style="height:560px;object-position:{p.get("pos","center")}">'
                 f'<span class="credit" style="padding:0 6px">{e(p["credit"])}</span></div>'
                 for p, r in zip(s4['photos'][:2], (-1.6, 1.4)))
    S.append(page(f'''
<div style="position:absolute;left:56px;right:56px;top:150px;bottom:110px;display:flex;flex-direction:column;gap:30px">
  <div style="display:flex;flex-direction:column;gap:16px;padding:0 8px">
    <span class="mono" style="font-size:24px;color:{ACCENTS[2]}">What it really looks like</span>
    <h2 class="disp" style="font-size:76px">{e(s4["headline"])}</h2></div>
  <div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:26px;padding:10px 6px">{ph}</div>
  <p style="margin:0;padding:0 8px;font-size:33px;line-height:1.35;color:{MUTED}">{e(s4["body"])}</p>
</div>''', 4, TINTS[3], seed=4))
    # 5 the top
    s5 = spec['top']
    S.append(page(f'''
<div class="glass" style="position:absolute;left:44px;right:44px;top:148px;padding:40px 48px;display:flex;flex-direction:column;gap:16px">
  <span style="display:flex;align-items:center;gap:14px"><span class="badge" style="padding:6px 16px;font-size:22px;background:{c}">{e(s5["stop"])}</span>
  <span class="mono" style="font-size:22px;color:{MUTED}">{e(s5["eyebrow"])}</span></span>
  <h2 class="disp" style="font-size:80px">{e(s5["headline"])}</h2></div>
<div class="credit" style="position:absolute;right:56px;bottom:100px;color:#fff;background:rgba(29,43,38,.55);padding:8px 16px;border-radius:999px">Photo: {e(s5["credit"])}</div>''',
        5, TINTS[4], True, s5))
    # 6 neighbours
    s6 = spec['animals']
    rings = [ACCENTS[1], ACCENTS[3], ACCENTS[0], ACCENTS[4]]
    cards = ''.join(f'<div class="glass" style="padding:14px 14px 18px;border-radius:34px;display:flex;flex-direction:column;gap:10px">'
                    f'<img src="{img_src(a["img"])}" alt="" style="display:block;width:100%;height:290px;object-fit:cover;object-position:{a.get("pos","center")};border-radius:24px">'
                    f'<span style="display:flex;align-items:center;gap:10px;padding:0 6px"><i style="width:14px;height:14px;border-radius:50%;background:{rings[i]}"></i>'
                    f'<span class="disp" style="font-size:36px">{e(a["name"])}</span></span>'
                    f'<span class="credit" style="padding:0 6px">{e(a["credit"])}</span></div>' for i, a in enumerate(s6['list'][:4]))
    S.append(page(f'''
<div style="position:absolute;left:56px;right:56px;top:150px;bottom:110px;display:flex;flex-direction:column;gap:24px">
  <div style="display:flex;flex-direction:column;gap:14px;padding:0 8px">
    <span class="mono" style="font-size:24px;color:{ACCENTS[3]}">Seen inside {e(spec["park"])}</span>
    <h2 class="disp" style="font-size:72px">{e(s6["headline"])}</h2></div>
  <div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px">{cards}</div>
  <span class="credit" style="padding:0 8px">{e(s6["note"])}</span>
</div>''', 6, TINTS[5], seed=6))
    # 7 before you go
    items = ''.join(f'<div style="display:flex;gap:22px;align-items:flex-start;padding:24px 4px;{"border-top:2px solid rgba(29,43,38,.1);" if i else ""}">'
                    f'<span class="badge" style="flex:none;width:46px;height:46px;font-size:22px;background:{ACCENTS[i % len(ACCENTS)]}">{i + 1}</span>'
                    f'<div style="display:flex;flex-direction:column;gap:4px"><span class="mono" style="font-size:20px;color:{MUTED}">{e(a)}</span>'
                    f'<span style="font-size:35px;line-height:1.25">{e(b)}</span></div></div>' for i, (a, b) in enumerate(spec['checklist'][:5]))
    S.append(page(f'''
<div style="position:absolute;left:56px;right:56px;top:150px;bottom:110px;display:flex;flex-direction:column;gap:24px">
  <div style="display:flex;flex-direction:column;gap:14px;padding:0 8px">
    <span class="mono" style="font-size:24px;color:{ACCENTS[0]}">Save this for your hike</span>
    <h2 class="disp" style="font-size:88px">Before you go</h2></div>
  <div class="glass" style="padding:10px 36px">{items}</div>
</div>''', 7, TINTS[6], seed=7))
    # 8 explore
    s8 = spec['cta']
    S.append(page(f'''
<div style="position:absolute;left:56px;right:56px;top:150px;display:flex;flex-direction:column;gap:30px;align-items:flex-start">
  <h2 class="disp" style="font-size:92px;padding:0 8px">{e(s8["headline"])}</h2>
  <p style="margin:0;padding:0 8px;font-size:36px;line-height:1.32;color:{MUTED}">{e(s8["body"])}</p>
  <span style="display:inline-flex;align-items:center;gap:14px;padding:24px 36px;border-radius:999px;background:{c};color:#fff;font-family:'IBM Plex Mono',monospace;font-size:30px;letter-spacing:.03em;box-shadow:0 18px 36px -14px rgba(29,43,38,.45)">gracestrail.com · link in bio</span>
</div>
<img src="{img_src(s8["mascot"])}" alt="" style="position:absolute;right:-30px;bottom:86px;width:640px;height:480px;object-fit:contain">''',
        8, TINTS[7], seed=8))
    return S

def render(spec, out_dir, browser_args=None):
    """Write 01.html..08.html and 01.png..08.png (1080x1350) into out_dir."""
    from playwright.sync_api import sync_playwright
    os.makedirs(out_dir, exist_ok=True)
    pages = build(spec); outs = []
    with sync_playwright() as p:
        b = p.chromium.launch(args=browser_args or ['--disable-dev-shm-usage'])
        pg = b.new_page(viewport={'width': 1080, 'height': 1350}, device_scale_factor=1)
        for i, h in enumerate(pages, 1):
            fp = os.path.join(out_dir, f'{i:02d}.html'); open(fp, 'w').write(h)
            pg.goto('file://' + os.path.abspath(fp), wait_until='load', timeout=60000)
            pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(400)
            over = pg.evaluate("""() => [...document.querySelectorAll('h1,h2,p,.glass')].filter(n => {
                const r = n.getBoundingClientRect(); return r.bottom > 1290 && !n.closest('.foot') && r.top < 1290 && n.offsetHeight < 1200;
              }).map(n => n.tagName + ':' + (n.textContent || '').slice(0, 30))""")
            png = os.path.join(out_dir, f'{i:02d}.png'); pg.screenshot(path=png)
            jpg = png[:-4] + '.jpg'
            from PIL import Image; Image.open(png).convert('RGB').save(jpg, quality=90); outs.append((jpg, over))
        b.close()
    return outs


if __name__ == '__main__':
    import sys
    res = render(json.load(open(sys.argv[1])), sys.argv[2])
    print(json.dumps(res))
