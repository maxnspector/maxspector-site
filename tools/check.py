#!/usr/bin/env python3
"""Pre-push check for maxspector.com (Max + Claude, 2026-12-15).

Runs the SAME full check before every push, whatever changed. Deciding that a change
was "small" and checking only that part is how the 12-13 v12 bug shipped (a cache-tag
change silently dropped rail.js from every case study).

Run in Claude's cloud workspace (Max's Mac shell has no Chrome):
  1. On the Mac, in the repo:   bash tools/pack-check.sh        (writes _scratch/check/*.tar)
  2. Stage _scratch/check/* into the cloud, then:
     python3 tools/check.py <folder with after.tar, before-changed.tar, added.txt>  [--out DIR]

Parts, each reported as PASS / FAIL / STOP (STOP = a change that must be explained):
  A. Changed files     every file that differs from the last commit, with line counts
  B. Rebuild           rebuilding from content/*.yml gives back exactly the pages being pushed
  C. Page rules        same scripts/styles per page as before; rail pages load rail.js;
                       every /css and /js link carries its current ?v= tag; every file a
                       page, stylesheet or script points to exists
  D. Browser           every page at 1440 and 390, before AND after: page errors, files that
                       fail to load, sideways scroll; pinned page name, menu, carousel,
                       carousel pill, hover montage; 404 status; every _redirects line
  E. Screenshots       every page at 1440 and 390, before vs after, motion off, compared
                       screen by screen; lists every screen that looks different
  F. Links             every link on every page goes to a page that exists (or a _redirects
                       line), every #section it names exists on that page, no placeholder
                       href="#", and every _redirects target (and its #section) exists
                       (folded in from tools/check_links.py, 2026-12-18)
"""
import sys, os, re, json, shutil, hashlib, tarfile, subprocess, time, difflib, pathlib, socket, argparse

PAGES = ['/', '/about', '/alex', '/alex-ai', '/fandom-brand', '/client-brands']
SIZES = {'1440': (1440, 900), '390': (390, 844)}
RAIL_PAGES = ['/alex', '/alex-ai', '/fandom-brand', '/client-brands']
BUILD_SLUGS = ['alex-ai', 'fandom-brand', 'client-brands']   # build.py alex-ai also writes alex.html
HERE = pathlib.Path(__file__).resolve().parent

ap = argparse.ArgumentParser()
ap.add_argument('pack'); ap.add_argument('--out', default=None)
ap.add_argument('--wrangler', default=None, help='path to the wrangler binary')
args = ap.parse_args()
PACK = pathlib.Path(args.pack).resolve()
WORK = pathlib.Path(args.out or PACK / 'run').resolve()
if WORK.exists(): shutil.rmtree(WORK)
WORK.mkdir(parents=True)
SHOTS = WORK / 'shots'; SHOTS.mkdir()
AFTER, BEFORE, REBUILD = WORK / 'after', WORK / 'before', WORK / 'rebuild'

results = []          # (part, status, line)
def rec(part, status, line): results.append((part, status, line)); print(f'[{part}] {status}: {line}', flush=True)

# ---------- unpack ----------
AFTER.mkdir()
with tarfile.open(PACK / 'after.tar') as t: t.extractall(AFTER, filter='data')
shutil.copytree(AFTER, BEFORE, symlinks=True)
added = [l for l in (PACK / 'added.txt').read_text().splitlines() if l.strip()] if (PACK / 'added.txt').exists() else []
for a in added:
    p = BEFORE / a
    if p.is_file() or p.is_symlink(): p.unlink()
with tarfile.open(PACK / 'before-changed.tar') as t: t.extractall(BEFORE, filter='data')
REF = (PACK / 'ref.txt').read_text().strip() if (PACK / 'ref.txt').exists() else 'HEAD'

def files(root):
    return {str(p.relative_to(root)): p for p in root.rglob('*') if p.is_file()}
def md5(p): return hashlib.md5(p.read_bytes()).hexdigest()
def is_text(p): return p.suffix.lower() in {'.html', '.css', '.js', '.yml', '.yaml', '.md', '.py', '.txt', '.sh', '.svg', '.json', ''} or p.name in {'_headers', '_redirects'}

# ---------- A. changed files ----------
fa, fb = files(AFTER), files(BEFORE)
changed = sorted(k for k in fa.keys() & fb.keys() if md5(fa[k]) != md5(fb[k]))
new = sorted(fa.keys() - fb.keys()); gone = sorted(fb.keys() - fa.keys())
difftxt = []
for k in changed:
    if is_text(fa[k]):
        a = fb[k].read_text(errors='replace').splitlines(); b = fa[k].read_text(errors='replace').splitlines()
        d = list(difflib.unified_diff(a, b, f'before/{k}', f'after/{k}', lineterm='', n=1))
        plus = sum(1 for l in d if l.startswith('+') and not l.startswith('+++'))
        minus = sum(1 for l in d if l.startswith('-') and not l.startswith('---'))
        rec('A', 'STOP', f'changed {k}  (+{plus} -{minus} lines)'); difftxt += d
    else:
        rec('A', 'STOP', f'changed {k}  (binary, {fb[k].stat().st_size} -> {fa[k].stat().st_size} bytes)')
for k in new: rec('A', 'STOP', f'new {k}  ({fa[k].stat().st_size} bytes)')
for k in gone: rec('A', 'STOP', f'deleted {k}')
if not (changed or new or gone): rec('A', 'PASS', f'no changes since {REF}')
(WORK / 'diff.txt').write_text('\n'.join(difftxt) + '\n')

# ---------- B. rebuild ----------
shutil.copytree(AFTER, REBUILD, symlinks=True)
r = subprocess.run([sys.executable, 'build.py', *BUILD_SLUGS], cwd=REBUILD, capture_output=True, text=True)
if r.returncode:
    rec('B', 'FAIL', 'build.py stopped with an error:\n' + (r.stderr or r.stdout)[-1500:])
else:
    drift = [k for k in files(AFTER) if k.endswith('.html') and '/' not in k.replace('templates/', '')
             and md5(AFTER / k) != md5(REBUILD / k)]
    for k in drift:
        d = list(difflib.unified_diff((AFTER / k).read_text().splitlines(), (REBUILD / k).read_text().splitlines(),
                                      f'pushed/{k}', f'rebuilt/{k}', lineterm='', n=0))
        rec('B', 'FAIL', f'{k}: a rebuild would change {sum(1 for l in d if l[:1] in "+-") - 2} lines (hand edit the build would undo, or build out of date)')
        (WORK / f'rebuild-{k}.diff').write_text('\n'.join(d))
    if not drift: rec('B', 'PASS', 'rebuild matches every page being pushed')

# ---------- C. page rules ----------
ATTR = re.compile(r'''(?:src|href|poster|data-[a-z-]+)\s*=\s*"([^"]*)"''')
SRCSET = re.compile(r'''srcset\s*=\s*"([^"]*)"''')
URL = re.compile(r'''url\(\s*['"]?([^'")]+)['"]?\s*\)''')
JSPATH = re.compile(r'''['"`](/(?:assets|fonts|css|js)/[^'"`?#\s]+)''')
SCRIPT = re.compile(r'<script[^>]+src="(/js/[^"?]+)(?:\?v=([0-9a-f]*))?"')
STYLE = re.compile(r'<link[^>]+href="(/css/[^"?]+)(?:\?v=([0-9a-f]*))?"')

def redirect_sources(root):
    f = root / '_redirects'
    return [l.split()[0] for l in f.read_text().splitlines() if l.strip() and not l.startswith('#')] if f.exists() else []

def resolves(root, path, redirs):
    path = path.split('#')[0].split('?')[0]
    if not path or path == '/': return (root / 'index.html').exists()
    if any(s == path or (s.endswith('*') and path.startswith(s[:-1])) for s in redirs): return True
    p = root / path.lstrip('/')
    if p.is_file(): return True
    if (root / (path.strip('/') + '.html')).is_file(): return True
    return (p / 'index.html').is_file()

def refs(text, kind):
    out = set()
    if kind == 'html':
        for v in ATTR.findall(text):
            for part in v.split(','):
                part = part.strip()
                if part.startswith('/') and not part.startswith('//'): out.add(part)
        for v in SRCSET.findall(text):
            for part in v.split(','):
                u = part.strip().split(' ')[0]
                if u.startswith('/') and not u.startswith('//'): out.add(u)
    if kind in ('html', 'css'):
        out |= {u for u in URL.findall(text) if u.startswith('/') and not u.startswith('//')}
    if kind == 'js':
        out |= set(JSPATH.findall(text))
    return out

def page_rules(root):
    res = {}
    for f in sorted(root.glob('*.html')):
        t = f.read_text()
        res[f.name] = {'scripts': sorted(s for s, _ in SCRIPT.findall(t)), 'styles': sorted(s for s, _ in STYLE.findall(t)),
                       'tags': SCRIPT.findall(t) + STYLE.findall(t), 'rail': bool(re.search(r'<body[^>]*class="[^"]*\bcs-rail\b', t)),
                       'text': t}
    return res

ra, rb = page_rules(AFTER), page_rules(BEFORE)
redirs = redirect_sources(AFTER)
c_fail = 0
for name, p in ra.items():
    q = rb.get(name)
    if q and (p['scripts'] != q['scripts'] or p['styles'] != q['styles']):
        lost = sorted(set(q['scripts'] + q['styles']) - set(p['scripts'] + p['styles']))
        gained = sorted(set(p['scripts'] + p['styles']) - set(q['scripts'] + q['styles']))
        rec('C', 'STOP', f'{name} loads different scripts/styles than before: lost {lost or "none"}, gained {gained or "none"}'); c_fail += 1
    if p['rail'] and '/js/rail.js' not in p['scripts']:
        rec('C', 'FAIL', f'{name} is a rail page but does not load /js/rail.js'); c_fail += 1
    for path, v in p['tags']:
        f = AFTER / path.lstrip('/')
        want = md5(f)[:8] if f.exists() else None
        if want and v != want:
            rec('C', 'FAIL', f'{name}: {path} tag is ?v={v or "(none)"}, file is {want} (run python3 build.py --stamp)'); c_fail += 1
    for u in sorted(refs(p['text'], 'html')):
        if not resolves(AFTER, u, redirs):
            rec('C', 'FAIL', f'{name} points to {u}, which does not exist'); c_fail += 1
for f in sorted(list(AFTER.glob('css/*.css')) + list(AFTER.glob('js/*.js'))):
    for u in sorted(refs(f.read_text(), 'css' if f.suffix == '.css' else 'js')):
        if not resolves(AFTER, u, redirs):
            rec('C', 'FAIL', f'{f.relative_to(AFTER)} points to {u}, which does not exist'); c_fail += 1
if not c_fail: rec('C', 'PASS', f'{len(ra)} pages: same scripts/styles as before, rail pages load rail.js, all tags current, every referenced file exists')

# ---------- D + E. browser ----------
WRANGLER = str(pathlib.Path(args.wrangler).resolve()) if args.wrangler else (shutil.which('wrangler') or str(HERE / 'node_modules/.bin/wrangler'))
def free_port():
    s = socket.socket(); s.bind(('127.0.0.1', 0)); p = s.getsockname()[1]; s.close(); return p
def serve(root):
    port = free_port()
    log = open(WORK / f'wrangler-{root.name}.log', 'w')
    proc = subprocess.Popen([WRANGLER, 'pages', 'dev', str(root), '--port', str(port), '--ip', '127.0.0.1'],
                            cwd=WORK, stdout=log, stderr=subprocess.STDOUT, env={**os.environ, 'NO_PROXY': '*', 'no_proxy': '*'})
    import urllib.request
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    for _ in range(120):
        try: opener.open(f'http://127.0.0.1:{port}/', timeout=2); return proc, f'http://127.0.0.1:{port}'
        except Exception: time.sleep(0.5)
    raise SystemExit(f'wrangler did not start for {root}; see {log.name}')

def http_probe(base):
    import http.client, urllib.parse
    host, port = base.replace('http://', '').split(':')
    out = {}
    paths = ['/does-not-exist', '/nope/deep/x.html'] + [s for s in redirect_sources(AFTER) if '*' not in s and ':' not in s]
    for pth in paths:
        c = http.client.HTTPConnection(host, int(port), timeout=10); c.request('GET', pth); r = c.getresponse()
        out[pth] = (r.status, r.getheader('Location', '').replace(base, '')); c.close()
    return out

FREEZE = '*,*::before,*::after{animation:none!important;transition:none!important;caret-color:transparent!important}'
# Waits (max 3 s) until every image on screen has loaded and decoded, so a screenshot or a
# load check never races the page.
SETTLE = 'Promise.race([Promise.all([...document.images].filter(i=>{const r=i.getBoundingClientRect();return r.bottom>0&&r.top<innerHeight}).map(i=>i.decode().catch(()=>0))),new Promise(r=>setTimeout(r,3000))])'

# Videos hold still for screenshots: no player controls (their buffering bar varies run to
# run), first frame only, and the wait lasts until that frame is actually showing.
STILL = """Promise.race([Promise.all([...document.querySelectorAll('video')].map(v=>{v.removeAttribute('controls');v.removeAttribute('autoplay');v.pause();
  return new Promise(r=>{const done=()=>r();if(v.readyState>=2&&v.currentTime===0)return done();v.addEventListener('seeked',done,{once:true});
  v.addEventListener('loadeddata',()=>{v.currentTime=0;},{once:true});if(v.readyState>=1)v.currentTime=0;else v.load();setTimeout(done,3000);});})),
  new Promise(r=>setTimeout(r,4000))])"""

def browse(base, tag):
    from playwright.sync_api import sync_playwright
    data, outside = {}, set()
    def local_only(route):
        outside.add(route.request.url.split('/')[2]); route.abort()
    with sync_playwright() as pw:
        br = pw.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--no-proxy-server'])
        for size, (w, h) in SIZES.items():
            for path in PAGES:
                key = f'{path} @{size}'
                ctx = br.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1)
                ctx.route(lambda u: not u.startswith(base), local_only)
                pg = ctx.new_page(); errs, bad = [], []
                pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
                pg.on('console', lambda m: errs.append('console: ' + m.text[:200]) if m.type == 'error' and 'ERR_FAILED' not in m.text else None)
                pg.on('response', lambda r: bad.append(f'{r.status} {r.url.replace(base, "")}') if r.status >= 400 and r.url.startswith(base) else None)
                pg.on('requestfailed', lambda r: bad.append(f'failed {r.url.replace(base, "")}') if r.url.startswith(base) else None)
                pg.goto(base + path, wait_until='load'); pg.wait_for_timeout(400)
                H = pg.evaluate('document.documentElement.scrollHeight')
                for y in range(0, H, h):   # scroll through so every image loads (load errors) and reveals run
                    pg.evaluate(f'scrollTo(0,{y})'); pg.evaluate(SETTLE)
                pg.evaluate('scrollTo(0,0)'); pg.wait_for_timeout(300)
                probe = {'sideways': pg.evaluate('document.documentElement.scrollWidth > document.documentElement.clientWidth + 1')}
                if size == '1440' and path in RAIL_PAGES:      # page name pinned through the sections
                    pinned = []
                    tops = pg.evaluate('[...document.querySelectorAll(".cs-media .wrap.rail")].map(e=>e.getBoundingClientRect().top+scrollY)')
                    for t in tops:
                        pg.evaluate(f'scrollTo(0,{int(t) + 400})'); pg.wait_for_timeout(250)
                        pinned.append(pg.evaluate('(()=>{const f=document.querySelector(".rail-page-fixed.on");if(!f)return false;const r=f.getBoundingClientRect();return r.top>=0&&r.bottom<innerHeight&&getComputedStyle(f).opacity>0.5})()'))
                    probe['page name pinned in every section'] = bool(pinned) and all(pinned)
                    pg.evaluate('scrollTo(0,0)'); pg.wait_for_timeout(300)
                if size == '1440' and pg.query_selector('#menuBtn'):
                    pg.click('#menuBtn'); pg.wait_for_timeout(900)
                    probe['menu opens'] = pg.evaluate('document.getElementById("overlay").classList.contains("open")')
                    pg.click('#menuBtn'); pg.wait_for_timeout(900)
                    probe['menu closes'] = not pg.evaluate('document.getElementById("overlay").classList.contains("open")')
                if size == '1440' and path == '/':
                    pg.evaluate('document.getElementById("slider").scrollIntoView({block:"center"})'); pg.wait_for_timeout(5200)
                    probe['carousel advances'] = pg.evaluate('[...document.querySelectorAll("#slides .slide")].findIndex(s=>s.classList.contains("active"))') > 0
                    b = pg.eval_on_selector('#slides', 'e=>{const r=e.getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}')
                    pg.mouse.move(b[0], b[1]); pg.mouse.move(b[0] + 20, b[1] + 10); pg.wait_for_timeout(300)
                    probe['carousel Open pill'] = pg.evaluate('!!document.querySelector(".hc-slider.hc-on, .hc-on")')
                    # play/pause and the back/forward arrows (Max 12-15 / 12-16)
                    IDX = '[...document.querySelectorAll("#slides .slide")].findIndex(s=>s.classList.contains("active"))'
                    N = pg.evaluate('document.querySelectorAll("#slides .slide").length')
                    pg.mouse.move(5, 5); pg.click('#hcPlay'); pg.wait_for_timeout(300)
                    i0 = pg.evaluate(IDX)
                    probe['carousel pause button turns to play'] = pg.get_attribute('#hcPlay', 'aria-label') == 'Play slideshow'
                    pg.wait_for_timeout(4800)
                    probe['carousel stays on its slide while paused'] = pg.evaluate(IDX) == i0
                    pg.click('#next'); pg.wait_for_timeout(1100)
                    probe['carousel Next arrow'] = pg.evaluate(IDX) == (i0 + 1) % N and pg.evaluate('document.getElementById("hcTitle").textContent') == pg.evaluate('document.querySelector("#slides .slide.active").dataset.title')
                    i2 = pg.evaluate(IDX); pg.click('#prev'); pg.wait_for_timeout(1100)   # judged on its own, not on Next
                    probe['carousel Previous arrow'] = pg.evaluate(IDX) == (i2 - 1) % N
                    i1 = pg.evaluate(IDX); pg.click('#hcPlay'); pg.wait_for_timeout(5200)
                    probe['carousel play resumes'] = pg.get_attribute('#hcPlay', 'aria-label') == 'Pause slideshow' and pg.evaluate(IDX) != i1
                    for i in range(pg.evaluate('document.querySelectorAll(".hm").length')):
                        pg.evaluate(f'document.querySelectorAll(".hm")[{i}].scrollIntoView({{block:"center"}})'); pg.wait_for_timeout(300)
                        r = pg.evaluate(f'(()=>{{const r=document.querySelectorAll(".hm")[{i}].getBoundingClientRect();return [r.left+r.width/2,r.top+r.height/2]}})()')
                        pg.mouse.move(r[0], r[1]); pg.mouse.move(r[0] + 15, r[1] + 5); pg.wait_for_timeout(1600)
                        probe[f'hover montage row {i+1}'] = pg.evaluate(f'(()=>{{const m=document.querySelectorAll(".hm")[{i}];return m.classList.contains("hm-hover")&&!!m.querySelector(".on")}})()')
                        pg.mouse.move(5, 5); pg.wait_for_timeout(400)
                data[key] = {'errors': errs, 'bad': sorted(set(bad)), 'probe': probe}
                ctx.close()
                # screenshots: reduced motion + everything frozen, one screen at a time
                ctx = br.new_context(viewport={'width': w, 'height': h}, device_scale_factor=1, reduced_motion='reduce')
                ctx.route(lambda u: not u.startswith(base), local_only)
                pg = ctx.new_page(); pg.goto(base + path, wait_until='load'); pg.add_style_tag(content=FREEZE)
                H = pg.evaluate('document.documentElement.scrollHeight'); data[key]['height'] = H
                name = (path.strip('/') or 'home') + f'-{size}'
                for i, y in enumerate(range(0, H, h)):
                    pg.evaluate(f'scrollTo(0,{y})'); pg.evaluate(SETTLE); pg.evaluate(STILL); pg.wait_for_timeout(50)
                    pg.screenshot(path=str(SHOTS / f'{tag}-{name}-{i:03d}.png'))
                ctx.close()
        br.close()
    data['_outside'] = sorted(outside)
    return data

procs = []
try:
    pa, base_a = serve(AFTER); procs.append(pa)
    same_tree = not (changed or new or gone)
    if not same_tree: pb, base_b = serve(BEFORE); procs.append(pb)
    ha = http_probe(base_a); hb = ha if same_tree else http_probe(base_b)
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(2) as ex:            # before and after side by side
        fa_ = ex.submit(browse, base_a, 'after'); fb_ = None if same_tree else ex.submit(browse, base_b, 'before')
        da = fa_.result(); db = da if same_tree else fb_.result()
finally:
    for p in procs: p.terminate()
outside = da.pop('_outside', []); db.pop('_outside', None) if db is not da else None
if outside: rec('D', 'INFO', f'outside addresses blocked during the check (not reachable here): {", ".join(outside)}. Text renders in fallback fonts where Google Fonts would load.')

# D. report
d_bad = 0
for pth in ('/does-not-exist', '/nope/deep/x.html'):
    if ha[pth][0] != 404: rec('D', 'FAIL', f'{pth} returns {ha[pth][0]}, not 404'); d_bad += 1
for pth, v in ha.items():
    if hb.get(pth) != v: rec('D', 'STOP', f'{pth} now {v[0]} {v[1]} (was {hb.get(pth)})'); d_bad += 1
for key, a in da.items():
    b = db.get(key, {})
    for e in a['errors']:
        st = 'FAIL' if e not in b.get('errors', []) else 'OLD'
        rec('D', st, f'{key}: {e}'); d_bad += st == 'FAIL'
    for e in a['bad']:
        st = 'FAIL' if e not in b.get('bad', []) else 'OLD'
        rec('D', st, f'{key}: file did not load: {e}'); d_bad += st == 'FAIL'
    for name, ok in a['probe'].items():
        want = name != 'sideways'
        if ok != want:
            was = b.get('probe', {}).get(name)
            st = 'OLD' if was == ok else 'FAIL'
            rec('D', st, f'{key}: {"sideways scroll" if name == "sideways" else name + ": NO"}' + (' (same before)' if st == 'OLD' else ''))
            d_bad += st == 'FAIL'
n_probes = sum(len(a['probe']) for a in da.values())
if not d_bad: rec('D', 'PASS', f'{len(da)} page views, {n_probes} behavior checks, {len(ha)} addresses (404 + redirects): nothing new broken')

# E. screenshots
from PIL import Image, ImageChops
e_diff = 0
if same_tree:
    rec('E', 'PASS', 'no changes, nothing to compare')
else:
    for key in da:
        if da[key].get('height') != db[key].get('height'):
            rec('E', 'STOP', f'{key}: page height {db[key].get("height")} -> {da[key].get("height")}'); e_diff += 1
    groups = {}
    for f in sorted(SHOTS.glob('after-*.png')):
        g = SHOTS / f.name.replace('after-', 'before-', 1)
        if not g.exists(): continue
        a, b = Image.open(f).convert('RGB'), Image.open(g).convert('RGB')
        if a.size != b.size: continue
        diff = ImageChops.difference(a, b).convert('L').point(lambda v: 255 if v > 24 else 0)
        n = sum(1 for v in diff.getdata() if v)
        if n > 40:
            sheet = Image.new('RGB', (a.width * 3 + 20, a.height), 'white')
            sheet.paste(b, (0, 0)); sheet.paste(a, (a.width + 10, 0)); sheet.paste(Image.merge('RGB', (diff, diff.point(lambda v: 0), diff.point(lambda v: 0))), (2 * a.width + 20, 0))
            stem = f.stem.replace('after-', ''); page, num = stem.rsplit('-', 1)
            sheet.save(WORK / f'diff-{stem}.jpg', quality=80)
            groups.setdefault(page, []).append(int(num))
    for page, nums in groups.items():           # one line per page and width
        e_diff += 1
        rec('E', 'STOP', f'{page}: {len(nums)} screen(s) look different (screens {", ".join(map(str, nums))}; sheets diff-{page}-NNN.jpg = before | after | changed)')
    if not e_diff: rec('E', 'PASS', f'{len(list(SHOTS.glob("after-*.png")))} screens at 1440 and 390 look the same as before')

# ---------- F. links (folded in from tools/check_links.py) ----------
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
class _Links(HTMLParser):
    def __init__(s): super().__init__(); s.links = []; s.ids = set()
    def handle_starttag(s, tag, a):
        a = dict(a)
        if a.get('id'): s.ids.add(a['id'])
        if tag == 'a' and 'href' in a: s.links.append(a['href'])
def link_problems(root):
    redir = {}
    rf = root / '_redirects'
    if rf.exists():
        for l in rf.read_text().splitlines():
            q = l.split()
            if len(q) >= 2 and not l.startswith('#'): redir[q[0]] = q[1]
    parsed = {}
    for f in sorted(root.glob('*.html')):
        if '/' + f.name in redir: continue          # redirected away (e.g. case-study.html), never shown
        q = _Links(); q.feed(f.read_text()); parsed[f.name] = q
    def resolve(path):
        path = unquote(path)
        if path in redir: return ('redirect', redir[path])
        if any(s.endswith('*') and path.startswith(s[:-1]) for s in redir): return ('redirect', None)
        if path in ('', '/'): return ('file', '/index.html')
        for c in (path, path.rstrip('/') + '.html', path.rstrip('/') + '/index.html'):
            if (root / c.lstrip('/')).is_file(): return ('file', c)
        return None
    bad, n = set(), 0
    for name, q in parsed.items():
        for h in q.links:
            n += 1; u = urlsplit(h)
            if u.scheme in ('http', 'https'):
                if not u.netloc.endswith('maxspector.com'): continue
                u = urlsplit(u.path + ('#' + u.fragment if u.fragment else ''))
            elif u.scheme or h.startswith('/cdn-cgi/'): continue
            if h in ('#', ''): bad.add(f'{name}: placeholder link href="{h}"'); continue
            target, frag = name, u.fragment
            if u.path:
                r = resolve(u.path)
                if not r: bad.add(f'{name}: link {h} goes to a page that does not exist'); continue
                if r[0] == 'redirect':
                    if r[1] is None: continue
                    d = urlsplit(r[1]); frag = d.fragment or frag; r2 = resolve(d.path)
                    target = r2[1].lstrip('/') if r2 and r2[0] == 'file' else None
                else: target = r[1].lstrip('/')
            if frag and frag != 'top' and target in parsed and frag not in parsed[target].ids:
                bad.add(f'{name}: link {h} names #{frag}, which is not on {target}')
    for k, v in redir.items():
        d = urlsplit(v)
        if d.scheme: continue
        r = resolve(d.path)
        if not r: bad.add(f'_redirects: {k} -> {v} goes to a page that does not exist')
        elif d.fragment and r[0] == 'file' and r[1].lstrip('/') in parsed and d.fragment not in parsed[r[1].lstrip('/')].ids:
            bad.add(f'_redirects: {k} -> {v} names a #section that is not on the page')
    return bad, n, len(redir)
la, n_links, n_redir = link_problems(AFTER)
lb, _, _ = link_problems(BEFORE)
for b in sorted(la):
    rec('F', 'OLD' if b in lb else 'FAIL', b + (' (same before)' if b in lb else ''))
if not (la - lb): rec('F', 'PASS', f'{n_links} links on the pages visitors can reach and {n_redir} _redirects lines: every page and #section exists, no placeholders')

# ---------- summary ----------
fails = [r for r in results if r[1] == 'FAIL']; stops = [r for r in results if r[1] == 'STOP']
lines = [f'# Pre-push check vs {REF}', '',
         f'**Verdict: {"FAIL, do not push" if fails else ("STOP: explain every item below before pushing" if stops else "PASS")}**', '']
for part, title in zip('ABCDEF', ['Changed files', 'Rebuild', 'Page rules', 'Browser', 'Screenshots', 'Links']):
    lines.append(f'## {part}. {title}')
    lines += [f'- {s}: {l}' for p, s, l in results if p == part] or ['- (nothing)']
    lines.append('')
lines += ['## Not checked by this script',
          '- Safari (WebKit download is blocked here), real phones, how motion feels and its timing',
          '- The live site after the push (Cloudflare cache, share cards in LinkedIn Post Inspector)',
          '- Whether a change is what Max asked for: read diff.txt and the diff-*.jpg sheets', '']
(WORK / 'report.md').write_text('\n'.join(lines))
print('\n'.join(lines))
sys.exit(1 if fails else 0)
