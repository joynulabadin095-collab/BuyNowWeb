# Search (SEO) checklist

Done in the pages: clear titles and descriptions (Bangla + English), Open Graph, structured data (3 apps as `MobileApplication` with their Google Play links, publisher, and a visible FAQ as `FAQPage`), `robots.txt`, `noindex` on `thanks.html`.

## When the site has its real address
1. `python3 seo/set-domain.py https://your-site.example` (adds canonical + og:url, writes sitemap.xml and robots.txt), commit, push.
2. Google Search Console: add the site (verify the domain or paste the HTML tag Google gives), then submit `https://your-site.example/sitemap.xml`.
3. Link the same address from the three Google Play listings (Store settings > website) and from the apps' About screens. Google trusts a site more when the Play listing and the site point to each other.

## Outside this repo (matters most for "app suggested in Google")
- Google Play listing text: put the words people search ("online shopping Bangladesh", "sell online", "অনলাইনে কেনাকাটা", "delivery rider") in the app title, short description and long description, in Bangla and English.
- Reviews, ratings and downloads on Google Play raise the app in search; ask happy users to rate.
- Nobody can promise a ranking or a spot in Google's app suggestions; results take weeks and depend on competition.
