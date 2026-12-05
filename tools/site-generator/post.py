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
# Where the site is served from: "/99-concepts/" on github.io, "/" once www.99concepts.in points at GitHub Pages.
BASE = os.environ.get("PAGES_BASE", "/99-concepts/")
s = re.sub(r'(href|src)="/(?!/)', lambda m: f'{m.group(1)}="{BASE}', s)
open("404.html", "w").write(s)
print("post ok")
