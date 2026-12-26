#!/usr/bin/env python3
"""Run once the site has its real address:  python3 seo/set-domain.py https://your-site.example
Adds <link rel=canonical> and og:url to every indexable page, and writes sitemap.xml and robots.txt (with the Sitemap line).
Safe to run again (it replaces what it added before). Pages with noindex (thanks.html) are left out."""
import re, sys, glob, datetime
if len(sys.argv) != 2 or not sys.argv[1].startswith("https://"):
    sys.exit("Usage: python3 seo/set-domain.py https://your-site.example")
base = sys.argv[1].rstrip("/")
today = datetime.date.today().isoformat()
urls = []
for f in sorted(glob.glob("*.html")):
    s = open(f, encoding="utf-8").read()
    if f.startswith("google") or 'content="noindex"' in s:
        continue
    page = "" if f == "index.html" else f
    url = f"{base}/{page}"
    s = re.sub(r'<link rel="canonical"[^>]*>\n?', "", s)
    s = re.sub(r'<meta property="og:url"[^>]*>\n?', "", s)
    s = s.replace("</title>", f'</title>\n<link rel="canonical" href="{url}">\n<meta property="og:url" content="{url}">', 1)
    open(f, "w", encoding="utf-8").write(s)
    urls.append((url, "1.0" if f == "index.html" else "0.6" if f.startswith(("guide-", "privacy-")) else "0.4"))
with open("sitemap.xml", "w", encoding="utf-8") as o:
    o.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for u, p in urls:
        o.write(f"  <url><loc>{u}</loc><lastmod>{today}</lastmod><priority>{p}</priority></url>\n")
    o.write("</urlset>\n")
open("robots.txt", "w").write(f"User-agent: *\nAllow: /\nDisallow: /thanks.html\n\nSitemap: {base}/sitemap.xml\n")
print(f"{len(urls)} pages, sitemap.xml and robots.txt written for {base}")
