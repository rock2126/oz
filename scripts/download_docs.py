from pathlib import Path
import urllib.request,urllib.parse,urllib.error,http.cookiejar,json,getpass,re,sys,time,ssl,threading,concurrent.futures,hashlib
from lxml import html as LH
from project_paths import DOCS, SCRIPTS

ROOT=DOCS
jar=http.cookiejar.CookieJar();opener=urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))
opener.addheaders=[('User-Agent','Mozilla/5.0'),('Accept','text/html,application/xhtml+xml,*/*;q=0.8')]
def read(url,data=None):
 req=urllib.request.Request(url,data=data)
 with opener.open(req,timeout=40) as r:return r.read(),r.url,dict(r.headers)
def login():
 username=getpass.getpass('Portal username (not saved): ');password=getpass.getpass('Portal password (not saved): ')
 b,u,h=read('https://support.onezero.com/login')
 d=LH.fromstring(b);f=d.xpath('//form[@id="login_form"]')[0]
 vals={e.get('name'):e.get('value','') for e in f.xpath('.//input[@name]') if e.get('type') not in ['checkbox','submit']}
 vals.update(username=username,pw=password,Login='Log In',startURL='/s/',un=username)
 b,u,h=read(urllib.parse.urljoin(u,f.get('action')),urllib.parse.urlencode(vals).encode())
 del password,vals,username
 for i in range(8):
  d=LH.fromstring(b)
  forms=d.xpath('//form')
  if '/s/' in u:break
  target=None
  for f in forms:
   if f.get('id')=='login_form':continue
   if f.get('action') and (f.get('method','').lower()=='post'):
    target=f;break
  if target is not None:
   vals={e.get('name'):e.get('value','') for e in target.xpath('.//input[@name]')}
   b,u,h=read(urllib.parse.urljoin(u,target.get('action')),urllib.parse.urlencode(vals).encode());continue
  urls=re.findall(r'(?:window\.location(?:\.href)?|location\.href|window\.location\.replace)\s*(?:=|\()\s*[\'"]([^\'"]+)',b.decode(errors='replace'))
  if urls:
   target=urllib.parse.urljoin(u,urls[0]);b,u,h=read(target);continue
  print('AUTH RESPONSE',u,'title',d.xpath('string(//title)'),'formids',[f.get('id') for f in forms],flush=True);break
 print('AUTH RESULT',u,'cookie names',sorted(set(c.name for c in jar)),flush=True)
 return

def authed_read(url):
 b,u,h=read(url)
 for n in range(8):
  if 'text/html' not in h.get('Content-Type',''):return b,u,h
  d=LH.fromstring(b)
  forms=d.xpath('//form[.//input[@name="SAMLResponse"] or .//input[@name="SAMLRequest"]]')
  if not forms:return b,u,h
  f=forms[0];target=urllib.parse.urljoin(u,f.get('action',''))
  host=urllib.parse.urlsplit(target).hostname
  if not (host=='support.onezero.com' or host=='documentation-external.onezero.com' or host=='documentation.onezero.com'):raise ValueError('Unexpected SSO destination host')
  vals={e.get('name'):e.get('value','') for e in f.xpath('.//input[@name]')}
  b,u,h=read(target,urllib.parse.urlencode(vals).encode())
 raise ValueError('SSO redirect limit')

if __name__=='__main__':
 login()
 probe=json.loads((ROOT/'online-help/topic-index.json').read_text())[0]['url']
 try:
  b,u,h=authed_read(probe);d=LH.fromstring(b);print('DOC PROBE',urllib.parse.urlsplit(u).hostname,h.get('Content-Type'),len(b),d.xpath('string(//title)'),flush=True)
  print('DOC FORMS',[(f.get('method'),urllib.parse.urlsplit(urllib.parse.urljoin(u,f.get('action',''))).hostname,[e.get('name') for e in f.xpath('.//input[@name]')]) for f in d.xpath('//form')],flush=True)
 except Exception as e:print('DOC ERROR',type(e).__name__,str(e)[:200],flush=True)
 print('SESSION READY',flush=True)
 while True:
  command=input('Command (run/quit): ')
  if command=='quit':break
  if command=='run':
   exec((SCRIPTS / 'download_release_images.py').read_text(),globals())
