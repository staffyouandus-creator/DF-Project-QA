#!/usr/bin/env python3
import argparse,hashlib,json,pathlib,re
from html.parser import HTMLParser
H=lambda x:hashlib.sha256(x).hexdigest()
VOID={'img','area','base','br','col','embed','hr','input','link','meta','param','source','track','wbr'}
class Tokens(HTMLParser):
 def __init__(self,s):super().__init__(convert_charrefs=True);self.tokens=[];self.feed(s);self.close()
 def handle_starttag(self,t,a):
  if len(dict(a))!=len(a):raise ValueError('duplicate attribute')
  self.tokens.append(('start',t,tuple(sorted(a))))
 def handle_startendtag(self,t,a):
  self.handle_starttag(t,a)
  if t not in VOID:self.handle_endtag(t)
 def handle_endtag(self,t):
  if t not in VOID:self.tokens.append(('end',t))
 def handle_data(self,d):
  if d:
   if self.tokens and self.tokens[-1][0]=='text':self.tokens[-1]=('text',self.tokens[-1][1]+d)
   else:self.tokens.append(('text',d))
def marker(x):return '<template id="df-next-v3735-'+x+'"></template>'
def compile_bundle(models,out,dest):
 rows=json.loads(models.read_text());seen=set();fragments={}
 if not isinstance(rows,list) or len(rows)!=7:raise ValueError('seven models required')
 for row in rows:
  key=row['key'];model=row['model'];legacy=row['legacyHtml']
  if not re.fullmatch('[a-f0-9]{64}',key) or key in seen:raise ValueError('key')
  seen.add(key)
  if H(json.dumps(model,ensure_ascii=False,separators=(',',':')).encode())!=key:raise ValueError('model digest')
  if len(model)!=4:raise ValueError('four groups required')
  count=0
  for group in model:
   if set(group)!={'label','intro','links'} or len(group['links'])!=7:raise ValueError('group schema')
   for link in group['links']:
    if set(link)!={'href','image','label','description'}:raise ValueError('link schema')
    if not re.fullmatch(r'/collezioni/[a-z0-9-]+/',link['href']):raise ValueError('href')
    if not re.fullmatch(r'/assets/[A-Za-z0-9_./%-]+',link['image']):raise ValueError('image')
    count+=1
  if count!=28:raise ValueError('28 links required')
  doc=(out/'collezioni'/key/'index.html').read_text()
  begin,end=marker('begin'),marker('end')
  if doc.count(begin)!=1 or doc.count(end)!=1:raise ValueError('boundaries')
  fragment=doc.split(begin,1)[1].split(end,1)[0]
  expected=marker('hero')+legacy+marker('advice')+marker('note')+marker('bottom')
  if Tokens(fragment).tokens!=Tokens(expected).tokens:raise ValueError('DOM parity')
  if '<script' in fragment.lower() or len(fragment.encode())>262144:raise ValueError('unsafe export')
  fragments[key]={'html':fragment,'sha256':H(fragment.encode())}
 raw=json.dumps({'schema':1,'renderer':'next-static-collection-index-v3735','fragments':fragments},ensure_ascii=False,separators=(',',':')).encode()
 dest.mkdir(parents=True,exist_ok=True)
 (dest/'next-collection-index-v1.json').write_bytes(raw)
 (dest/'next-collection-index-v1.sha256').write_text(H(raw)+'\n')
 print('PASS: 7 synthetic locale/market routes, DOM parity')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('models',type=pathlib.Path);p.add_argument('out',type=pathlib.Path);p.add_argument('dest',type=pathlib.Path);a=p.parse_args();compile_bundle(a.models,a.out,a.dest)
