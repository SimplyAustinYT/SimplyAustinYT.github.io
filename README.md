# simplyaustin.club

The Simply Austin website: emulation, gaming and tech, and the tools I make.
Live at **[simplyaustin.club](https://simplyaustin.club/)** · videos at
[youtube.com/@SimplyAustins](https://www.youtube.com/@SimplyAustins?sub_confirmation=1).

| Page | Address |
|---|---|
| Home | [simplyaustin.club](https://simplyaustin.club/) |
| What do you want to play? | [/play/](https://simplyaustin.club/play/) |
| Downloads | [/downloads/](https://simplyaustin.club/downloads/) |
| Projects | [/projects/](https://simplyaustin.club/projects/) |
| My setup | [/setup/](https://simplyaustin.club/setup/) |
| Contact | [/contact/](https://simplyaustin.club/contact/) |
| Work with me | [/business/](https://simplyaustin.club/business/) |

Archimedes' Box, my Acorn Archimedes emulator, has its own site at
**[archimedesbox.com](https://archimedesbox.com/)** (its source is in the
[ArchimedesBox](https://github.com/SimplyAustinYT/ArchimedesBox) repository,
under `site/`). The old address here, `/archimedes/`, forwards there.

## How it works

- **One page, real addresses.** `index.html` holds the whole site and shows
  one page at a time, so moving around is instant. `tools/site_pages.py`
  copies it to each page's own address (`setup/index.html` and so on) with
  that page's title and description, and writes `404.html` and
  `sitemap.xml`, so search engines list every page.
- **Always up to date.** `tools/update.py`, run every hour by
  `.github/workflows/update.yml`, refreshes the channel's subscriber and view
  counts (`stats.json`), the latest uploads (`videos.json`), whether a stream is
  live now (`live.json`, for the "Live now" badge) and the Archimedes game
  database figures (`gamedb.json`). It runs `site_pages.py` too, so the page
  copies always match `index.html`.
- **Private by design.** Visits are counted with Cloudflare Web Analytics: no
  cookies, nothing that follows anyone between sites.
- **Fast and accessible.** Each page scores 98 or more for speed and 100 for
  SEO in Lighthouse's phone test, and accessibility is 95 or better.

Hosted free on GitHub Pages. Listed with Google Search Console and Bing
Webmaster Tools.
