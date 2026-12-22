from collections import deque,Counter
from urllib.parse import urlsplit,urlunsplit,urljoin,unquote,quote
from concurrent.futures import ThreadPoolExecutor,as_completed
from datetime import datetime,timezone
import os
from project_paths import SCRIPTS

RAW=ROOT/'source';TEXT=ROOT/'text';RAW.mkdir(exist_ok=True);TEXT.mkdir(exist_ok=True)
MAN=ROOT/'download-manifest.json';records=json.loads(MAN.read_text()) if MAN.exists() else {}
allowed={'documentation-external.onezero.com','documentation.onezero.com'}
DOC_EXT={'.htm','.html','.pdf','.xlsx','.xls','.csv','.txt','.zip','.docx','.doc','.pptx','.ppt','.json','.xml'}
ASSET_EXT={'.png','.jpg','.jpeg','.svg','.gif','.webp','.css','.js','.woff','.woff2','.ttf','.ico','.mp4','.webm','.mp3'}
# Skip tracking resources and avoid outbound domains; downloaded scripts are archived, never executed.
def canon(u):
 p=urlsplit(u)
 if p.scheme not in ('https','http') or p.hostname not in allowed:return None
 path=quote(unquote(p.path),safe="/!$&'()*+,;=:@-._~")
 if not Path(unquote(path)).suffix:return None
 # Documentation links occasionally carry a display fragment/query; authentication URLs are excluded.
 if any(x in path.lower() for x in ['/saml','/login','/logout']):return None
 return urlunsplit((p.scheme,p.netloc.lower(),path,'',''))
def localpath(u):
 p=urlsplit(u);rel=unquote(p.path).lstrip('/')
 if '..' in Path(rel).parts:raise ValueError('invalid path')
 return RAW/(p.netloc.replace(':','_'))/rel
queue=deque();seen=set()
def enqueue(u):
 u=canon(u)
 if not u or u in seen:return
 if Path(unquote(urlsplit(u).path)).suffix.lower() not in DOC_EXT|ASSET_EXT:return
 seen.add(u)
 if u in records and records[u].get('status')=='error':return
 if u in records and records[u].get('status')=='ok' and (ROOT/records[u]['file']).exists():
  # Revisit HTML/metadata from disk so a resumed crawl still discovers all links.
  queue.append((u,True))
 else:queue.append((u,False))
for x in json.loads((ROOT/'online-help/topic-index.json').read_text()):enqueue(x['url'])
for x in json.loads((ROOT/'library/document-index.json').read_text()):enqueue(x['url'])
extra=(SCRIPTS / 'extra-doc-roots.json')
if extra.exists():
 for u in json.loads(extra.read_text()):enqueue(u)
print('CRAWL SEEDS',len(queue),flush=True)

def extract(b,u,ctype):
 ext=Path(unquote(urlsplit(u).path)).suffix.lower();new=[];title='';textfile=None
 if ext in {'.html','.htm'} or 'text/html' in ctype:
  d=LH.fromstring(b,base_url=u);title=d.xpath('string(//title)').strip()
  if d.xpath('//input[@type="password"]') or not title and d.xpath('//form[.//input[@name="SAMLResponse"]]'):raise ValueError('authentication page returned')
  for e in d.xpath('//*[@href or @src]'):
   for attr in ['href','src']:
    v=e.get(attr)
    if v and not v.startswith(('javascript:','data:','mailto:','#')):new.append(urljoin(u,v))
  # The help metadata filename and relative project root are declared by the official page.
  de=d.xpath('//html')[0] if d.xpath('//html') else d
  projectrel=de.get('data-mc-path-to-help-system')
  helpname=de.get('data-mc-help-system-file-name')
  if projectrel:new.append(urljoin(u,projectrel+'Data/HelpSystem.xml'))
  main=d.xpath('//*[@id="mc-main-content"]') or d.xpath('//main') or d.xpath('//body')
  if main:
   node=main[0]
   for e in node.xpath('.//script|.//style|.//nav'):e.drop_tree()
   for e in node.xpath('.//br'):e.tail='\n'+(e.tail or '')
   chunks=[]
   for e in node.iter():
    if e.tag in ('h1','h2','h3','h4','h5','p','li','tr'):
     txt=' '.join(e.text_content().split())
     if txt:chunks.append(txt)
   text='\n\n'.join(chunks) if chunks else ' '.join(node.text_content().split())
   if text:
    dest=TEXT/(hashlib.sha1(u.encode()).hexdigest()[:14]+'.txt');dest.write_text('# '+title+'\nSource: '+u+'\n\n'+text);textfile=str(dest.relative_to(ROOT))
 elif ext in {'.js','.css','.xml','.json'}:
  s=b.decode(errors='replace')
  # href-like URLs in MadCap TOC chunks; never evaluate external JavaScript.
  if ext=='.js':
   for m in re.finditer(r"['\"](/Content/(?:\\.|[^'\"\\])+\.(?:htm|html))['\"]",s):
    val=re.sub(r'\\u([0-9a-fA-F]{4})',lambda x:chr(int(x[1],16)),m[1]).replace("\\'","'").replace('\\/','/')
    if val.startswith('/Content/'):
     base=u.split('/Data/')[0]+'/' if '/Data/' in u else None
     if base:new.append(urljoin(base,val.lstrip('/')))
   for m in re.finditer(r"(?:prefix\s*:\s*['\"]([^'\"]+)['\"].*?numchunks\s*:\s*(\d+)|numchunks\s*:\s*(\d+).*?prefix\s*:\s*['\"]([^'\"]+)['\"])",s,re.S):
    prefix=m[1] or m[4];num=int(m[2] or m[3]);new.extend(urljoin(u,prefix+str(i)+'.js') for i in range(num))
   # require module TOC filenames advertised in scripts
   for name in re.findall(r"['\"]([^'\"]*(?:Toc|toc)[^'\"]*\.js)['\"]",s):new.append(urljoin(u,name))
  if ext=='.css':new.extend(urljoin(u,x.strip(' \"\'')) for x in re.findall(r'url\(([^)]+)\)',s) if not x.startswith('data:'))
  if ext=='.xml':
   try:
    from lxml import etree
    d=etree.fromstring(b)
    for e in d.iter():
     for k,v in e.attrib.items():
      if k.lower() in {'url','href','src','toc','browseSequence'.lower()}:
       new.append(urljoin(u.split('/Data/')[0]+'/' if '/Data/' in u else u,v))
   except Exception:pass
 return new,title,textfile

def fetch(item):
 u,cached=item;dest=localpath(u)
 try:
  if cached:b=dest.read_bytes();ctype=records[u].get('content_type','');final=u
  else:
   for attempt in range(3):
    try:b,final,h=authed_read(u);ctype=h.get('Content-Type','');break
    except urllib.error.HTTPError as e:
     if e.code in (429,500,502,503,504) and attempt<2:time.sleep(2*(attempt+1));continue
     raise
    except (TimeoutError,OSError):
     if attempt<2:continue
     raise
   if urlsplit(final).hostname not in allowed:raise ValueError('unexpected redirect outside documentation')
   if not b:raise ValueError('empty response')
  links,title,txt=extract(b,u,ctype)
  if not cached:dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(b)
  rec={'status':'ok','file':str(dest.relative_to(ROOT)),'content_type':ctype,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'title':title,'text':txt}
  return u,rec,links
 except Exception as e:
  msg=('HTTP '+str(e.code)) if isinstance(e,urllib.error.HTTPError) else type(e).__name__+': '+str(e)[:160]
  return u,{'status':'error','error':msg},[]
count=0;started=time.time();last=time.time()
with ThreadPoolExecutor(max_workers=5) as pool:
 futures={}
 while queue or futures:
  while queue and len(futures)<10:
   item=queue.popleft();futures[pool.submit(fetch,item)]=item[0]
  done,_=concurrent.futures.wait(futures,timeout=1,return_when=concurrent.futures.FIRST_COMPLETED)
  for fut in done:
   futures.pop(fut);u,rec,links=fut.result();records[u]=rec;count+=1
   for v in links:enqueue(v)
   if rec['status']!='ok':print('ERROR',u,rec['error'],flush=True)
  if time.time()-last>15 or not queue and not futures:
   MAN.write_text(json.dumps(records,ensure_ascii=False,indent=2));stats=Counter(x['status'] for x in records.values());print('PROGRESS',count,'ok',stats['ok'],'errors',stats['error'],'queued',len(queue),'active',len(futures),'seconds',int(time.time()-started),flush=True);last=time.time()
MAN.write_text(json.dumps(records,ensure_ascii=False,indent=2));print('CRAWL COMPLETE',len(records),flush=True)
