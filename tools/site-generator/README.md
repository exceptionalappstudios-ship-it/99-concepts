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

`404.html` needs absolute paths. They default to `/` (the site lives at the root of www.99concepts.in). For the
github.io copy in a subfolder, rebuild with:

```bash
PAGES_BASE=/99-concepts/ python3 tools/site-generator/post.py
```

(run `build.py` first, as above). `post.py` also stamps CSS/JS links with a `?v=` content hash. CSS and JavaScript in
`assets/` are edited directly; rebuild after changing them so the hashes update. `build.py` also writes `_redirects` and
`_headers` for Cloudflare Pages.
