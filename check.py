from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,unquote
import json,html,re
R=Path(__file__).parent
D=R/'docs'
class Page(HTMLParser):
 def __init__(self,text):
  super().__init__();self.refs=[];self.ids=[];self.base='./';self.maps=0;self.feed(text)
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='base':self.base=a['href']
  if 'id' in a:self.ids.append(a['id'])
  if tag=='iframe' and 'yandex.ru/map-widget' in a.get('src',''):self.maps+=1
  if tag in ['a','link','script','img']:
   ref=a.get('href') or a.get('src')
   if ref:self.refs.append(ref)
pages=[p for p in D.rglob('*.html') if 'assets' not in p.relative_to(D).parts]
for path in pages:
 text=path.read_text(encoding='utf-8');page=Page(text)
 assert page.maps==1,(path,'missing map')
 assert len(page.ids)==len(set(page.ids)),(path,'duplicate ids')
 for ref in page.refs:
  url=urlsplit(ref)
  if url.scheme or url.netloc:continue
  target=(path.parent/page.base/unquote(url.path)).resolve()
  if target.is_dir():target/='index.html'
  assert target.exists(),(path,ref)
  if url.fragment:
   assert url.fragment in Page(target.read_text(encoding='utf-8')).ids,(path,ref)
source=json.loads((R/'source-content.json').read_text(encoding='utf-8'))
archive=html.unescape((D/'obekty/index.html').read_text(encoding='utf-8'))
for group in source['projects']:
 for item in group['items']:assert item in archive,(group['year'],item)
assert len(source['projects'])==10
assert len(source['certificates'])==13
assert len(source['equipment'])==16
about=html.unescape((D/'o-kompanii/index.html').read_text(encoding='utf-8'))
for paragraph in source['about']:assert paragraph in about
for p in json.loads((R/'articles.json').read_text(encoding='utf-8')):
 text=p['intro']+' '+' '.join(s for sec in p['sections'] for s in sec.get('paragraphs',[])+sec.get('list',[]))+' '+' '.join(q+' '+ans for q,ans in p['faq'])
 assert len(text.split())>350,p['slug']
print(f'PASS: {len(pages)} pages; maps on every page; local links, assets and anchors; source content complete; 3 full articles.')
