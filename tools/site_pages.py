#!/usr/bin/env python3
"""Gives each page of simplyaustin.club its own address.

index.html holds the whole site; its script shows one page at a time
(archimedesbox.com/faq/ shows the FAQ). GitHub Pages needs a file at each
address, so this writes site/<page>/index.html for every page: the same
site, opened on that page, with that page's own title, description and
canonical address, so search engines list each page on its own. It also
writes 404.html and sitemap.xml.

Run after changing index.html; the copies are kept in git (GitHub Pages
publishes this branch as it is), and the hourly update runs it too. Run it locally to check: python3 tools/site_pages.py
"""
import html
import os
import re
import sys

SITE = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
BASE = 'https://simplyaustin.club/'

PAGES = {
    'home': ("Simply Austin – emulation, gaming and tech", None),
    'play': ("What do you want to play? – Simply Austin",
             "Pick a console or computer and see how to play its games on your PC: the emulator to use, "
             "what you need, and Simply Austin's video guides."),
    'downloads': ("Downloads – Simply Austin",
                  "Free downloads from Simply Austin: emulation tools, front-end add-ons and the things "
                  "you need to get emulators running, plus whether emulation is legal."),
    'projects': ("Projects – Simply Austin",
                 "Free tools made by Simply Austin, including Archimedes' Box, the Acorn Archimedes "
                 "emulator that sets up the games for you."),
    'setup': ("My setup – Simply Austin",
              "The PC, screens, arcade cabinet, handheld, controllers and software Simply Austin uses "
              "for emulation, gaming and making videos."),
    'contact': ("Contact – Simply Austin",
                "How to reach Simply Austin: email, Discord and social media."),
    'business': ("Work with me – Simply Austin",
                 "Sponsorships, reviews and business enquiries for the Simply Austin YouTube channel: "
                 "emulation, gaming and tech."),
}


def meta(s, attr, name, value):
    pat = re.compile(r'(<meta %s="%s" content=")[^"]*(")' % (attr, re.escape(name)))
    s, n = pat.subn(lambda m: m.group(1) + value + m.group(2), s, count=1)
    return s


def page(src, key):
    title, desc = PAGES[key]
    url = BASE if key == 'home' else BASE + key + '/'
    s = src
    t = html.escape(title, quote=True)
    s = re.sub(r'<title>[^<]*</title>', '<title>' + t + '</title>', s, count=1)
    s = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="%s">' % url, s, count=1)
    s = meta(s, 'property', 'og:url', url)
    s = meta(s, 'property', 'og:title', t)
    s = meta(s, 'name', 'twitter:title', t)
    if desc:
        d = html.escape(desc, quote=True)
        for a, n in (('name', 'description'), ('property', 'og:description'), ('name', 'twitter:description')):
            s = meta(s, a, n, d)
    # shown before the script runs, for readers and crawlers without it
    s = s.replace('<div class="page on" id="home">', '<div class="page" id="home">', 1)
    s = s.replace('<div class="page" id="%s">' % key, '<div class="page on" id="%s">' % key, 1)
    return s


def main():
    src = open(os.path.join(SITE, 'index.html'), encoding='utf-8').read()
    if '<base href="/">' not in src:
        sys.exit('index.html has no <base href="/">: page copies would break its links')
    for key in PAGES:
        if not re.search(r'<div class="page( on)?" id="%s">' % key, src):
            sys.exit('index.html has no %s page' % key)
        if key == 'home':
            continue
        os.makedirs(os.path.join(SITE, key), exist_ok=True)
        open(os.path.join(SITE, key, 'index.html'), 'w', encoding='utf-8').write(page(src, key))
    # 404: the home page, saying the address wasn't found, and not to be listed
    nf = page(src, 'home')
    nf = nf.replace('<head>', '<head><meta name="robots" content="noindex">', 1)
    nf = re.sub(r'<title>[^<]*</title>', "<title>Page not found – Simply Austin</title>", nf, count=1)
    nf = nf.replace('<div class="page on" id="home">',
                    '<div class="page on" id="home"><div style="padding:12px 16px;margin:0 0 14px;border-radius:12px;background:#fff;color:#15161c;font-weight:600">'
                    '<b>That page doesn&#8217;t exist.</b> It may have moved: here&#8217;s the home page, '
                    'and the menu at the top has everything else.</div>', 1)
    open(os.path.join(SITE, '404.html'), 'w', encoding='utf-8').write(nf)
    with open(os.path.join(SITE, 'sitemap.xml'), 'w', encoding='utf-8') as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for key in PAGES:
            url = BASE if key == 'home' else BASE + key + '/'
            pri = '1.0' if key == 'home' else '0.8'
            freq = 'hourly' if key in ('home', 'games') else 'weekly'
            f.write('<url><loc>%s</loc><changefreq>%s</changefreq><priority>%s</priority></url>\n' % (url, freq, pri))
        f.write('</urlset>\n')
    print('site pages: %d pages, 404.html, sitemap.xml' % len(PAGES))


if __name__ == '__main__':
    main()
