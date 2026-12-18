#!/usr/bin/env python3
"""Daily job: writes stats.json (subscribers, views, videos) and videos.json
(latest uploads) for the site. Needs a free YouTube Data API key in the
YT_API_KEY secret for the stats; the uploads come from the public RSS feed."""
import json, os, urllib.request, xml.etree.ElementTree as ET, datetime
CH = 'UCb4RFFBZEztOW77onViqoDA'  # @SimplyAustins
def get(u): return urllib.request.urlopen(u, timeout=30).read()
now = datetime.datetime.now(datetime.timezone.utc).isoformat()
key = os.environ.get('YT_API_KEY')
if key:
    s = json.loads(get(f'https://www.googleapis.com/youtube/v3/channels?part=statistics&id={CH}&key={key}'))['items'][0]['statistics']
    json.dump({'subscribers': int(s['subscriberCount']), 'views': int(s['viewCount']), 'videos': int(s['videoCount']), 'updated': now}, open('stats.json', 'w'))
ns = {'a': 'http://www.w3.org/2005/Atom', 'yt': 'http://www.youtube.com/xml/schemas/2015'}
feed = ET.fromstring(get(f'https://www.youtube.com/feeds/videos.xml?channel_id={CH}'))
vids = [{'id': e.find('yt:videoId', ns).text, 'title': e.find('a:title', ns).text} for e in feed.findall('a:entry', ns)][:6]
json.dump(vids, open('videos.json', 'w'), ensure_ascii=False)

# Archimedes games database: counts for the open data and project tiles
db = json.loads(get('https://github.com/SimplyAustinYT/archimedes-gamedb/releases/latest/download/archimedes-games.json'))
games = [g for g in db['games'] if g.get('category') in ('game', 'game-demo')]
json.dump({
    'games': len(games),
    'starting': sum(g.get('works') in ('plays', 'starts') for g in games),
    'pads': sum(g.get('status') in ('tested', 'from-manual', 'from-reference') for g in games),
    'updated': now}, open('gamedb.json', 'w'))

