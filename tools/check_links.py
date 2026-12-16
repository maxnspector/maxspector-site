import re,os,sys,html
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
R=sys.argv[1]; pages=["index.html","about.html","alex.html","alex-ai.html","fandom-brand.html","client-brands.html","404.html"]
redir={}
for l in open(os.path.join(R,"_redirects")):
    p=l.split()
    if len(p)>=2 and not l.startswith("#"): redir[p[0]]=p[1]
class P(HTMLParser):
    def __init__(s): super().__init__(); s.links=[]; s.ids=set(); s.src=[]
    def handle_starttag(s,t,a):
        a=dict(a)
        if a.get("id"): s.ids.add(a["id"])
        if t=="a" and "href" in a: s.links.append(a["href"])
        for k in ("src","poster","data-src"):
            if a.get(k): s.src.append(a[k])
        for k in ("srcset","data-srcset"):
            if a.get(k): s.src+= [x.strip().split()[0] for x in a[k].split(",") if x.strip()]
        if t=="link" and a.get("href"): s.src.append(a["href"])
parsed={}
for p in pages: q=P(); q.feed(open(os.path.join(R,p)).read()); parsed[p]=q
def resolve(path):
    path=unquote(path)
    if path in redir: return ("redirect",redir[path])
    for c in (path, path.rstrip("/")+".html", path.rstrip("/")+"/index.html"):
        f=os.path.join(R,c.lstrip("/"))
        if c!="/" and os.path.isfile(f): return ("file",c)
    if path in ("","/"): return ("file","/index.html")
    return None
bad=[];ext=set();n=0
for p,q in parsed.items():
    for h in q.links:
        n+=1; u=urlsplit(h)
        if u.scheme in("http","https"):
            if u.netloc.endswith("maxspector.com"): h=u.path+("#"+u.fragment if u.fragment else "")
            else: ext.add(h); continue
        if u.scheme in("mailto","tel") or h.startswith("/cdn-cgi/"): ext.add(h); continue
        u=urlsplit(h)
        target=p if u.path=="" else None
        if u.path:
            r=resolve(u.path)
            if not r: bad.append((p,h,"no such page")); continue
            if r[0]=="redirect": dest=r[1]; tp=urlsplit(dest).path; frag=urlsplit(dest).fragment or u.fragment; r2=resolve(tp); target=r2[1].lstrip("/") if r2 else None; u=urlsplit("#"+frag) if frag else u
            else: target=r[1].lstrip("/")
        if u.fragment and target in parsed and u.fragment not in parsed[target].ids and u.fragment not in("top",):
            bad.append((p,h,"anchor #%s missing on %s"%(u.fragment,target)))
        if h in("#",""): bad.append((p,h,"placeholder"))
    for s in q.src:
        u=urlsplit(html.unescape(s))
        if u.scheme or s.startswith("data:"): 
            if u.scheme in("http","https") and not u.netloc.endswith("maxspector.com"): ext.add(s)
            continue
        f=os.path.join(R,unquote(u.path).lstrip("/")) if u.path.startswith("/") else os.path.join(R,unquote(u.path))
        if not os.path.isfile(f): bad.append((p,s,"missing file"))
print("links checked:",n)
for b in bad: print("BAD",b)
print("EXTERNAL:"); [print(" ",e) for e in sorted(ext)]
# redirects targets
for k,v in redir.items():
    t=urlsplit(v); r=resolve(t.path)
    if not r: print("BAD redirect",k,v)
    elif t.fragment:
        tg=r[1].lstrip("/")
        if tg in parsed and t.fragment not in parsed[tg].ids: print("BAD redirect anchor",k,v)
print("redirects checked:",len(redir))
