import sys
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit

root = Path(sys.argv[1]).resolve()
class Checker(HTMLParser):
    def __init__(self): super().__init__(); self.links = []
    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key in ('href', 'src') and value: self.links.append(value)

for file in ('index.html','research/index.html','teaching/index.html','innovation/index.html','outreach/index.html','blog/index.html','cv/index.html','contact/index.html','blog/index.xml','css/style.css','css/fonts.css','img/aleem.jpg'):
    assert (root/file).is_file(), file
for file in root.rglob('*.html'):
    p = Checker(); p.feed(file.read_text())
    for link in p.links:
        url = urlsplit(link)
        if url.scheme or url.netloc or not url.path: continue
        dest = root/url.path.lstrip('/') if url.path.startswith('/') else file.parent/url.path
        if dest.is_dir(): dest /= 'index.html'
        assert dest.is_file(), (file.relative_to(root), link)
print('All eight pages, RSS, local links and assets verified.')
