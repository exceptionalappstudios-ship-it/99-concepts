# Site generator

The HTML pages are generated from these Python scripts (standard library only, Python 3.8+).
Edit the copy or structure here, not in the HTML files, then rebuild from the repository root:

```bash
python3 tools/site-generator/build.py && python3 tools/site-generator/post.py
```

- `parts.py`: shared pieces (head and structured data, header, footer, call to action, icons, contact details)
- `build.py`: every page's content, FAQ, sitemap, robots.txt, llms.txt and old-URL redirects
- `art.py`: the illustrations on the hero cards
- `post.py`: turns links into relative paths so the site works in a subfolder
- `brands.json`: platform logos (Simple Icons, CC0)

`404.html` needs absolute paths. They default to `/99-concepts/` for GitHub Pages. Once the site is served
from its own domain, rebuild with:

```bash
PAGES_BASE=/ python3 tools/site-generator/post.py
```

(run `build.py` first, as above). CSS and JavaScript in `assets/` are edited directly.
