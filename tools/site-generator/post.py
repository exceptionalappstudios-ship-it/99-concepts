# Convert generated root-relative links into GitHub Pages-friendly paths.
import re, os
os.chdir(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))  # repository root
pages = {"index.html": "", "services/index.html": "../", "about/index.html": "../", "contact/index.html": "../"}
MAP = {'/': './', '/services/': 'services/', '/about/': 'about/', '/contact/': 'contact/'}
for f, up in pages.items():
    s = open(f).read()
    s = s.replace('src="/assets/', f'src="{up}assets/').replace('href="/assets/', f'href="{up}assets/')
    def fix(m):
        path, _, frag = m.group(1).partition('#')
        frag = ('#' + frag) if frag else ''
        t = MAP.get(path)
        if t is None: return m.group(0)
        if up: t = '../' + ('' if t == './' else t)
        return f'href="{t}{frag}"'
    open(f, 'w').write(re.sub(r'href="(/[^"]*)"', fix, s))
# 404 can be served at any depth: absolute project paths
s = open("404.html").read()
# Where the site is served from: "/" on www.99concepts.in (default); PAGES_BASE=/99-concepts/ for the github.io copy.
BASE = os.environ.get("PAGES_BASE", "/")
s = re.sub(r'(href|src)="/(?!/)', lambda m: f'{m.group(1)}="{BASE}', s)
open("404.html", "w").write(s)
print("post ok")

# Cache-busting: append a short content hash to CSS/JS links, so browsers can cache them long-term
# but always fetch a changed file.
import hashlib, glob
ver = {}
for a in ["assets/css/style.css", "assets/js/main.js", "assets/js/boot.js"]:
    ver[a] = hashlib.sha256(open(a, "rb").read()).hexdigest()[:10]
for f in list(pages) + ["404.html"]:
    s = open(f).read()
    for a, h in ver.items():
        s = re.sub(r'((?:href|src)="[^"]*' + re.escape(a) + r')(?:\?v=[0-9a-f]+)?"', lambda m: f'{m.group(1)}?v={h}"', s)
    open(f, "w").write(s)
print("versioned", ver)
