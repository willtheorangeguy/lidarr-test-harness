from http.server import BaseHTTPRequestHandler,HTTPServer
from urllib.parse import urlsplit,parse_qs
from pathlib import Path

caps="""<caps><server title="Quartz"/><limits max="100" default="100"/>
<searching><search available="yes" supportedParams="q"/>
<audio-search available="yes" supportedParams="q,artist,album"/></searching>
<categories><category id="3000" name="Audio"/></categories></caps>"""
rss="""<rss version="2.0" xmlns:newznab="http://www.newznab.com/DTD/2010/feeds/attributes/">
<channel><title>Quartz</title><newznab:response offset="0" total="1"/>
<item><title>Quartz Meadow - Amber Valley (2024) FLAC</title>
<guid>http://runner:8091/fixture</guid><link>http://runner:8091/fixture</link>
<pubDate>Mon, 01 Jan 2024 00:00:00 GMT</pubDate>
<enclosure url="http://runner:8091/fixture" length="31457280" type="application/x-nzb"/>
<newznab:attr name="category" value="3040"/><newznab:attr name="size" value="31457280"/>
</item></channel></rss>"""

class Handler(BaseHTTPRequestHandler):
    def log_message(self,*args):
        pass
    def do_GET(self):
        url=urlsplit(self.path)
        params=parse_qs(url.query)
        kind=params.get('t',[''])[0]
        if url.path!='/api' or kind not in ('caps','search','music','audio'):
            Path('/exchange/unexpected').touch()
            return self.send_error(404)
        if kind!='caps':
            Path('/exchange/search').touch()
        self.send_response(200)
        self.send_header('Content-Type','application/xml')
        self.end_headers()
        self.wfile.write((caps if kind=='caps' else rss).encode())

HTTPServer(('',8091),Handler).serve_forever()
