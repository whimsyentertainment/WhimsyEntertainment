"""Dependency-free checks for the static site and the insurance rollout."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlparse, unquote
import json, re, subprocess

ROOT = Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self, source):
        super().__init__();self.ids=[];self.links=[];self.media=[];self.labels=[];self.fields=[];self.scripts=[];self.forms=[];self.meta={};self.h1=0;self.badges=0
        self.feed(source)
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if tag=='a' and a.get('href'):self.links.append(a['href'])
        if tag in ('img','source','iframe','video') and a.get('src'):self.media.append((tag,a['src']))
        if tag=='label':self.labels.append(a.get('for'))
        if tag in ('input','textarea') and a.get('type') not in ('hidden','checkbox'):self.fields.append(a)
        if tag=='form':self.forms.append(a)
        if tag=='meta':self.meta[a.get('name',a.get('property'))]=a.get('content')
        if tag=='h1':self.h1+=1
        if 'insurance-badge' in a.get('class','').split():self.badges+=1

def main():
    errors=[];warnings=[];pages={p.name:Page(p.read_text(encoding='utf-8')) for p in ROOT.glob('*.html')}
    def require(ok,msg):
        if not ok:errors.append(msg)
    for name,p in sorted(pages.items()):
        text=(ROOT/name).read_text(encoding='utf-8')
        require(p.h1==1,f'{name}: expected one h1')
        require(len(set(p.ids))==len(p.ids),f'{name}: duplicate IDs')
        require(p.badges>=1,f'{name}: missing insurance badge')
        require('insurance:footer:start' in text,f'{name}: missing shared insurance footer')
        require('Certificate of Insurance Available Upon Request' in text,f'{name}: missing COI messaging')
        require(p.meta.get('description') and p.meta.get('og:description'),f'{name}: missing search/social description')
        for raw in p.links:
            u=urlparse(raw)
            if u.scheme or u.netloc:continue
            target=unquote(u.path) or name
            if target in pages:
                require(not u.fragment or u.fragment in pages[target].ids,f'{name}: broken fragment {raw}')
            else:require((ROOT/target).is_file(),f'{name}: broken link {raw}')
        for tag,src in p.media:
            if not urlparse(src).scheme:require((ROOT/src).is_file(),f'{name}: missing media {src}')
        for block in re.findall(r'<script type="application/ld\+json">(.*?)</script>',text,re.S):
            try:json.loads(block)
            except json.JSONDecodeError as e:errors.append(f'{name}: invalid JSON-LD {e}')
        # Existing media and executable inline scripts must remain unchanged.
        baseline=subprocess.check_output(['git','show',f'c93fc4fd2600b2707861299d25386201e8a13061:{name}'],cwd=ROOT).decode('utf-8')
        old=Page(baseline)
        require(all(m in p.media for m in old.media),f'{name}: original media removed')
        remaining=iter(p.media)
        require(all(any(current==original for current in remaining) for original in old.media),f'{name}: original media changed or reordered')
        scripts=lambda s:re.findall(r'<script>(.*?)</script>',s,re.S)
        require(scripts(text)==scripts(baseline),f'{name}: executable scripts changed')
        if name=='contact.html':
            require(p.forms==old.forms,'Contact form action/method/identity changed')
            require([f.get('name') for f in p.fields]==[f.get('name') for f in old.fields],'Contact field names changed')
            require(all(f.get('id') in p.labels for f in p.fields),'Contact fields lack associated labels')
            require('name="Certificate of Insurance requested"' in text,'Missing optional COI request')
        if name=='services.html':
            data=json.loads(re.search(r'<script type="application/ld\+json">(.*?)</script>',text,re.S).group(1))
            for q in data['mainEntity']:
                require(q['name'] in text,f'FAQ structured question not visible: {q["name"]}')
    result={'pages_checked':len(pages),'errors':errors,'warnings':warnings,'checks':['local links and fragment targets','original media order and references','unchanged executable scripts and form endpoint','one H1 and unique IDs','associated contact labels and optional COI field','insurance footer and COI copy on every page','JSON-LD syntax and visible FAQ questions','search and social descriptions']}
    print(json.dumps(result,indent=2))
    return 1 if errors else 0
if __name__=='__main__':raise SystemExit(main())
